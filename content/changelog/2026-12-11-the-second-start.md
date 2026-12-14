---
title: "The Second Start: Fifteen Companion Virelais"
parent: changelog
status: published
tags: ["changelog", "virelais", "verse"]
---

# The Second Start: Fifteen Companion Virelais

**Maintenance ID:** 0.1.00337.the-second-start
**Date:** 2026-12-11
**Scope:** Fifteen companions to existing lorelog, reference, and mascot records.

## What changed

- Added eight virelais with matching host copies and stable fragment anchors. The refrains return to a dish card, a quilt under display lighting, the Coram receipts, three dedication albums, the returned-notice log, a scholarship breakfast, the Finch’s window, and Dawnstamp’s first stamp.
- Extended the same batch on 2026-12-13 with seven companions: the pump-room margin, the changing room, the emergency queue, the recovered banner, the inspection tour, table eleven, and the Midvale minutes. The earlier eight were kept as written.
- Updated the virelai and maintenance docket counts and the archive census.

## What was deliberately left alone

- No host prose or previously filed poem was revised. No other forms were added.

## Verification performed

- `./bin/validate_graph.sh` passed the graph, build, publication, and certification checks.
- `./scripts/filed-content-audit.sh` passed the existing poetry regression ratchet; the pinned auditor does not classify virelais.
- `python3 -B scripts/test_new_verse_forms.py` and `python3 -B scripts/test_verse_publish_stage.py` passed.
