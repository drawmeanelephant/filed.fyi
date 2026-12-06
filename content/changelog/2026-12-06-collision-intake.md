---
title: "Six-Agent Collision Intake: Night Intervals and Continuance Receipts"
parent: changelog
status: published
tags: ["changelog", "lorelog", "limericks", "concept-collisions", "continuing-care", "friendly-society", "adversarial-review"]
---

# Six-Agent Collision Intake: Night Intervals and Continuance Receipts

**Maintenance ID:** 0.1.00313.collision-intake
**Date:** 2026-12-06
**Scope:** `content/lorelog/`, `content/limericks/`, trunk count declarations, README totals, and this docket. Four greenfield records, plus this docket. Six read-only agents generated first-round candidates; six adversarial reviews and one second-round re-review produced these two intakes.

## What changed

- `content/lorelog/LLG-0951-CORAM-BOOK.md`, `lorelog/LLG-0951-CORAM-BOOK` "The Coram Contribution Book". A burial society accepts 569 weekly payments under a non-benefit-bearing memorial status, reports the receipt class as solvency, and later faces restitution for the payments not barred by limitation. The KCL challenge is narrowed to a failure to apply KCL's own budgeting control, not a refutation of KCL.
- `content/lorelog/LLG-0952-NIGHT-INTERVAL.md`, `lorelog/LLG-0952-NIGHT-INTERVAL` "The Night Interval at Ruskin Discharge". Two commissioned care calls leave a nine-hour and a fifteen-hour interval; a daughter performs the night turns outside commissioned hours; two missed turns during influenza produce a grade 2 pressure area and a safeguarding referral that accurately records the immediate events but not the interval.
- Companion verse: `LIM-LLG-0951-CORAM-BOOK` and `LIM-LLG-0952-NIGHT-INTERVAL`.
- Trunk `Count:` lines updated: lorelog 219 -> 221, limericks 590 -> 592, changelog 266 -> 267. README totals updated by five.

## What the reviews changed

- Four first-round candidates were rejected: Callow Fuels satisfaction tick, Fen Street levain custody, Lower Crossing ferry examination, and the initial framing of the Coram book. One candidate, Farr's Crossroads fuel tolerance, remains unfiled pending factual and doctrinal repair.
- The night-interval candidate failed first review on a false thirteen-hour interval, an impossible 06:00 turn before a 06:30 work start, a returned-letter scene, repeated dead-carer renewals, and UCR/CWLV overclaims. The revised record corrects the arithmetic and dates, removes the apparatus, and limits the collision to the non-transferability of unsigned object custody to recurring bodily care.
- The Coram candidate's first review rejected the claimed KCL refutation and found 572 weeks where the dates support 569 weeks and 2 days. The filed version uses 569 weekly payments, separates the 280 payments within limitation from the 289 statute-barred payments, and does not treat restitution as a fraud finding.
- A reviewer assertion that `LLG-0952` was already taken was checked against `content/` and found false. The ID was unused.

## What was deliberately left alone

- No new reference instrument was created for either record. The night interval uses FREF-0951's object scope; the Coram book uses LLG-0390's existing budgeting control.
- No new doctrine or taxonomy was named. The night record does not claim that unsigned custody is always dishonest; the Coram record does not claim that KCL is false.
- The rejected candidates and their reviews remain in `experiments/concept-collisions-six-agents/` as exchange evidence. They were not intaken as canon.
- Existing neighboring records were not edited. Relations point outward from the new records only.

## Verification performed

- `./bin/validate_graph.sh` passed: collection counts and README totals match source; verse hard-break check reported 0 violations; Boris graph diagnostics passed; verse publication staged 1,735 verses; HTML ID audit reported 0 pages with duplicate IDs and 0 duplicate occurrences; Cantilever certification and build passed.
- `python3 scripts/test_relationship_repair.py` passed: repair idempotent, export parity enforced, pre-migration recovery verified.
- `python3 scripts/build_content_audit_policy.py` regenerated the deterministic policy summary after the two new limericks; `policy.json` unchanged, `summary.json` updated.
- `./scripts/filed-content-audit.sh` passed after regeneration: derived poetry-ownership policy check OK; full-tree audit reported 483 source / 1,735 poetry / 281 inherited exception(s); scoped audit reported 483 source / 837 poetry / 14 inherited exception(s); regression ratchet PASS while noting fifteen new source records not yet baselined.
- `./scripts/filed-publish.sh` completed: relationship integrity PASS with 0 findings and 3,259 canonical relationship(s) across 1,521 records; unresolved relationship targets 0; relationship recovery check PASS; `llms.txt` exported as valid UTF-8.

## Unresolved follow-up

- Farr's Crossroads tolerance remains unfiled. Any future version must acknowledge HB 44's direction-of-error and post-rejection acceptance rules, repair the fuel-loss and aggregate arithmetic, and establish a distinction from LLG-0948's aggregate acknowledgment arithmetic.