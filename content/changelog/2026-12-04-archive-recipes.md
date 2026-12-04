---
title: "Archive recipes across five records"
parent: changelog
status: published
tags: ["changelog", "reference", "lorelog", "cooklang"]
---

# Archive recipes across five records

**Maintenance ID:** 0.1.00310.archive-recipes
**Date:** 2026-12-04
**Scope:** Existing lorelog and reference records

## What changed

- Added inline recipes for parade routing, scholarship review, forms intake, interpretive training, and emergency change requests.

## What was deliberately left alone

- Existing record identities, relationships, and source-based export behavior remain unchanged.

## Verification performed

- `./bin/validate_graph.sh` passed graph, build, HTML ID, and publication checks.
