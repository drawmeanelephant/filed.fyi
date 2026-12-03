---
title: "Loading-Bay Piano Intake"
parent: changelog
status: published
tags: ["changelog", "lorelog", "limericks", "fellowship", "ceremonial-continuity"]
---

# Loading-Bay Piano Intake

**Maintenance ID:** 0.1.00308.loading-bay-piano
**Date:** 2026-12-03
**Scope:** `content/lorelog/`, `content/limericks/`, and the README census. One incident record, one companion limerick, and this docket.

## What changed

- `content/lorelog/LLG-0945-LOADING-BAY-PIANO.md`, `lorelog/LLG-0945-LOADING-BAY-PIANO`. Retained correspondence between a caretaker and a clerk of mutual societies concerning a fellowship piano that could not be brought through the small hall's inner door. The fellowship's charter had built a ramp; a working fob opened the hall; the piano remained in the loading bay, where it was played.
- `content/limericks/LIM-LLG-0945-LOADING-BAY.md`, `limericks/LIM-LLG-0945-LOADING-BAY`. Companion verse for the incident, following lorelog limerick convention.
- Trunk `Count:` lines updated: lorelog 213 -> 214, limericks 584 -> 585, changelog 260 -> 261. README totals updated by three.

## What was deliberately left alone

- No ownership or provenance is asserted for the piano, the fellowship, or the persons named in the correspondence. The record is an invented contribution staged in the archive's documentary voice, not a claim of historical custody or source evidence.
- The practical compromise is not explained into doctrine. The charter is allowed to have been useful, the singing is allowed to have been enjoyable, and the caretaker's refusal to join is left standing.
- Restricted containment vocabulary was not used. The record does not meet the conditions for those jurisdictions.
- Existing neighboring records were not edited. Relations point outward from the new records only.

## Verification performed

- `./bin/validate_graph.sh` passed: collection counts and README totals match source, verse hard-break check reported 0 violations, Boris graph diagnostics passed, Cantilever compile and certification passed. HTML ID audit reported 0 duplicate IDs; certification matches the certified tree byte-for-byte.
- `python3 scripts/build_content_audit_policy.py` regenerated the derived census deterministically: `policy.json` unchanged; `summary.json` poetry records 1,716 -> 1,717 and unmapped records 717 -> 718.
- `./scripts/filed-content-audit.sh` passed: derived poetry-ownership policy check OK; full-tree audit reported 475 source / 1,717 poetry / 275 exception(s); scoped audit reported 475 source / 837 poetry / 14 exception(s); regression ratchet PASS with 14 baseline structural exception(s), noting new source records not yet baselined.
