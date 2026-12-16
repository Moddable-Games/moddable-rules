#!/bin/bash
# Upload generated PDFs to their GitHub Releases.
# Each RPG hub's PDFs go to its own release (pdfs-{slug}); every other game's
# go to 'pdfs', which also carries the source record. A release holds at most
# 1,000 assets, and one release for everything had reached it. The rule lives in
# scripts/lib/pdf-release.mjs. Creates a release if it doesn't exist, and
# replaces the assets it uploads.
# Run after npm run pdf to upload the generated files.
#
#   ./scripts/upload-pdfs.sh              every game
#   ./scripts/upload-pdfs.sh chess        one game
#   ./scripts/upload-pdfs.sh chess shogi  several
#   ./scripts/upload-pdfs.sh --changed     only games changed since the release
#                                          was last made current (what CI runs)
#   ./scripts/upload-pdfs.sh --dry-run go  stage and report, upload nothing
#   ./scripts/upload-pdfs.sh --record      write the source record only, no PDFs
#
# A release asset is replaced individually, so re-publishing one changed
# rulebook does not need all 582 files and 168MB to go up with it.
#
# Asset naming: {slug}--{filename} (flattened from games/{slug}/pdf/{path}/{file}.pdf)
# Example: games/chess/pdf/variants/standard.pdf -> chess--standard.pdf
#          games/dnd-5e/pdf/rules/combat.pdf -> dnd-5e--rules--combat.pdf
#          games/chess/pdf/chess-variant-library.pdf -> chess--chess-variant-library.pdf

set -euo pipefail

# Where the repo is, asked of this script's own location rather than an
# environment variable. $RULES_ROOT was never set by anything, and because the
# failure happened inside a process substitution it killed only that subshell:
# the loop read nothing, count stayed 0, and the script exited 0 saying
# "nothing uploaded". A no-op that reports success is how a release drifts.
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# --dry-run stages the files and prints the count, but talks to no release.
# check-pdf-upload.mjs uses it to prove the staging loop still reads anything
# at all.
DRY_RUN=0
RECORD_ONLY=0
CHANGED=0
ARGS=()
for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY_RUN=1 ;;
    --record)  RECORD_ONLY=1 ;;
    --changed) CHANGED=1 ;;
    *)         ARGS+=("$arg") ;;
  esac
done
set -- ${ARGS[@]+"${ARGS[@]}"}

# --changed publishes only the games whose content changed since the release
# was last made current. Uploading all 584 PDFs on every push tripped GitHub's
# secondary rate limit, and the job failed on four pushes running, so those
# days' rulebook changes never reached a reader.
if [ "$CHANGED" -eq 1 ]; then
  [ "$#" -eq 0 ] || { echo "--changed works out the games itself; name none" >&2; exit 1; }
  CHANGED_GAMES="$(node "$ROOT/scripts/lib/pdf-changed-games.mjs")"
  if [ -z "$CHANGED_GAMES" ]; then
    echo "No game's PDFs changed since the release was last made current. Nothing to upload."
    exit 0
  fi
  if [ "$CHANGED_GAMES" != "ALL" ]; then
    # shellcheck disable=SC2086
    set -- $CHANGED_GAMES
  fi
fi

# The release record names the commit it is current at only when this upload
# brings every game up to date: everything, or everything changed since the
# last time. A hand-picked upload (`upload-pdfs.sh chess`) leaves it alone.
if [ "$CHANGED" -eq 1 ] || [ "$#" -eq 0 ]; then
  export RELEASE_COMMIT="$(git -C "$ROOT" rev-parse HEAD)"
fi

# The source record's release. PDFs go to the release pdf-release.mjs names.
TAG="pdfs"
REPO="Moddable-Games/moddable-rules"
STAGING="/tmp/pdf-upload-staging"

ensure_release() {
  local tag="$1"
  gh release view "$tag" --repo "$REPO" >/dev/null 2>&1 && return 0
  echo "Creating release $tag..."
  gh release create "$tag" --repo "$REPO" --title "PDF Downloads${tag#pdfs}" \
    --notes "Automatically updated PDF downloads. Links from the live site point here." \
    --latest=false
}

if [ "$DRY_RUN" -eq 0 ]; then
  ensure_release "$TAG"
fi

# Stage files with flattened names.
#
# The naming rule lives in scripts/lib/pdf-assets.mjs, which check-pdf-release
# also reads. It used to live here alone, so anything else that wanted to reason
# about the published PDFs had to re-derive it - and the check that tells you
# the release is stale must agree with the uploader about which file is which,
# or it reports drift that is only a difference of opinion about names.
rm -rf "$STAGING" && mkdir -p "$STAGING"

# --record republishes only the source record, for when the PDFs on the release
# have been verified as current but predate the record itself.
if [ "$RECORD_ONLY" -eq 1 ]; then
  node "$ROOT/scripts/build-release-manifest.mjs" "$STAGING/release-manifest.json" "$@"
  gh release upload "$TAG" --repo "$REPO" --clobber "$STAGING/release-manifest.json"
  rm -rf "$STAGING"
  echo "Done: source record updated on https://github.com/$REPO/releases/tag/$TAG"
  exit 0
fi

# Each PDF is staged in a folder named for its release.
count=0
while IFS=$'\t' read -r pdf asset_name release; do
  [ -f "$pdf" ] || continue
  mkdir -p "$STAGING/$release"
  cp "$pdf" "$STAGING/$release/$asset_name"
  count=$((count + 1))
done < <(node "$ROOT/scripts/lib/pdf-assets.mjs" "$@")

# Nothing staged is a failure, not a quiet success. Either the names given
# match no game, or the listing itself broke - both need saying out loud.
if [ "$count" -eq 0 ]; then
  echo "No PDFs matched${*:+ for: $*}. Nothing uploaded." >&2
  rm -rf "$STAGING"
  exit 1
fi

# Beside the PDFs goes the record of what content they were built from. Two
# producers now build these - this machine and the runner - and their bytes
# differ for identical text, so the release check asks whether the published
# PDF came from the current source rather than whether it matches local bytes.
node "$ROOT/scripts/build-release-manifest.mjs" "$STAGING/release-manifest.json" "$@"

echo "Staged $count PDFs for upload${*:+ (games: $*)}"
for dir in "$STAGING"/*/; do
  echo "  $(basename "$dir"): $(find "$dir" -name '*.pdf' | wc -l | tr -d ' ')"
done

if [ "$DRY_RUN" -eq 1 ]; then
  rm -rf "$STAGING"
  echo "Dry run: nothing uploaded."
  exit 0
fi

# One file at a time, paced, and retried when GitHub asks for a pause.
#
# This uploaded in batches of 50 as fast as gh could go, and GitHub's secondary
# rate limit for content-creating requests (about 80 a minute, 500 an hour)
# refused the rest part way through. A refusal now waits and tries again,
# longer each time, rather than failing the whole publish; the pause between
# files keeps an ordinary push well under the limit.
upload_one() {
  local tag="$1" file="$2" attempt=1 wait
  until gh release upload "$tag" --repo "$REPO" --clobber "$file"; do
    if [ "$attempt" -ge 8 ]; then
      echo "Gave up on $file after $attempt attempts" >&2
      return 1
    fi
    wait=$((attempt * 60))
    echo "Upload of $file refused (attempt $attempt); waiting ${wait}s" >&2
    sleep "$wait"
    attempt=$((attempt + 1))
  done
}

done_count=0
for dir in "$STAGING"/*/; do
  release="$(basename "$dir")"
  ensure_release "$release"
  while IFS= read -r -d '' file; do
    upload_one "$release" "$file"
    done_count=$((done_count + 1))
    [ $((done_count % 50)) -eq 0 ] && echo "  $done_count of $count uploaded"
    sleep 1
  done < <(find "$dir" -name "*.pdf" -print0 | sort -z)
done

# The record goes up with them, and separately: it is not a .pdf, so the find
# above never saw it and the release carried a source record that no ordinary
# upload ever refreshed. It goes last, so a publish that dies part way leaves
# the old record, and the next run publishes those games again.
upload_one "$TAG" "$STAGING/release-manifest.json"

rm -rf "$STAGING"
echo "Done: $count PDFs uploaded to https://github.com/$REPO/releases"
