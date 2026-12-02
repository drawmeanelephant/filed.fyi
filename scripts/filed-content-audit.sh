#!/bin/bash
set -Eeuo pipefail

export PATH="${PATH:+$PATH:}/usr/bin:/bin"

ROOT=$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
cd "$ROOT"

PROVISION=false
UPDATE_BASELINE=false
for arg in "$@"; do
  case "$arg" in
    --provision|-p)
      PROVISION=true
      ;;
    --update-baseline)
      UPDATE_BASELINE=true
      ;;
    *)
      echo "ERROR: unknown argument: $arg" >&2
      echo "usage: ./scripts/filed-content-audit.sh [--provision] [--update-baseline]" >&2
      exit 2
      ;;
  esac
done

POLICY="metadata/content-audit-policy/policy.json"
OUT_ROOT="${CONTENT_AUDIT_OUT:-.tools/content-audit}"

revision_label() {
  if [[ "${CI:-}" == "true" && -n "${GITHUB_SHA:-}" ]]; then
    printf 'ci:%s' "$GITHUB_SHA"
    return
  fi
  if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    printf 'unknown'
    return
  fi
  local committed
  committed=$(git rev-parse HEAD)
  if [[ -n "$(git status --porcelain)" ]]; then
    printf 'commit:%s+dirty-worktree' "$committed"
  else
    printf 'commit:%s' "$committed"
  fi
}

REVISION="$(revision_label)"

echo "==> Checking derived poetry-ownership policy"
python3 scripts/build_content_audit_policy.py --check

echo "==> Resolving pinned boris-content-audit"
if [[ "$PROVISION" == true ]]; then
  AUDIT_BIN=$("./scripts/ensure-boris-content-audit.sh" --provision)
else
  AUDIT_BIN=$("./scripts/ensure-boris-content-audit.sh")
fi

mkdir -p "$OUT_ROOT"

COLLECTIONS=()
while IFS= read -r collection; do
  COLLECTIONS+=("$collection")
done < <(python3 - <<'PY'
import json
with open("metadata/content-audit-policy/policy.json", encoding="utf-8") as handle:
    policy = json.load(handle)
for collection in sorted(policy.get("eligible_collections", {})):
    print(collection)
PY
)

if [[ "${#COLLECTIONS[@]}" -eq 0 ]]; then
  echo "ERROR: policy has no eligible source collections; refusing an empty scoped audit" >&2
  exit 2
fi

COMMON_ARGS=(
  --mode=poetry
  --root=.
  --content-root=content
  --policy="$POLICY"
  --fail-on=none
  --format=all
  --revision="$REVISION"
)

echo "==> Running full-tree audit telemetry"
"$AUDIT_BIN" "${COMMON_ARGS[@]}" --out="$OUT_ROOT/full"

SCOPED_ARGS=()
for collection in "${COLLECTIONS[@]}"; do
  SCOPED_ARGS+=("--collection=$collection")
done

echo "==> Running scoped poetry-coverage audit for: ${COLLECTIONS[*]}"
"$AUDIT_BIN" "${COMMON_ARGS[@]}" "${SCOPED_ARGS[@]}" --out="$OUT_ROOT/scoped"

if [[ "$UPDATE_BASELINE" == true ]]; then
  echo "==> Refreshing committed audit baseline"
  python3 scripts/check_content_audit_baseline.py \
    --report="$OUT_ROOT/scoped/report.json" \
    --verse-report="$OUT_ROOT/full/report.json" \
    --baseline=metadata/content-audit-baseline.json \
    --write-baseline
else
  echo "==> Checking audit regression ratchet"
  python3 scripts/check_content_audit_baseline.py \
    --report="$OUT_ROOT/scoped/report.json" \
    --verse-report="$OUT_ROOT/full/report.json" \
    --baseline=metadata/content-audit-baseline.json
fi

CONTENT_AUDIT_OUT_VALUE="$OUT_ROOT" python3 - <<'PY'
import json
import os
from pathlib import Path
root = Path(os.environ["CONTENT_AUDIT_OUT_VALUE"])
for label in ("full", "scoped"):
    report_path = root / label / "report.json"
    if not report_path.exists():
        continue
    report = json.loads(report_path.read_text(encoding="utf-8"))
    totals = report["totals"]
    print(
        "content audit {}: {} source / {} poetry / {} exception(s); report {}".format(
            label,
            totals.get("source_records", 0),
            totals.get("poetry_records", 0),
            len(report.get("exceptions", [])),
            report_path,
        )
    )
PY
