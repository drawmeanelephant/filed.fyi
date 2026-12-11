---
title: "Virelai and Epitaph Pilot"
parent: changelog
status: published
tags: ["changelog", "virelais", "epitaphs", "verse"]
---

# Virelai and Epitaph Pilot

**Maintenance ID:** 0.1.00333.virelai-epitaph-pilot
**Date:** 2026-12-11
**Scope:** Virelai and epitaph collections, verse publication, and two pilot hosts.

## What changed

- Added collection trunks, navigation, publication staging, and verification for virelais and epitaphs. New source records use declared host relations and do not receive legacy redirects.
- Added a virelai for Warm Hold Music and an epitaph for a discontinued service, with one visibly provisional companion of each form. The placeholders carry a `placeholder` tag.
- Documented the pilot's form, ownership, replacement, and audit conventions in `docs/verse-forms.md`.

## What was deliberately left alone

- No archive-wide placeholders were added. Existing verse redirects and the pinned poetry audit's supported forms remain in place.

## Verification performed

- `./bin/validate_graph.sh` passed the graph, build, verse publication, HTML ID, and certification checks.
- Verse staging, publication, residue, title, and new-form regression tests passed.
- `./scripts/filed-content-audit.sh` passed the existing regression ratchet; the new forms are outside its scope.
- `./scripts/filed-publish.sh` passed HTML certification, relationship integrity and recovery, and UTF-8 export checks.

## Unresolved follow-up

- Review the pilot and host population before expanding either collection. The pinned content audit does not classify the new forms or their placeholders.
