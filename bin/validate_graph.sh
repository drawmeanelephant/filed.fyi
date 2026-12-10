#!/bin/bash
set -Eeuo pipefail

export PATH="${PATH:+$PATH:}/usr/bin:/bin"

ROOT=$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
cd "$ROOT"

if [[ -z "${BORIS_BIN:-}" || ! -x "${BORIS_BIN}" ]]; then
  BORIS_BIN=$("./scripts/ensure-boris.sh")
  export BORIS_BIN
fi

CONTENT_DIR=${CONTENT_DIR:-content}
DIST_DIR=${DIST_DIR:-dist/cantilever}

echo "==> Checking collection counts and README totals against source"
python3 scripts/check_collection_counts.py

echo "==> Checking verse stanzas for missing hard breaks"
python3 scripts/fix_verse_hard_breaks.py "$CONTENT_DIR" --check

echo "==> Checking verse titles for redundant collection labels"
python3 scripts/check_verse_titles.py "$CONTENT_DIR"

echo "==> Running Boris graph diagnostics"
CHECK_REPORT=$(mktemp "${TMPDIR:-/tmp}/filed-boris-check.XXXXXX")
trap 'rm -f "$CHECK_REPORT"' EXIT

if "$BORIS_BIN" check --input "$CONTENT_DIR" --format json >"$CHECK_REPORT" 2>/dev/null; then
  echo "✅ Boris graph diagnostics passed"
else
  unexpected=$(jq -r '[.findings[]? | select(.code != "unreferenced_page")] | length' "$CHECK_REPORT")
  if [[ "$unexpected" -ne 0 ]]; then
    echo "❌ Boris graph diagnostics found $unexpected unexpected finding(s)" >&2
    cat "$CHECK_REPORT" >&2
    exit 1
  fi
  echo "⚠️ Boris reported only the documented unreferenced-page baseline; parent edges remain valid."
fi

echo "==> Compiling the primary Cantilever publication"
BORIS_BIN="$BORIS_BIN" CONTENT_DIR="$CONTENT_DIR" DIST_DIR="$DIST_DIR" ./scripts/filed-build.sh

echo "🎉 Filed graph, HTML IDs, and publication checks passed."
