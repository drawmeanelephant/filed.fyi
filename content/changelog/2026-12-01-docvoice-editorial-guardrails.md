---
title: "Doc-voice editorial guardrails"
parent: changelog
status: published
tags: ["changelog", "documentation", "voice", "editorial-policy"]
---

# Doc-voice editorial guardrails

**Maintenance ID:** 0.1.00300.docvoice-editorial-guardrails

**Date:** 2026-12-01

**Scope:** `docs/lorewriting.md`, collection counts in `content/changelog.md` and `README.md`. Issue #1061.

## What changed

- Added explicit batch guidance against injected hedges and interjections, including the repeated use of `regrettably`, `of course`, `it seems`, `apparently`, `perhaps`, `naturally`, and `somewhat` across otherwise flat records.
- Added a prohibition on italics used to announce irony, with corrected examples drawn from the doc-voice review.
- Extended the required self-audit so future batches are checked for a uniform editorial persona before delivery.

## What was deliberately left alone

- No archive records were rewritten. The reverted doc-voice batches remain reverted.
- No lint was added for these phrases. They remain legal archival English when a record genuinely requires them; the defect being guarded against is batch-level injection, not vocabulary.
- The external generation pipeline itself is not in this repository. The paste-able lorewriting brief is the control surface available here.

## Verification performed

- `./bin/validate_graph.sh` — passed locally: collection counts and README totals matched Markdown source; Boris graph diagnostics passed; Cantilever compile completed; verse residue check passed; HTML ID audit reported zero duplicate IDs; publication certification passed byte-for-byte.
