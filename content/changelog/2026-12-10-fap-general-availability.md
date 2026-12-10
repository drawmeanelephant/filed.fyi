---
title: "Filed Ambassador Program: General Availability"
parent: changelog
status: published
tags: ["changelog", "reference", "posts", "ambassador", "charter", "affiliation"]
---

# Filed Ambassador Program: General Availability

**Maintenance ID:** 0.1.00320.fap-general-availability
**Date:** 2026-12-10
**Scope:** `content/reference/`, `content/posts/`, page-owned FAP assets, `.github/ISSUE_TEMPLATE/`, `.github/workflows/deploy.yml`, `docs/`, one Cantilever responsive-image rule, affected trunk counts and README totals, and this docket.

## What changed

- `content/reference/fref-0955-fap.md`, `reference/FREF-0955-FAP` "Filed Ambassador Program". General-availability charter with three honorific tiers, public-evidence criteria, a three-step application route, non-material benefits, truthful-affiliation rules, withdrawal, removal, reconsideration, and empty current and emeritus rolls.
- Page-owned seal, social-card, and certificate assets under `fref-0955-fap.assets/`: light and dark SVG seals, matching 1024-pixel PNGs, editable SVG and raster social cards, and an editable three-field certificate template. Published paths use the canonical entity ID; inline image references use the source asset tree.
- `.github/ISSUE_TEMPLATE/fap-application.yml`. One public GitHub Issue Form accepting pseudonymous citation names and public evidence. No automatic labels, assignees, tracking store, or private intake channel.
- `docs/fap-guide.md`. One-page practical guide: read one application, reply with one decision, and add one roster line on acceptance. No committee, score, quota, response deadline, waitlist, renewal, or reporting cycle.
- `docs/fap-onboarding.md`. Public self-service guide for accepted ambassadors: equal tiers and benefits, truthful affiliation wording, marks and a three-field certificate, conduct without reporting, one-message withdrawal with a same-message preserve-or-omit choice, and historical-only emeritus status.
- `docs/fap-identity.md`. Seal geometry, Cantilever colour values, typography, clear space, minimum sizes, backgrounds, certificate fields, misuse, and text-only affiliation.
- `content/posts/FFP-0386.md`, `posts/FFP-0386` "The Filed Ambassador Program Is Open". Public announcement linking the charter and live issue-form route.
- `.github/workflows/deploy.yml`. Pull requests now run the graph gate and static build without publishing. The Cloudflare Pages deploy step is restricted to non-PR events on `refs/heads/main`, so a feature branch cannot reach production merely by opening a PR.
- Trunk `Count:` lines updated: reference 168 -> 169, posts 9 -> 10, changelog 270 -> 272 after integrating the concurrent experiments-area-hygiene docket. README totals updated to 2,693 pages and 2,682 satellites after the same integration.

## What was deliberately left alone

- The roster and emeritus roll remain empty. No inaugural ambassador, application, endorsement, statistic, or testimonial was manufactured.
- The fictional Registry of the Open Margin, Clerk of the Unpaid Seal, and Keeper of the Empty Chair are identified as literary material. They have no staff, queue, authority, or assigned work.
- No new collection, doctrine, relation, framework, database, mailing list, private community, or recurring administrative process was introduced.
- `PROJECT-CONTEXT.md` remains an untracked local audit artifact and is not part of the release.
- Restricted containment vocabulary was not used.

## Verification performed

- `./bin/validate_graph.sh` — results recorded in `ledger/evidence/integrated-validation.md`.
- `python3 scripts/test_relationship_repair.py` — results recorded in the same evidence record.
- `./scripts/filed-publish.sh` — results recorded in the same evidence record.
- Targeted issue-form, asset, roster, rendered-page, and constraint audits — recorded under `ledger/evidence/`.

## Unresolved follow-up

- Production deployment and external announcement remain separately authorized release actions.
- Application volume, selection outcomes, and the future desirability of the affiliation are not established by a build.
