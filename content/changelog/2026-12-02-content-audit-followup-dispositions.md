---
title: "Content audit follow-up dispositions"
parent: changelog
status: published
tags: ["changelog", "maintenance", "content-audit", "poetry", "triage"]
---

# Content audit follow-up dispositions

**Maintenance ID:** 0.1.00305.content-audit-followup-dispositions
**Date:** 2026-12-02
**Scope:** `scripts/export_content_audit_worklists.py`, `scripts/test_export_content_audit_worklists.py`, `scripts/filed-content-audit.sh`, `scripts/README.md`, `docs/working-with-filed.md`, `reports/boris-content-audit-integration.md`, four audit disposition reports, `content/changelog.md`, and README census totals.

## What changed

- Added a deterministic local worklist exporter for `boris-content-audit` reports. It exports duplicate-coverage cases, malformed-verse cohorts, orphan-population heuristics, missing-coverage rows, and optional report deltas without inferring ownership from ID shapes. Fields absent from the upstream report schema remain explicit JSON nulls with per-record `unreported_fields` rather than becoming silent zeroes.
- Added explicit revision provenance to `scripts/filed-content-audit.sh`. CI reports use `ci:<sha>`; local reports distinguish clean committed revisions from dirty worktrees.
- Corrected and expanded the integration report. It now distinguishes full-tree telemetry from scoped ratchet enforcement, explains the changelog identity false positives, links upstream issues, and cautions that malformed-unit counts require classification rather than automatic rewriting.
- Dispositioned the 14 duplicate mascot poetry owner/type cases in `reports/duplicate-poetry-ownership-triage.md`. No mapping was proven incorrect; seven cases have corroborated intentional multiple coverage and seven remain uncertain rather than resolved by inference.
- Classified malformed verse findings in `reports/malformed-verse-classification.md`. The scoped mapped limericks were preserved as intentional form or archival marginalia. All 52 current full-tree malformed-unit records were classified; core/seam findings were classified as parser-boundary telemetry and escalated as `drawmeanelephant/boris-content-audit#9`.
- Defined the orphan-population policy in `reports/orphan-poetry-population-policy.md`. Orphan status remains valid archival telemetry; LLG, FREF, numbered, seam, and miscellany populations are not bulk-mapped by naming shape.
- Planned the bounded lorelog verse pilot in `reports/lorelog-verse-pilot-plan.md`. The plan selects five satellite verse records across four mature lorelog records, names exclusion controls and writing order, and defers authoring behind an explicit ownership-representation decision rather than creating unowned verse.
- Documented the exporter and upstream caveats in operator documentation.

## What was deliberately left alone

- No poems, mascot records, lorelog records, reference records, IDs, parents, tags, or semantic relations were edited.
- No ownership evidence was changed, generated, or hand-entered into `metadata/content-audit-policy/policy.json`.
- No orphan poetry was bulk-remapped. No malformed verse was normalized. No missing verse was generated.
- No synthetic relation kind was introduced. Ordinary `relates_to` remains semantic evidence, not ownership evidence.
- The broader missing and orphan counts remain visible as telemetry rather than being converted into completion quotas.

## Verification performed

- `python3 scripts/test_export_content_audit_worklists.py` — PASS; 9 tests passed.
- `python3 scripts/build_content_audit_policy.py --check` — PASS; committed `policy.json` and `summary.json` match fresh deterministic generation.
- `python3 scripts/test_content_audit_policy.py` — PASS; all 16 checks passed.
- `python3 scripts/test_content_audit_baseline.py` — PASS; 12 tests passed.
- `python3 scripts/test_ensure_boris_content_audit.py` — PASS; 4 tests passed.
- `./scripts/filed-content-audit.sh` — PASS; policy drift check passed, full and scoped reports were generated, and the ratchet passed with 14 baseline structural exceptions and 468 source records checked.
- Deterministic export check — PASS; two consecutive worklist exports to separate temporary directories were byte-identical, duplicate output contained 14 cases, and the scoped malformed cohort contained `LIM-0018`, `LIM-0144`, `LIM-0247`, and `LIM-0248`.
- `./bin/validate_graph.sh` — PASS.

## Unresolved follow-up

- New lorelog verse is scheduled but not authored. The archive first needs a reviewed ownership-representation path for post-migration verse so new satellites do not expand the orphan population while pretending to close coverage.
- `drawmeanelephant/boris-content-audit#9` tracks the parser-boundary question for non-verse record furniture counted as malformed verse.
- The upstream identity, filtered-report, provenance, and machine-readable-source limitations remain open in `boris-content-audit#3`, `boris-content-audit#4`, `boris-content-audit#5`, and `boris#1197`.
