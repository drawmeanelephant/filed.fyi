---
title: "Civic aphorism errata"
parent: changelog
status: published
tags: ["changelog", "aphorisms", "lorelog", "editorial"]
---

# Civic aphorism errata

**Maintenance ID:** 0.1.00307.civic-aphorism-errata
**Date:** 2026-12-03
**Scope:** Memorial Quorum Miscount, Commemorative Ribbon Custody Schism, and Memorial Scholarship Proxy aphorisms and their embedded lorelog copies.

## What changed

- Replaced unrelated message-queue, remote-control, and service-provider aphorism populations with writing grounded in each civic incident.
- Removed generic trailing phrases from the three opening aphorisms in each population. The standalone and embedded copies carry the same text so publication staging can match them.
- Updated the changelog count and README census for this entry.

## What was deliberately left alone

- The unrelated populations were already present in the Boris migration snapshot. Their earlier provenance and intended placement remain unresolved; the removed text remains available in git history.
- The scholarship haiku referring to a boy and the prose naming Harriet Wren remain unchanged. Their relationship is uncertain.
- Record identities, relationship evidence, other verse, and the underlying incidents remain unchanged.

## Verification performed

- `./bin/validate_graph.sh` passed, including graph diagnostics, verse publication checks, HTML ID audit, and certification.
- `./scripts/filed-content-audit.sh` passed the poetry policy drift check and regression ratchet.
- `./scripts/filed-publish.sh` passed relationship integrity and recovery checks and produced valid UTF-8 exports.
- Inspected the rendered host pages for the revised aphorisms; verified all three standalone populations match their embedded copies.
