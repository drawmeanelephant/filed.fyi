---
title: "Experiments area hygiene"
parent: changelog
status: published
tags: ["changelog", "experiments", "repository-hygiene"]
---

# Experiments area hygiene

**Maintenance ID:** 0.1.00317.experiments-area-hygiene
**Date:** 2026-12-06
**Scope:** `experiments/`, `docs/working-with-filed.md`, `content/changelog/2026-12-06-concept-collisions.md`, trunk count declarations, README totals, and this docket.

## What changed

- Added `experiments/README.md` to distinguish publication-support artifacts from bounded exchanges and to require explicit outcomes before experiment material is treated as complete.
- Linked the experiment lifecycle from `docs/working-with-filed.md` so future work encounters it before using the directory.
- Marked the Decker experiments as published support artifacts linked from canon.
- Closed the institutional-seams and six-agent collision exchanges in their READMEs; their drafts, reviews, and raw returns remain evidence rather than active workspaces.
- Corrected the concept-collisions docket's incorrect claim that the institutional-seams exchange was uncommitted.

## What was deliberately left alone

- No experiment draft, raw agent return, review, deck, or generated HTML export was deleted or rewritten.
- Farr's Crossroads remains unresolved; no new canon or doctrine was added.
- The duplicated Web-Decker runtime in the three standalone HTML exports was not optimized. Those exports are still the published artifacts linked by canonical records.

## Verification performed

- `./bin/validate_graph.sh` passed: collection counts and README totals match source; verse hard-break check reported 0 violations; Boris graph diagnostics passed; verse publication staged 1,742 verses; HTML ID audit reported 0 pages with duplicate IDs and 0 duplicate occurrences; Cantilever certification and build passed.

## Unresolved follow-up

- If the maintainer decides the raw exchange evidence no longer justifies its storage cost, the clearest pruning candidates are first-round agent returns and reviews. That is a deletion decision, not a hygiene assumption.
