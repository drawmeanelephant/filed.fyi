---
title: "Virelai and Epitaph Companion Batch 2"
parent: changelog
status: published
tags: ["changelog", "virelais", "epitaphs", "verse"]
---

# Virelai and Epitaph Companion Batch 2

**Maintenance ID:** 0.1.00335.virelai-epitaph-batch-2
**Date:** 2026-12-11
**Scope:** Six existing mascot, lorelog, and reference records; virelai and epitaph collections.

## What changed

- Added a subject-specific virelai and epitaph to Courtesy Threshold, the Recorder of the Unmoved Adjournment, Good at Lunch, the Bellwether Lido Demolition Filing, the Bequest Intake Ledger, and the Key Custody Ledger.
- Added twelve stable collection records and matching host copies with explicit anchors; updated collection counts and README totals alongside this docket.

## What was deliberately left alone

- The two pilot placeholders remain marked for replacement. No archive-wide placeholder pass, new lore records, or edits to older verse collections were made.

## Verification performed

- `./bin/validate_graph.sh` passed collection counts, graph diagnostics, the Cantilever build, verse publication, HTML ID audit, and certification.
- `./scripts/filed-content-audit.sh` passed the existing poetry regression ratchet. The pinned auditor does not classify the new forms.
- `python3 scripts/test_relationship_repair.py` and `./scripts/filed-publish.sh` passed relationship and publication export checks.

## Unresolved follow-up

- Replace the two marked pilot placeholders when appropriate verse is written. The prose and verse in this batch remain open to editorial review.
