---
title: "Ceremonial Continuity Intake: Seals, Keys, Doors, Feasts"
parent: changelog
status: published
tags: ["changelog", "mascots", "lorelog", "reference", "aphorisms", "haikus", "limericks", "ceremonial-continuity"]
---

# Ceremonial Continuity Intake: Seals, Keys, Doors, Feasts

**Maintenance ID:** 0.1.00306.ceremonial-continuity-intake
**Date:** 2026-12-02
**Scope:** `content/reference/`, `content/mascots/`, `content/lorelog/`, `content/aphorisms/`, `content/haikus/`, `content/limericks/`, and the derived poetry-audit census in `metadata/content-audit-policy/summary.json`. Twenty-one greenfield records, plus this docket.

## What changed

- `content/reference/fref-0946-seal.md`, `reference/FREF-0946-SEAL` "Form 17-B — Custodial Seal Verification Register". A certification instrument in which verification is performed by initialing a pre-printed statement because no certified comparison copy survives.
- `content/reference/fref-0947-kcl.md`, `reference/FREF-0947-KCL` "Form 7-K — Key Custody Ledger for Demolished Premises". Annual attestation for four keys whose room, building, and locks are gone.
- `content/reference/fref-0948-ufs.md`, `reference/FREF-0948-UFS` "Unattested Feast Observance Circular". Handling guidance for a feast competently observed after benefactor and saint have become intertwined in the register.
- `content/mascots/941.recorder-unmoved-adjournment.md`, `mascots/M-0941` "Recorder of the Unmoved Adjournment". Civic minutes whose closing entries are orderly despite the absent motion.
- `content/mascots/942.keeper-mace-absentia.md`, `mascots/M-0942` "Keeper of the Mace in Absentia". Charter continuity maintained by presence rather than provenance.
- `content/mascots/943.cedar-chest-marshal.md`, `mascots/M-0943` "Cedar-Chest Marshal". Correct performance of a processional role after the procession has been reduced to twelve indoor paces.
- `content/lorelog/LLG-0942-MIDVALE-MUTUAL-CUSTODY.md`, `lorelog/LLG-0942-MIDVALE-MUTUAL-CUSTODY`. The Midvale Historical Society and Midvale Archive preserving one another through minutes, rosters, and a paused accession program.
- `content/lorelog/LLG-0943-WEST-DOOR-KEEPER.md`, `lorelog/LLG-0943-WEST-DOOR-KEEPER`. A municipal door office continued through stipend, padlock, hinge maintenance, and informal succession after the door and courthouse are gone.
- `content/lorelog/LLG-0944-EMPTY-CHAPEL-KEEPER.md`, `lorelog/LLG-0944-EMPTY-CHAPEL-KEEPER`. A chapel caretaker continuing opening, ledger, lamp, and hospitality practice after regular services have ceased.
- Companion verse wired by collection convention: reference aphorisms `APH-FREF-0946-SEAL`, `APH-FREF-0947-KCL`, `APH-FREF-0948-UFS`; mascot aphorisms `APH-0941`, `APH-0942`, `APH-0943`; mascot haiku records `HAI-0941`, `HAI-0942`, `HAI-0943`; lorelog limericks `LIM-LLG-0942-MIDVALE`, `LIM-LLG-0943-WEST-DOOR`, `LIM-LLG-0944-EMPTY-CHAPEL`.
- Trunk `Count:` lines updated: reference 159 -> 162, mascots 258 -> 261, lorelog 210 -> 213, aphorisms 573 -> 579, haikus 550 -> 553, limericks 581 -> 584, changelog 258 -> 259. README totals updated by twenty-two.
- `metadata/content-audit-policy/summary.json` regenerated deterministically: poetry records 1,704 -> 1,716 and unmapped poetry records 705 -> 717. Ownership policy mappings were unchanged; the increase records the twelve new companion verse records under the existing legacy-evidence audit model.

## What was deliberately left alone

- No doctrine or taxonomy was introduced for the seam. The records stage particular offices, forms, feasts, rooms, keys, and meetings without naming a general condition.
- Existing neighboring records, including `mascots/M-0327`, `mascots/M-0297`, `mascots/M-0305`, `mascots/M-0311`, `reference/FREF-0240-CMRC`, and `reference/FREF-0250-PRDM`, were not edited. Relations point outward from the new records only.
- Inverse companion verse was not manufactured. Reference records received aphorisms, mascot records received aphorism and haiku companions, and lorelog incidents received limerick companions.
- Restricted containment vocabulary was not used. None of the new records meets the conditions for those jurisdictions.

## Verification performed

- `./bin/validate_graph.sh` passed: collection counts and README totals match source, verse hard-break check reported 0 violations, Boris graph diagnostics passed, Cantilever compile and certification passed.
- `python3 scripts/test_relationship_repair.py` passed.
- `./scripts/filed-content-audit.sh` passed: derived poetry-ownership policy check OK; full-tree audit reported 474 source / 1,716 poetry / 273 inherited exception(s); scoped audit reported 474 source / 837 poetry / 14 inherited exception(s); regression ratchet PASS while noting six new source records not yet baselined.
- `./scripts/filed-publish.sh` completed: relationship integrity PASS with 0 findings, relationship recovery check PASS, `llms.txt` exported as valid UTF-8.
