---
title: "Recovered Verse Drafts After the Pilot"
parent: changelog
status: published
tags: ["changelog", "virelais", "epitaphs", "limericks", "verse"]
---

# Recovered Verse Drafts After the Pilot

**Maintenance ID:** 0.1.00336.recovered-verse-drafts
**Date:** 2026-12-11
**Scope:** Recovered post-pilot virelais and epitaphs; nine inline reference limericks.

## What changed

- Recovered eight virelais and ten epitaphs as new collection records, with matching host copies and stable fragment anchors. Added the draft Room 312 and unserved-year epitaphs as distinct records alongside the existing pieces on those subjects.
- Replaced the two pilot placeholders in place, keeping their record IDs and host fragments. Updated the authoring guide and collection counts.
- Recovered nine inline limericks from the Evening Column working copy, each under its reference host. These are inline poems rather than additional limerick collection records.
- Revised details in ten recovered pieces where the source record did not establish the draft's date, attribution, quotation, or other specific claim. In particular, the chapel's imagined dialogue became a description of the documented visit, and the Dead Service Layer verse no longer gives invented dates.

## What was deliberately left alone

- The original working copies remain untouched. Older verse identities and the two previously filed epitaphs for Room 312 and the lunch succession remain in place.
- No archive-wide placeholder pass or unrelated lore records were added.

## Verification performed

- `./bin/validate_graph.sh` passed collection counts, graph diagnostics, the Cantilever build, verse publication, HTML ID audit, and certification.
- `./scripts/filed-content-audit.sh` passed the existing poetry regression ratchet. The pinned auditor does not classify virelais or epitaphs.
- `python3 scripts/test_relationship_repair.py` and `./scripts/filed-publish.sh` passed relationship and publication export checks.

## Unresolved follow-up

- The recovered limericks and alternative epitaphs remain open to editorial review in context.
