# Malformed verse classification

- **Status:** reviewed disposition record
- **Date:** 2026-12-02
- **Generated worklist:** `.tools/content-audit/worklists/malformed-verse.json`

This record classifies the malformed-unit findings in the current
`boris-content-audit` reports. These are structural findings, not a literal
count of broken poems.

## Method

The auditor splits verse records into blank-line-separated units and applies a
shape check. Haiku-shaped records expect three lines in a unit. Limerick-shaped
records expect five lines in a unit. Units outside those shapes are counted as
malformed.

That shape check is useful telemetry, but the archive also contains epigraphs,
marginal status notes, separator rules, deliberate one-stanza boundary poems,
and stanzas whose line count is part of the wordplay. The disposition therefore
distinguishes **intentional form** from **repairable accident**.

## Classification scheme

| class | meaning | repair posture |
|---|---|---|
| intentional form | The irregularity carries archival or poetic meaning. | Preserve. |
| archival marginalia | A status note, separator, annotation, or displayed verdict is interleaved with otherwise regular stanzas. | Preserve unless presentation is visibly broken. Do not force it into a five-line stanza. |
| deliberate short form | A record intentionally contains an irregular verse unit as part of its form. | Preserve. |
| uncertain irregular stanza | A stanza is irregular and the evidence does not establish whether the deviation is intentional. | Preserve by default. Correct only with local textual evidence. |
| parser boundary limitation | The parser counts non-verse prose or record furniture as a malformed verse block even though the verse units themselves are coherent. | Do not edit the verse to satisfy the count. Escalate or document the boundary limitation. |
| repairable accident | A stanza is broken in a way that interrupts the poem without archival value. | Repair in a separate editorial change. |

## Scoped records

These are the four mapped poetry records currently reported in the scoped lane.

| record | malformed count | class | disposition |
|---|---:|---|---|
| `limericks/LIM-0018` | 1 | archival marginalia | The irregular unit is the displayed status line `ROUTING SUCCESS CONFIRMED`, inserted among otherwise regular five-line stanzas. It reads as an in-world system verdict, not as a broken sixth line. Preserve. |
| `limericks/LIM-0144` | 1 | archival marginalia | The irregular unit is a trailing horizontal-rule artifact after regular stanzas. Preserve unless a presentation pass removes separator rules globally. Do not rewrite the poem. |
| `limericks/LIM-0247` | 1 | intentional form | The seven-line block contains the hyphenation wordplay across `meth-` and `aphorical`. The line break is part of the joke and cannot be normalized without deleting the effect. Preserve. |
| `limericks/LIM-0248` | 37 | archival marginalia | Most counted units are one-line marginal notes, separator rules, italic annotations, and status furniture interleaved with regular five-line stanzas. The count exaggerates the number of damaged poems. Preserve the marginalia as archival evidence. |

No scoped record was classified as a repairable accident.

## Full-tree population

The full-tree worklist reports 52 records with malformed units. This pass
classified all 52 rather than sampling a subset, so the selection rationale is
exhaustive coverage of the current finding population. Their ID-shape coverage
includes LLG-bound, seam, and numbered mascot-looking records. No FREF-bound,
MAP/MA, or other-miscellany malformed records are present in the current
worklist, so those categories had no cases to sample. The records fall into the
same evidence classes rather than into a single cleanup queue.

| population | records | class | disposition |
|---|---|---|---|
| Religious-administration haiku records | `haikus/HAI-LLG-0921-CURIA-ARCHIVE` through `haikus/HAI-LLG-0938-CAPTURE-VECTOR` | parser boundary limitation | The malformed unit is the non-verse `Core counterpart` line before the verse section. The haiku blocks themselves are coherent. Preserve the records; treat this as a parser/content-boundary limitation. |
| Religious-administration limerick records | `limericks/LIM-LLG-0921-CURIA-ARCHIVE` through `limericks/LIM-LLG-0938-CAPTURE-VECTOR` | parser boundary limitation | The malformed unit is the non-verse `Core counterpart` line before the verse section. The limerick stanzas themselves are coherent. Preserve the records; treat this as a parser/content-boundary limitation. |
| Seam records | `haikus/HAI-SEAM-CLER`, `haikus/HAI-SEAM-DOCT`, `haikus/HAI-SEAM-PROP`, `haikus/HAI-SEAM-STAT`, `haikus/HAI-SEAM-SUCC`, `limericks/LIM-SEAM-CLER`, `limericks/LIM-SEAM-DOCT`, `limericks/LIM-SEAM-PROP`, `limericks/LIM-SEAM-STAT`, `limericks/LIM-SEAM-SUCC` | parser boundary limitation | The malformed unit is the pair of non-verse seam/core reference lines before the poem. The seam poems are deliberately small, but the malformed count comes from record furniture rather than the verse shape. Preserve. |
| Scoped long mascot limericks | `limericks/LIM-0018`, `limericks/LIM-0144`, `limericks/LIM-0247`, `limericks/LIM-0248` | intentional form or archival marginalia | Dispositions for these four scoped records are above. Preserve. |
| Indexer Hexley limerick | `limericks/LIM-0113` | uncertain irregular stanza | The repeated-line irregular stanza is consistent with recursive-index voice, but the evidence does not prove whether the repetition is intentional. It is uncertainty rather than proven accident. Preserve by default. |
| Form Shadow Copy limerick | `limericks/LIM-LLG-0244-FSC` | intentional form | The irregular stanza breaks `meaningful` across lines as procedural wordplay. Preserve. |

## Findings

- No verse text was rewritten in this pass.
- No affected record was proven to be a repairable accident.
- The malformed-unit count is not a defect backlog. It is a prompt for local
  classification.
- The largest count, 37 malformed units in `limericks/LIM-0248`, reflects
  archival marginalia density rather than 37 broken limericks.
- The core/seam findings are mostly parser boundary artifacts: meaningful
  non-verse record furniture is counted as a malformed verse block. The verse
  units themselves are coherent.

## Policy consequence

The integration should continue to surface malformed-unit counts as telemetry.
It should not convert those counts into automatic rewrite tasks. Any future
repair must cite the specific stanza and explain why the irregularity is an
accident rather than a deliberate archival effect.

The repeated core/seam pattern is escalated upstream as
[boris-content-audit#9](https://github.com/drawmeanelephant/boris-content-audit/issues/9):
poetry records need a way to keep meaningful non-verse record furniture without
having that furniture counted as malformed verse.
