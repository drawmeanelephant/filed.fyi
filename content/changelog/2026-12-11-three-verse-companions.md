---
title: "Verse Companions and Recovered Drafts"
parent: changelog
status: published
tags: ["changelog", "aphorisms", "haikus", "limericks"]
---

# Verse Companions and Recovered Drafts

**Maintenance ID:** 0.1.00328.three-verse-companions
**Date:** 2026-12-11
**Scope:** Aphorisms, haiku, limericks, and their lorelog and reference hosts.

## What changed

- Recovered 40 draft companion records: five aphorism records, thirteen haiku records, and twenty-two limerick records. Linked each to its source record.
- Preserved three alternate limericks within their corresponding records and three additional haiku in existing records.
- Added two aphorisms to [[aphorisms/APH-LLG-0943-WEST-DOOR-KEEPER|The Witness Line]], a haiku to [[haikus/HAI-LLG-0944-EMPTY-CHAPEL-KEEPER|Tea at the Empty Chapel]], and a limerick to [[limericks/LIM-FREF-0935-DDC|The Release Candle]].

## What was deliberately left alone

- Existing verse and source prose remain in place.

## Verification performed

- `./bin/validate_graph.sh` passed.
- `./scripts/filed-content-audit.sh` passed the scoped regression ratchet.
- `./scripts/filed-publish.sh` passed.
