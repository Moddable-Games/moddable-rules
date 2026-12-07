#!/usr/bin/env node
/**
 * Which games' PDFs need publishing: the ones whose content changed since the
 * release was last brought up to date.
 *
 * The publish job uploaded every PDF on every push, 584 files in bursts of 50,
 * and GitHub's secondary rate limit stopped it part way. It failed on four
 * pushes in a row, so rulebook changes from those days never reached a reader.
 * A push changes a handful of games; only those need to go up.
 *
 * A game is published when any of these say so:
 *   - a file under games/<slug>/content or games/<slug>/diagrams changed since
 *     the commit the release was last made current at (recorded in the
 *     release's release-manifest.json as `commit`; before that existed, the
 *     last successful run of this workflow);
 *   - one of its variants' source hashes differs from the release's record;
 *   - one of its PDFs is missing from the release.
 *
 * A change to what every PDF is built with (shared/, js/pdf.mjs) publishes
 * everything, and so does not knowing where the release stands: no recorded
 * commit, or one this checkout does not have.
 *
 * Prints ALL, or one game slug per line (nothing at all when nothing changed).
 *
 * Usage: node scripts/lib/pdf-changed-games.mjs
 */
import { readFileSync } from 'fs'
import { execFileSync } from 'child_process'
import { join, dirname } from 'path'
import { fileURLToPath } from 'url'
import { pdfAssets } from './pdf-assets.mjs'

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..', '..')
const REPO = 'Moddable-Games/moddable-rules'
const TAG = 'pdfs'

// What every PDF is built with: a change here changes them all.
const BUILDS_EVERY_PDF = [/^shared\//, /^js\/pdf\.mjs$/]
const GAME_CONTENT = /^games\/([^/]+)\/(content|diagrams)\//

const run = (cmd, args) => execFileSync(cmd, args, { cwd: ROOT, encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] })

function publishedRecord() {
  try {
    return JSON.parse(run('gh', ['release', 'download', TAG, '--repo', REPO, '--pattern', 'release-manifest.json', '--output', '-']))
  } catch {
    return null
  }
}

// The commit the release was last made current at, or the last successful
// publish before that was recorded.
function baseCommit(record) {
  if (record?.commit) return record.commit
  try {
    const sha = run('gh', ['run', 'list', '--repo', REPO, '--workflow', 'publish-pdfs.yml', '--branch', 'main',
      '--status', 'success', '--limit', '1', '--json', 'headSha', '--jq', '.[0].headSha']).trim()
    return sha || null
  } catch {
    return null
  }
}

function releaseAssetNames() {
  try {
    return new Set(JSON.parse(run('gh', ['api', `repos/${REPO}/releases/tags/${TAG}`, '--jq', '[.assets[].name]'])))
  } catch {
    return null
  }
}

function changedGames() {
  const record = publishedRecord()
  const base = baseCommit(record)
  if (!base) return { all: true, why: 'the release records no commit and no publish has succeeded' }
  try {
    run('git', ['cat-file', '-e', `${base}^{commit}`])
  } catch {
    return { all: true, why: `commit ${base.slice(0, 9)} is not in this checkout (fetch full history)` }
  }

  const games = new Map()
  const add = (slug, why) => { if (!games.has(slug)) games.set(slug, why) }

  for (const path of run('git', ['diff', '--name-only', base, 'HEAD']).split('\n').filter(Boolean)) {
    if (BUILDS_EVERY_PDF.some(re => re.test(path))) return { all: true, why: `${path} changed, and every PDF is built with it` }
    const m = GAME_CONTENT.exec(path)
    if (m) add(m[1], `content changed since ${base.slice(0, 9)}`)
  }

  const hashes = JSON.parse(readFileSync(join(ROOT, 'pdf-hashes.json'), 'utf8'))
  const published = record?.sources || {}
  for (const [key, hash] of Object.entries(hashes)) {
    if (published[key] !== hash) add(key.split('/')[0], `${key} differs from the release's record`)
  }

  const names = releaseAssetNames()
  if (names) {
    for (const { asset } of pdfAssets(ROOT)) {
      if (!names.has(asset)) add(asset.split('--')[0], `${asset} is missing from the release`)
    }
  }
  return { all: false, games }
}

const result = changedGames()
if (result.all) {
  console.error(`Publishing every game: ${result.why}`)
  console.log('ALL')
} else {
  for (const [slug, why] of result.games) console.error(`  ${slug}: ${why}`)
  console.log([...result.games.keys()].join('\n'))
}
