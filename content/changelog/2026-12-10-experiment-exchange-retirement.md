---
title: "Experiment exchange residue retirement"
parent: changelog
status: published
tags: ["changelog", "maintenance", "experiments", "repository-hygiene"]
---

# Experiment exchange residue retirement

**Maintenance ID:** 0.1.00325.experiment-exchange-retirement
**Date:** 2026-12-10
**Scope:** `experiments/concept-collisions-six-agents/`, `experiments/institutional-seams/`, `experiments/README.md`, `docs/working-with-filed.md`, `content/changelog.md`, `README.md`

## What changed

- Deleted two completed noncanonical exchange directories: `experiments/concept-collisions-six-agents/` and `experiments/institutional-seams/`. Together they stored 32 files of raw agent returns, drafts, reviews, comparative judgments, research notes, fridge candidates, and intake evidence.
- Removed bounded exchanges from the permitted uses of `experiments/`. The directory is now limited to editable publication-support artifacts linked from canonical records.
- Made the storage rule explicit: raw agent returns, review packets, research dossiers, comparative judgments, and intake evidence are not committed. Their outcomes belong in maintenance dockets.
- Left the three published Decker source directories in place because canonical records link to their published interactive artifacts.

## What was deliberately left alone

- No canon produced by the exchanges was retracted or rewritten. The filed records remain filed on their own merits.
- Historical intake and hygiene dockets were not rewritten. They remain the condensed public record of what was accepted, rejected, or left unresolved.
- `west-door/`, `key-custody/`, and `seal-register/` were not touched; they are publication-support sources, not exchange residue.
- Farr's Crossroads remains unfiled. Any revival is new maintenance work, not archaeological reconstruction from deleted agent residue.

## Verification performed

- `python3 scripts/test_collection_counts.py` — PASS, 8 tests.
- `python3 scripts/test_relationship_repair.py` — PASS; repair idempotence, export parity, and pre-migration recovery verified.
- `./bin/validate_graph.sh` with the pinned local Boris binary — PASS; 2,705 pages, 2,694 satellites, verse hard-break and title checks clean, no standalone verse routes, 0 duplicate HTML IDs, certification/build passed.
- `./scripts/filed-publish.sh` with the pinned local Boris binary — PASS; relationship integrity reported 0 findings, 3,303 canonical relationships across 1,535 records, 0 unresolved relationship targets, and valid UTF-8 `llms.txt` output.
- `./scripts/filed-content-audit.sh` with the pinned local `boris-content-audit` binary — PASS; full-tree audit 486 source / 1,742 poetry / 291 exceptions, scoped audit 486 source / 837 poetry / 14 exceptions, regression ratchet PASS.

## Unresolved follow-up

- None.
