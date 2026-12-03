---
title: "May aphorism ending restoration"
parent: changelog
status: published
tags: ["changelog", "aphorisms", "editorial", "provenance"]
---

# May aphorism ending restoration

**Maintenance ID:** 0.1.00308.may-aphorism-restoration
**Date:** 2026-12-03
**Scope:** 325 standalone aphorism records and 325 hosts: 131 mascots, 119 lorelogs, 74 reference records, and one post.

## What changed

Removed 1,539 terminal additions from the May 15 edit. In every case the same component in the edit's parent already held the complete surviving wording. Kept the present spelling, punctuation, links, and emphasis of that wording rather than pasting older text over it.

Removed the same additions at 1,539 embedded locations. Of these, 1,464 fell within complete copies. The other 75 occurred in nine partial aphorism sections; the Boris migration contains each line in both its standalone file and its host. No target span had changed since the investigation, and none of the 1,539 authorized cases was withheld.

## What was deliberately left alone

The other 366 standalone occurrences were not part of the recovery worklist: 178 had different parent wording, 148 appeared with a new slot, 39 differed in case or punctuation, and one first appeared with its record. The parallel Reboota host variant was left alone too. Where a familiar phrase already belonged to an earlier aphorism, it remains.

No June backfill aphorism, haiku, limerick, or graph association was changed. This includes the civic haiku refrain. The investigation, historical diffs, and acceptance cases still describe the pre-restoration revision.

## Verification

The frozen evidence and the restored text have separate checks in `reports/passage-provenance/`. `verify-evidence.py` reads the investigated Git objects. `verify-restoration.py` takes this intervention's commit and compares the changed lines and untouched source bytes against that snapshot.

- `./bin/validate_graph.sh` passed the graph and publication checks. The 1,716 verse destinations and stanza counts stayed the same. All 1,539 recovered lines were present in their mapped HTML fragments.
- `./scripts/filed-publish.sh` passed certification, relationship recovery, and export validation with zero relationship findings.
- `./scripts/filed-content-audit.sh` passed with the same 14 scoped exceptions and no change in substantive or malformed verse counts. The sole new full-tree finding is the audit's `missing_id` diagnostic for this path-identified changelog entry.
