---
title: "Fifteen companion poems"
parent: changelog
status: published
tags: ["changelog", "virelais", "poetry"]
---

# Fifteen companion poems

**Maintenance ID:** 0.1.00339.the-gilt-chairs
**Date:** 2026-12-22
**Scope:** Fifteen host records and the virelai and limerick collections

## What changed

- The Glove Will Know — [[reference/FREF-0937-SWM]]
- Household Stores — [[lorelog/LLG-0358-DOGE-W3]]
- One Handle Each — [[reference/FREF-0948-UFS]]
- Face Down — [[reference/FREF-0980-FCOM]]
- The Little Tooth — [[reference/FREF-0946-SEAL]]
- The Gilt Chairs — [[reference/FREF-0945-44FEL]]
- On Top — [[reference/FREF-0944-DPP]]
- Witnessed, Too — [[reference/FREF-0950-SCD]]

- Both Tags — [[reference/FREF-0570-APCR]]
- See Attached — [[reference/FREF-0941-UNL]]

- One Officer — [[reference/FREF-0927-COI]]
- At Three — [[reference/FREF-0954-UTC]]

- Still Broken — [[lorelog/LLG-0418-RSK]]
- A Cup for the Arbiter — [[reference/FREF-0932-TDC]]
- The Extra Box — [[lorelog/LLG-0414-WAD]]

## What was deliberately left alone

Host prose and existing verse remain as found. The derived audit summary counts the new limerick; ownership policy and baseline are unchanged. No unrelated records, doctrine, or build machinery changed.

## Verification performed

- `./bin/validate_graph.sh` passed graph and publication checks.
- `./scripts/filed-publish.sh` passed local HTML and relationship export checks; optional llms.txt export reported unavailable in this compiler build.
- `./scripts/filed-content-audit.sh` passed the committed regression ratchet; 14 scoped structural exceptions and 306 full-tree exceptions remain unchanged.
- `python3 scripts/test_new_verse_forms.py`, `python3 scripts/test_verse_publish_stage.py`, and `python3 scripts/check_collection_counts.py` passed. All fifteen rendered links, anchors, stanza bodies, and preserved host source prefixes were confirmed. The existing retirement limerick retains its destination.
