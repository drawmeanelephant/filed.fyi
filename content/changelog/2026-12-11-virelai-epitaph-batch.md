---
title: "Virelai and Epitaph Companion Batch"
parent: changelog
status: published
tags: ["changelog", "virelais", "epitaphs", "verse"]
---

# Virelai and Epitaph Companion Batch

**Maintenance ID:** 0.1.00334.virelai-epitaph-batch
**Date:** 2026-12-11
**Scope:** Six existing mascot, lorelog, and reference records; virelai and epitaph collections.

## What changed

- Added one subject-specific virelai and one epitaph to each of Footnote Pallbearer, Queue Matron, the Bellwood bench plaque, the St. Swithin's tea service, the Controlled Deficiency Return, and the Civic Acknowledgment Card.
- Recorded each piece under a stable collection ID and added the matching text to its host with an explicit anchor. Collection counts and README totals reflect the twelve new verse records and this docket.

## What was deliberately left alone

- The two pilot placeholders remain marked for replacement. No archive-wide placeholders, additional lore records, or changes to the older verse collections were made.

## Verification performed

- `./bin/validate_graph.sh` passed collection counts, graph diagnostics, the Cantilever build, verse publication, HTML ID audit, and certification.
- `./scripts/filed-content-audit.sh` passed the existing poetry regression ratchet. The pinned auditor does not classify the new forms.
- `python3 scripts/test_relationship_repair.py` and `./scripts/filed-publish.sh` passed relationship and publication export checks.

## Unresolved follow-up

- Continue reviewing form and subject fit before extending coverage. Replace the two marked pilot placeholders when appropriate verse is written.
