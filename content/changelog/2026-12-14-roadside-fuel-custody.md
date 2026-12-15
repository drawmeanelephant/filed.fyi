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
- Refined the reading and witness entries, distinguished a document's date from the dates it records, and revised the two limericks. Removed redundant haiku headings from the new lorelog companions and their source records.

## Research

- The [EPA's inventory-control description](https://www.epa.gov/ust/release-detection-underground-storage-tanks-internal-methods) informed the eighth-inch stick measurement, tank chart, and distinction between measured and book inventory.
- The Texas Railroad Commission's [well-records guide](https://www.rrc.texas.gov/oil-and-gas/research-and-statistics/obtaining-commission-records/oil-and-gas-well-records/) describes historical filings and correspondence. Its [operator-transfer guidance](https://www.rrc.texas.gov/oil-and-gas/compliance-enforcement/hb-2259hb-3134-inactive-well-requirements/transferring-wells-to-new-operators/) distinguishes an approved transfer from a name in a record. The [orphan-well register](https://www.rrc.texas.gov/oil-and-gas/research-and-statistics/well-information/orphan-wells-12-months/) also informed the custody inquiry.
- The Filed forms, facilities, and incidents are fictional. These sources supply details, not rules or findings for the fictional sites.

## What was deliberately left alone

- Existing mascot identities, archived statuses, and earlier verse remain. Existing mascot aphorism and haiku records already supply those full-suite slots.
- The incidents do not claim that an invented station is a real site or that a discrepancy establishes a leak.
- The delivery-ticket epitaph and both virelais remain unchanged.

## Poetry ownership review

The eight new aphorism, haiku, and limerick records each name an existing host and have matching verse on that host. None appears in the legacy relationship manifest used to derive the audit's exact ownership mappings. The two reference aphorisms also fall outside the audit's eligible source collections, and the two lorelog aphorisms fall outside its eligible forms for lorelogs. The four lorelog haiku and limericks are eligible but have no legacy ownership claim. Their unmapped status reflects those policy limits; no ownership mapping or baseline was added.

## Verification performed

- `./bin/validate_graph.sh`: passed graph, build, link, HTML ID, verse-publication, and certification checks.
- `./scripts/filed-content-audit.sh`: passed the regression ratchet against 14 existing scoped structural exceptions; 20 newly observed source records are not baselined.
- `python3 scripts/test_relationship_repair.py`: passed.
- `./scripts/filed-publish.sh`: passed the export, relationship integrity, and relationship recovery checks. Its optional `llms.txt` export was unavailable: the local Boris compiler rejected `--input`.

Build, audit, and export outputs used isolated temporary directories under `dist/`.
