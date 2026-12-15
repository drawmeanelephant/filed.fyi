---
title: "Roadside Fuel and Well Custody"
parent: changelog
status: published
tags: ["changelog", "mascots", "lorelog", "reference", "verse"]
---

# Roadside Fuel and Well Custody

**Maintenance ID:** 0.1.00338.roadside-fuel-custody
**Date:** 2026-12-14
**Scope:** Three roadside mascots, fuel inventory and well custody records, and companion verse.

## What changed

- Expanded Pump Razorbackfuel, Texaco Tumbleweed, and Diesel DKDriller through their work with receipts, tank charts, and custody inquiries. Removed unverified claims that connected fictional stations to a specific historic listing or refinery supply chain.
- Added two incidents and two reference instruments: fuel inventory reconciliation and the tracing of well responsibility. The instruments record open questions without certifying a cause, a condition, or a transfer of responsibility.
- Added four aphorism records, two haiku records, two limericks, two epitaphs, and two virelais, with copies on their respective hosts. Added a new aphorism and haiku to each mascot's existing companion records and host copies.

## Research

- The [EPA's inventory-control description](https://www.epa.gov/ust/release-detection-underground-storage-tanks-internal-methods) informed the distinction between measured and book inventory.
- The [Texas Railroad Commission's orphan-well register](https://www.rrc.texas.gov/oil-and-gas/research-and-statistics/well-information/orphan-wells-12-months/) informed the custody inquiry. The Filed forms and incidents are fictional.

## What was deliberately left alone

- Existing mascot identities, archived statuses, and earlier verse remain. Existing mascot aphorism and haiku records already supply those full-suite slots.
- The incidents do not claim that an invented station is a real site or that a discrepancy establishes a leak.

## Verification performed

- `./bin/validate_graph.sh`: passed graph, build, link, HTML ID, verse-publication, and certification checks.
- `./scripts/filed-content-audit.sh`: passed the regression ratchet against 14 existing scoped structural exceptions; 20 newly observed source records are not baselined.
- `python3 scripts/test_relationship_repair.py`: passed.
- `./scripts/filed-publish.sh`: passed the export, relationship integrity, and relationship recovery checks. Its optional `llms.txt` export was unavailable: the local Boris compiler rejected `--input`.

Build, audit, and export outputs used isolated temporary directories under `dist/`.
