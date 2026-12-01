---
title: "Inline Cooklang Pilot on Form 44-FEL"
parent: changelog
status: published
tags: ["changelog", "reference", "cooklang", "presentation", "search"]
---

# Inline Cooklang Pilot on Form 44-FEL

**Maintenance ID:** 0.1.00302.inline-cooklang-pilot
**Date:** 2026-12-01
**Scope:** `content/reference/fref-0945-44fel.md`, the pre-render build scripts, Cantilever, and this docket.

## What changed

- Added one inline administrative recipe, Traditional Fellowship, to `reference/FREF-0945-44FEL` after the filer instructions and before the revision history. The fenced Cooklang body is the only authoring source for ingredients, equipment, timer, and method.
- Added `scripts/cooklang_stage.py`. The staged-copy transform uses the pinned Boris `--cooklang` whole-tree mode on a one-page scratch tree as an adapter, taking the Oliver-backed adapted Markdown and structured recipe facet without implementing a second Cooklang parser or parallel site build. The pilot is capped at one marked recipe.
- `filed-build.sh` and the HTML export in `filed-publish.sh` now compile the same pre-rendered staged input. IR, RAG, Context, and `llms.txt` remain source-based exports; RAG and Context carry the authored inline fence on the host page, not the generated panel.
- Cantilever received a server-rendered recipe panel style with the stable `#traditional-fellowship` heading, visible metadata, accessible group labels, real lists, ordered method, and the storage note. No JavaScript is required to read it.
- Cantilever search now matches query terms on word boundaries, so `do` no longer scores inside `does` or `notification`, and exact multiword phrases receive a coverage-scaled bonus over loose term collections. The unmodified scorer let loose matches for `do`, `not`, and `convene` push the exact method phrase out of the visible results in the full archive.
- Added `scripts/test_cooklang_stage.py` and documented the source-export behavior.
- Changelog count updated 252 -> 253. README totals updated by one.

## What was deliberately left alone

- The host record's entity ID, frontmatter, relations, wording, and place in the reference collection.
- The recipe collection, taxonomy, scaling interface, and every other potential recipe. None exists.
- Standalone recipe publication. The pilot adds no HTML route, graph node, collection child, sitemap URL, or search document beyond the host page section.

## Verification performed

- `python3 scripts/test_cooklang_stage.py` passed, including the pinned Boris adapter smoke test.
- `./scripts/filed-build.sh` passed with verse residue verification, zero duplicate HTML IDs, and publication certification.
- `./scripts/filed-publish.sh` passed with relationship integrity PASS and a valid UTF-8 `llms.txt` export.
- Rendered HTML and search JSON inspection found one host search document and the recipe section at `reference/FREF-0945-44FEL.html#traditional-fellowship`; no standalone recipe document was emitted.
- Cantilever browser checks at desktop and 390px widths found the panel readable, the metadata stacked without overflow on the narrow viewport, and searches for `Traditional Fellowship`, `unattended calendar`, and `Do not convene` returning the host fragment in the visible results.
- `./bin/validate_graph.sh` passed.
