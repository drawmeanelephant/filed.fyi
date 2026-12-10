---
title: "Committed report artifact retirement"
parent: changelog
status: published
tags: ["changelog", "maintenance", "tooling", "validation"]
---

# Committed report artifact retirement

**Maintenance ID:** 0.1.00324.report-artifact-retirement
**Date:** 2026-12-10
**Scope:** `reports/`, `.gitignore`, `.github/workflows/ci.yml`, `docs/working-with-filed.md`, `scripts/README.md`, `scripts/filed-publish.sh`, `scripts/test_collection_counts.py`, `scripts/validate_relationships.py`, `content/changelog.md`, `README.md`

## What changed

- Deleted the committed `reports/` directory: 17 historical audit, migration, QA, and operational report artifacts.
- Made `reports/` a gitignored local diagnostic location so regenerated artifacts do not re-enter the source tree by default.
- Stopped treating relationship integrity as a committed report. `validate_relationships.py` remains an executable export gate and exits nonzero on findings; `--report PATH` is now opt-in for local diagnosis.
- Removed the redundant CI step that grepped the committed report after `filed-publish.sh` had already validated the export.
- Removed the historical TSV-backed test cohort from `test_collection_counts.py`; the active source-census regression tests remain.
- Updated operator and script documentation so `reports/` is no longer listed as committed project structure.

## What was deliberately left alone

- Relationship validation, repair, and recovery behavior was not weakened. `filed-publish.sh` still runs the same validator and fails on findings.
- Content-audit reports under `.tools/content-audit/` remain local artifacts and were already uncommitted.
- Historical changelog prose that mentions reports from past maintenance was not rewritten.
- No existing archive record, canonical ID, verse, prose body, or theme file changed.

## Verification performed

- `python3 scripts/test_collection_counts.py` — PASS, 8 tests.
- `python3 scripts/test_relationship_repair.py` — PASS; repair idempotence, export parity, and pre-migration recovery verified.
- `./bin/validate_graph.sh` with the pinned local Boris binary — PASS; 2,705 pages, 2,694 satellites, verse hard-break and title checks clean, no standalone verse routes, 0 duplicate HTML IDs, certification/build passed.
- `./scripts/filed-publish.sh` with the pinned local Boris binary — PASS; relationship integrity reported 0 findings, 3,303 canonical relationships across 1,535 records, 0 unresolved relationship targets, and valid UTF-8 `llms.txt` output.
- `python3 scripts/validate_relationships.py --content content --rag-dir publish/rag --context-dir publish/context --report .tools/relationship-report-check.md` — PASS; opt-in local report written and no committed `reports/` directory recreated.
- `./scripts/filed-content-audit.sh` with the pinned local `boris-content-audit` binary — PASS; full-tree audit 486 source / 1,742 poetry / 291 exceptions, scoped audit 486 source / 837 poetry / 14 exceptions, regression ratchet PASS.

## Unresolved follow-up

- None.
