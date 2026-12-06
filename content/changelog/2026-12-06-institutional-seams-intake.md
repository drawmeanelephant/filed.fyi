---
title: "Institutional Seams Intake: Deficiencies, Loans, Custody"
parent: changelog
status: published
tags: ["changelog", "mascots", "lorelog", "reference", "aphorisms", "haikus", "limericks", "institutional-seams", "controlled-deficiency", "unsigned-custody"]
---

# Institutional Seams Intake: Deficiencies, Loans, Custody

**Maintenance ID:** 0.1.00311.institutional-seams-intake
**Date:** 2026-12-06
**Scope:** `content/reference/`, `content/mascots/`, `content/lorelog/`, `content/aphorisms/`, `content/haikus/`, `content/limericks/`, trunk count declarations, README totals, and this docket. Fifteen greenfield records, plus this docket.

## What changed

- `content/reference/fref-0949-cdr.md`, `reference/FREF-0949-CDR` "Form CD-4 — Controlled Deficiency Return". An assurance instrument for controlled deficiencies filed where a functioning asset cannot otherwise produce enough correction to demonstrate attentiveness.
- `content/reference/fref-0950-scd.md`, `reference/FREF-0950-SCD` "Stable-for-Controlled-Display Loan Circular". Handling guidance for objects whose conservation language becomes administratively available for loan without making travel safe.
- `content/reference/fref-0951-ucr.md`, `reference/FREF-0951-UCR` "Form 5-UCR — Unsigned Custody Receipt". A receipt for objects too well recovered to be lost and too unattached to be assets.
- `content/lorelog/LLG-0945-GANTRY-DEFICIENCY.md`, `lorelog/LLG-0945-GANTRY-DEFICIENCY` "Controlled Deficiency at Gantry Lane Pumping Station". A competent pump keeper, an insurer's corrective-action cadence, and margins carrying the actual maintenance instruction.
- `content/lorelog/LLG-0946-SANATORIUM-QUILT.md`, `lorelog/LLG-0946-SANATORIUM-QUILT` "Conservation Success and the Loan of Object 71-Q". A stabilized sanatorium quilt, a blank collection line, a successful loan, and an acceptable alteration.
- `content/lorelog/LLG-0947-BELLWOOD-PLAQUE.md`, `lorelog/LLG-0947-BELLWOOD-PLAQUE` "Receipt for the Bellwood Bench Plaque". A memorial plaque passed between reasonable offices until presence remains without custody.
- `content/mascots/944.visitor-in-lost-property.md`, `mascots/M-0944` "Visitor in Lost Property". Occupant of the awaiting-clarification shelf: physically present, locally remembered, and administratively impossible to receive.
- Companion verse wired by collection convention: reference aphorisms `APH-FREF-0949-CDR`, `APH-FREF-0950-SCD`, and `APH-FREF-0951-UCR`; mascot aphorism `APH-0944` and haiku `HAI-0944`; lorelog limericks `LIM-LLG-0945-GANTRY-DEFICIENCY`, `LIM-LLG-0946-SANATORIUM-QUILT`, and `LIM-LLG-0947-BELLWOOD-PLAQUE`.
- Trunk `Count:` lines updated: reference 162 -> 165, mascots 261 -> 262, lorelog 213 -> 216, aphorisms 579 -> 583, haikus 553 -> 554, limericks 584 -> 587, changelog 264 -> 265. README totals updated by sixteen.
- `metadata/content-audit-policy/summary.json` regenerated deterministically: poetry records 1,716 -> 1,724 and unmapped poetry records 717 -> 725. Ownership policy mappings were unchanged; the increase records the eight new companion verse records under the existing legacy-evidence audit model.

## What was deliberately left alone

- No new doctrine, master taxonomy, or named theory of symbolic completion was introduced. The records remain attached to pumps, quilts, plaques, forms, shelves, offices, and signatures.
- No mascot was manufactured for the pump keeper or the conservator. Their records concern competent human practice and are not improved by personifying the failure around them. One mascot was admitted only where the unattached-object condition itself recurs as a custody presence.
- Inverse companion verse was not manufactured. Reference records received aphorisms, the mascot received aphorism and haiku companions, and lorelog incidents received limerick companions.
- The exploratory dossier, drafts, reviews, and fridge candidates in `experiments/institutional-seams/` were treated as intake evidence rather than copied as canon. Their scaffolding and assessments were not carried into the records.
- Existing neighboring records were not edited. Relations point outward from the new records only.

## Verification performed

- `./bin/validate_graph.sh` passed: collection counts and README totals match source; verse hard-break check reported 0 violations; Boris graph diagnostics passed; verse publication staged 1,724 verses; HTML ID audit reported 0 pages with duplicate IDs and 0 duplicate occurrences; Cantilever certification and build passed.
- `python3 scripts/test_relationship_repair.py` passed.
- `./scripts/filed-content-audit.sh` passed: derived poetry-ownership policy check OK; full-tree audit reported 478 source / 1,724 poetry / 279 inherited exception(s); scoped audit reported 478 source / 837 poetry / 14 inherited exception(s); regression ratchet PASS while noting ten new source records not yet baselined.
- `./scripts/filed-publish.sh` completed: relationship integrity PASS with 0 findings and 3,206 canonical relationship(s) across 1,502 records; relationship recovery check PASS; `llms.txt` exported as valid UTF-8.
