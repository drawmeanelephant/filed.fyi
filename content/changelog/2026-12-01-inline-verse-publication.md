---
title: "Inline verse publication"
parent: changelog
status: published
tags: ["changelog", "maintenance", "haikus", "limericks", "publication"]
---

# Inline verse publication

**Maintenance ID:** 0.1.00301.inline-verse-publication
**Date:** 2026-12-01
**Scope:** `scripts/filed-build.sh`, `scripts/verse_publish_stage.py`, `scripts/verse_publication_check.py`, `scripts/test_verse_publish_stage.py`, `themes/cantilever/assets/cantilever.js`, `content/changelog.md`. Issue #1066.

## What changed

- Retired standalone public haiku and limerick article routes without deleting or renaming the canonical verse records in `content/`.
- Added a pre-render verse publication staging pass. It maps every verse ID to an explicit public `path#fragment`, prefers complete inline copies in lorelog and mascot hosts, and stages unmatched verse bodies under stable fallback anchors on the collection trunks.
- Rewrites staged wiki links and generated trunk index destinations to the mapped host fragments while preserving source IDs, parents, and relations in the canonical tree.
- Stages a Cloudflare Pages `_redirects` file mapping each legacy `/haikus/*.html` or `/limericks/*.html` URL to its replacement fragment destination and removes legacy verse directories from prior output before compilation.
- Extends the build gate with post-render checks for emitted HTML, search documents, sitemap entries, duplicate fragments, trunk links, mapped destination text, and redirect coverage.
- Teaches the Cantilever browser script to reveal ancestor `<details>` panels when navigation lands on a fragment inside one.

## What was deliberately left alone

- Canonical verse Markdown, record IDs, collection parents, tags, and relations were not edited. All routing mutations happen in `dist/.stage-content` after the canonical tree is copied.
- Certified Boris HTML is not post-processed for verse routing. The only post-compile verse gate remains evidentiary validation.
- Collection census totals were not changed; this was publication routing maintenance, not a change in the number of canonical archive records.

## Verification performed

- `python3 scripts/test_verse_publish_stage.py` — PASS.
- `./scripts/filed-build.sh` — PASS on the full archive, including graph audit, Boris compilation, verse publication certification, HTML ID audit, and publication evidence checks.
- `./bin/validate_graph.sh` — PASS.

## Unresolved follow-up

- Owner choice remains deterministic rather than editorially curated. Where the same complete verse appears in several published hosts, lorelog is preferred over mascots, then mascot-host copy over other surfaces.
