#!/bin/bash
# Sync character sheet SVGs from moddable-engine.
#
# The engine reads rpg-manifest.json chargen blocks from this repo, draws
# each RPG's blank A4 character sheet, and writes the SVGs into
# games/*/diagrams/svg/. The same drawing is the engine's sheet gallery, so
# the sheet printed here matches the one the play page draws.
#
# Usage:
#   ./scripts/sync-chargen.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
RULES_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
ENGINE_ROOT="${MODDABLE_ENGINE:-$RULES_ROOT/../moddable-engine}"
SHEETS_SCRIPT="$ENGINE_ROOT/scripts/snapshot-sheets.mjs"

if [ ! -f "$SHEETS_SCRIPT" ]; then
  echo "Error: snapshot-sheets.mjs not found at $SHEETS_SCRIPT"
  echo "Set MODDABLE_ENGINE to the moddable-engine checkout."
  exit 1
fi

MODDABLE_RULES_DIR="$RULES_ROOT/games" node "$SHEETS_SCRIPT" --rules
