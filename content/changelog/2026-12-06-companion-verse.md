---
title: "Companion Verse for the Five Newest Lorelog Records"
parent: changelog
status: published
tags: ["changelog", "limericks", "haikus", "aphorisms", "companion-verse", "LLG-0948", "LLG-0949", "LLG-0950", "LLG-0951", "LLG-0952"]
---

# Companion Verse for the Five Newest Lorelog Records

**Maintenance ID:** 0.1.00314.companion-verse
**Date:** 2026-12-06
**Scope:** `content/limericks/`, `content/haikus/`, `content/aphorisms/`, the five lorelog records `LLG-0948` through `LLG-0952`, trunk count declarations, README totals, and this docket. Twelve records touched: five limericks replaced, five new haiku sequences, five aphorism records (three replaced, two new), plus this docket.

## What changed

- `LIM-LLG-0948-ACKNOWLEDGMENT-CARD` replaced. The previous version's "exactly as old" rhyme was broken; the new one keeps the rate refusal, the towel, and the due date.
- `LIM-LLG-0949-RESIDUE-CERTIFIED` replaced. The new version keeps the lido closed in 1988, the posters, the ninety chairs, the fourteen attendees, and Rusk's changed shift.
- `LIM-LLG-0950-URN` retained with punctuation and capitalization normalized. The green lamp, kettle, raffle, invoice, and fabric reserve were already the right material.
- `LIM-LLG-0951-CORAM-BOOK` replaced. The new version uses the book, the widow's continued payments, and the judgment rather than forcing a rhyme on "indecent."
- `LIM-LLG-0952-NIGHT-INTERVAL` retained with punctuation and capitalization normalized. The calls, unstaffed night, omitted turns, and unanswered wall were already the right material.
- Five new haiku sequences: `HAI-LLG-0948-ACKNOWLEDGMENT-CARD`, `HAI-LLG-0949-RESIDUE-CERTIFIED`, `HAI-LLG-0950-URN`, `HAI-LLG-0951-CORAM-BOOK`, `HAI-LLG-0952-NIGHT-INTERVAL`. Each has three haiku anchored in physical objects: changing-room mirror, ninety chairs, raffle drum and kettle cords, contribution book and closure field, turning chart and rain.
- Aphorism records replaced for the three reference instruments (`APH-FREF-0952-CAC`, `APH-FREF-0953-GEX2R`, `APH-FREF-0954-UTC`) and added for the two new lorelog records (`APH-LLG-0951-CORAM-BOOK`, `APH-LLG-0952-NIGHT-INTERVAL`). Four short aphorisms each.
- The five lorelog records now list their limerick, haiku, and aphorism companions in `relations` and `## Related`.
- Trunk `Count:` lines updated: aphorisms 586 -> 588, haikus 557 -> 562, changelog 267 -> 268. README totals updated by eight.

## Editorial decisions

- Terra supplied first-pass limericks, haiku, and aphorisms. The final selection and rewriting is the maintainer's. One Terra haiku placed the Hallow Baths bearer in the water; the source record says she did not enter it, so that draft was discarded.
- The two serious records were not made funny for variety. The night-interval haiku keep to the chart, fever, rain, and the nurse's small handwriting. The Coram haiku keep to the book, coins, rubber band, and key.
- The fête record was allowed to remain funny. The raffle and the lamp were not made into a lesson beyond what the objects already carry.
- No new doctrine, taxonomy, or mascot was introduced. The poetry supplements the records; it does not replace their findings.

## Verification performed

- `./bin/validate_graph.sh` passed: collection counts and README totals match source; verse hard-break check reported 0 violations; Boris graph diagnostics passed; verse publication staged 1,742 verses; HTML ID audit reported 0 pages with duplicate IDs and 0 duplicate occurrences; Cantilever certification and build passed.
- `python3 scripts/test_relationship_repair.py` passed: repair idempotent, export parity enforced, pre-migration recovery verified.
- `python3 scripts/build_content_audit_policy.py` regenerated the deterministic policy summary for the new poetry; `policy.json` unchanged, `summary.json` updated.
- `./scripts/filed-content-audit.sh` passed after regeneration: derived poetry-ownership policy check OK; full-tree audit reported 483 source / 1,742 poetry / 282 inherited exception(s); scoped audit reported 483 source / 837 poetry / 14 inherited exception(s); regression ratchet PASS while noting fifteen new source records not yet baselined.
- `./scripts/filed-publish.sh` completed: relationship integrity PASS with 0 findings and 3,276 canonical relationship(s) across 1,528 records; unresolved relationship targets 0; relationship recovery check PASS; `llms.txt` exported as valid UTF-8.

## Unresolved follow-up

- The haiku and aphorism records for `LLG-0951` and `LLG-0952` are new canonical companion slots. Future verse passes should not assume every lorelog record needs all three companion forms; these five earned them through the assignment.