---
title: "Verse navigation collection-label cleanup"
parent: changelog
status: published
tags: ["changelog", "maintenance", "aphorisms", "haikus", "limericks", "navigation", "publication"]
---

# Verse navigation collection-label cleanup

**Maintenance ID:** 0.1.00321.verse-collection-labels
**Date:** 2026-12-10
**Scope:** `content/aphorisms/`, `content/haikus/`, `content/limericks/`, `scripts/verse_publish_stage.py`, `scripts/check_verse_titles.py`, `scripts/test_verse_titles.py`, `scripts/test_verse_publish_stage.py`, `bin/validate_graph.sh`, `content/changelog.md`, `README.md`

## What changed

- Removed redundant collection labels from 51 verse record titles: 23 limerick records (`limericks/LIM-LLG-0921-CURIA-ARCHIVE` … `limericks/LIM-LLG-0938-CAPTURE-VECTOR` plus `limericks/LIM-SEAM-CLER`, `DOCT`, `PROP`, `STAT`, `SUCC`), 23 haiku records (`haikus/HAI-LLG-0921-CURIA-ARCHIVE` … `haikus/HAI-LLG-0938-CAPTURE-VECTOR` plus `haikus/HAI-SEAM-CLER`, `DOCT`, `PROP`, `STAT`, `SUCC`), and 5 aphorism records (`aphorisms/APH-FREF-0570-CELC`, `APH-FREF-0580-CMPS`, `APH-FREF-0590-CPSP`, `APH-FREF-0600-CCPH`, `APH-FREF-0740-MOC`).
- Shortened the matching `Limericks:` and `Haikus:` first H1s with their titles. Aphorism frontmatter titles dropped the redundant plural suffix while the collection's deliberate `… Aphorisms` H1 furniture stayed intact.
- Generated verse indexes and trunk fallback sections now sort by reader-visible title, case-insensitively, with canonical record ID as the tie-breaker. IDs still own identity; the navigation order is now a finding aid rather than an accession accident.
- Added `scripts/check_verse_titles.py` to the graph gate. The check rejects colonated collection prefixes and plural collection suffixes in verse titles, while preserving the aphorism H1 exception. Added focused regressions for the title check and for title-sorted trunk navigation.

## What was deliberately left alone

- No canonical ID, path, parent, relation, tag, status, verse line, or record body was changed.
- Source file ordering and canonical record IDs remain exactly as filed. Only generated navigation order changed.
- `Stub:` titles were not normalized or hidden. Their suppression and residue behavior are separate archive decisions.
- The Boris compiler and Cantilever theme were not blamed. The defective labels were source metadata, exposed faithfully by the existing publication pipeline.

## Verification performed

- `python3 scripts/test_verse_titles.py` — PASS, 7 tests.
- `python3 scripts/test_verse_publish_stage.py` — PASS, including inverse-ID title-order regression.
- `python3 scripts/check_verse_titles.py content` — PASS.
- `./bin/validate_graph.sh` — PASS.

## Unresolved follow-up

- None. The rail remains long because the archive is large. That is a separate presentation problem.
