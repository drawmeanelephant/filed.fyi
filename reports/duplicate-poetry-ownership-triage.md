# Duplicate mascot poetry ownership triage

- **Status:** reviewed disposition record
- **Date:** 2026-12-02
- **Source reports:** `.tools/content-audit/scoped/report.json` and `.tools/content-audit/full/report.json`
- **Generated worklist:** `.tools/content-audit/worklists/duplicate-coverage.json`

This record dispositions the 14 inherited duplicate owner/type cases reported by
`boris-content-audit`. It is evidence review, not a repair queue. No poem was
deleted, rewritten, or remapped for this pass.

## Method

The review compared four evidence classes for each case:

1. the exact mapping in `metadata/content-audit-policy/policy.json`;
2. the accepted legacy evidence rows in `metadata/relationship-map.jsonl`;
3. the titles and source paths of the implicated poetry records;
4. whether the poem text names the mapped mascot or instead reads as a lorelog
   incident record with a mascot association.

`mascotRef` is stronger evidence than `relatedMascots`. `mascotRef` is a
singular author-facing declaration. `relatedMascots` is plural legacy metadata.
It can mean ownership, but it can also describe participation or affiliation.
The review therefore treats `relatedMascots` as real evidence while refusing to
use it as automatic proof when the poem body does not corroborate the mapping.

In this report, “intentional multiple coverage” means multiple distinct poems
of the same type mapped to one owner. It does not mean that one poem has
multiple owners.

## Dispositions

| owner/type | implicated poetry | disposition | evidence and action |
|---|---|---|---|
| `mascots/M-0005` haiku | `haikus/HAI-0005`, `haikus/HAI-0086` | intentional multiple coverage | `HAI-0005` has `mascotRef` and `relatedMascots` evidence. `HAI-0086` has `relatedMascots` evidence and names Bricky in the poem. The texts are distinct records, not duplicates. Keep both mappings. |
| `mascots/M-0005` limerick | `limericks/LIM-0004`, `limericks/LIM-LLG-0401-GLP`, `limericks/LIM-LLG-0403-WBA` | insufficient evidence | All three mappings rest on `relatedMascots`. The GLP and WBA poems name Bricky. The Kaizen poem does not, and its title and ID shape attach it to the lorelog rite. Do not infer a correction from the ID shape. Record the uncertainty and keep the evidence unchanged. |
| `mascots/M-0051` haiku | `haikus/HAI-0051`, `haikus/HAI-LLG-0378-WFA` | insufficient evidence | `HAI-0051` is strongly evidenced as Zooki's mascot haiku. The allocator poem has only `relatedMascots` evidence and does not name Zooki in the poem body. Keep the mapping unchanged, but do not treat the pair as proven intentional multiplicity. |
| `mascots/M-0051` limerick | `limericks/LIM-0250`, `limericks/LIM-LLG-0378-WFA` | insufficient evidence | `LIM-0250` is the distinct Zooki record. The allocator limerick also has only `relatedMascots` evidence and does not name Zooki. No evidence-backed correction is available. |
| `mascots/M-0058` haiku | `haikus/HAI-0058`, `haikus/HAI-0087`, `haikus/HAI-LLG-0385-CEB` | intentional multiple coverage | `HAI-0058` has strong `mascotRef` evidence. The other two have `relatedMascots` evidence and name YamTeams in their poem bodies. The records are distinct coverage surfaces. Keep all mappings. |
| `mascots/M-0058` limerick | `limericks/LIM-0005`, `limericks/LIM-0248`, `limericks/LIM-LLG-0385-CEB` | intentional multiple coverage | All three mappings have `relatedMascots` evidence and all three poem bodies name YamTeams. `LIM-0248` is the direct mascot record; the other two are incident-specific coverage. Keep all mappings. |
| `mascots/M-0073` limerick | `limericks/LIM-0006`, `limericks/LIM-0077` | insufficient evidence | `LIM-0077` is the distinct Datty record. `LIM-0006` is the DMAIC rite poem, has only `relatedMascots` evidence, and does not name Datty. Do not correct by inference. |
| `mascots/M-0075` limerick | `limericks/LIM-0001`, `limericks/LIM-0026` | intentional multiple coverage | Both records name Anlas and have `relatedMascots` evidence. One is incident-specific and one is the long mascot record. Keep both mappings. |
| `mascots/M-0082` limerick | `limericks/LIM-0008`, `limericks/LIM-0131`, `limericks/LIM-LLG-MA-8C-PEPPY-0001`, `limericks/LIM-LLG-MA8C-0006`, `limericks/LIM-LLG-SYS-0008-REINDEX-0002` | insufficient evidence | `LIM-0131` is the distinct MA-LCGU Porter record. The other four are Bin 8C or Mascot Affairs incident poems with only `relatedMascots` evidence and no direct body mention of MA-LCGU Porter. The association may be genuine archival metadata, but ownership is not proven. |
| `mascots/M-0222` haiku | `haikus/HAI-0089`, `haikus/HAI-0222` | intentional multiple coverage | `HAI-0222` has strong `mascotRef` evidence. `HAI-0089` has `relatedMascots` evidence and names Slidey. The records are distinct. Keep both mappings. |
| `mascots/M-0222` limerick | `limericks/LIM-0007`, `limericks/LIM-0204` | insufficient evidence | `LIM-0204` is the distinct Slidey record. `LIM-0007` is the Engagement Labyrinth poem, has only `relatedMascots` evidence, and does not name Slidey. No correction is justified. |
| `mascots/M-0325` haiku | `haikus/HAI-0090`, `haikus/HAI-LLG-MA-8C-PEPPY-0001`, `haikus/HAI-LLG-MA8C-0006`, `haikus/HAI-LLG-SYS-0008-REINDEX-0002` | intentional multiple coverage | All four records have `relatedMascots` evidence and name Peppy in the poem body. They cover distinct Bin 8C and Mascot Affairs incidents. Keep all mappings. |
| `mascots/M-0403` aphorism | `aphorisms/APH-0013`, `aphorisms/APH-0403` | intentional multiple coverage | Both records use `mascotRef` for Htaccessius and contain distinct aphorism populations about the same mascot. This is the clearest proof that one owner can legitimately have multiple poetry records of one type. |
| `mascots/M-0405` limerick | `limericks/LIM-0138`, `limericks/LIM-LLG-0405-MEL` | insufficient evidence | `LIM-0138` has strong `mascotRef` evidence. The rest-request limerick has only `relatedMascots` evidence and does not name Mel. Keep the evidence unchanged and record the uncertainty. |

## Findings

- No owner/type pair was proven to be an incorrect ownership mapping.
- Seven pairs have enough corroboration to count as intentional multiple coverage:
  the two YamTeams pairs, the Bricky haiku pair, the Anlas limerick pair, the
  Slidey haiku pair, the Peppy haiku case, and the Htaccessius aphorism case.
- Seven pairs remain uncertain because the corroborating row is plural legacy
  `relatedMascots` evidence and at least one poem body does not name the mapped
  mascot.
- The one-owner/one-type cardinality assumption is too narrow as a universal
  archive rule. `mascots/M-0403` proves that multiplicity can be intentional
  even under the strongest legacy evidence category.
- The duplicate-coverage report remains useful structural telemetry. It should
  not be read as a deletion list.

## Policy consequence

No mapping evidence changed in this pass, so
`metadata/content-audit-policy/policy.json` did not need regeneration. The
population policy continues to encode the conservative integration-time
decision that `relatedMascots` may be ownership evidence. This triage narrows
the interpretation of the resulting duplicates: corroborated multiplicity is a
valid archival state, while weakly corroborated rows remain uncertainty rather
than false proof.

A future policy revision may split strong `mascotRef` ownership from row-level
`relatedMascots` review. That change would affect hundreds of mappings and is
outside this evidence pass.

## Verification

Generated and inspected with:

```sh
python3 scripts/export_content_audit_worklists.py \
  --report=.tools/content-audit/scoped/report.json \
  --full-report=.tools/content-audit/full/report.json \
  --out=.tools/content-audit/worklists
```

The generated worklist contained the expected 14 owner/type cases before any
mapping changes.
