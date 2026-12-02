# Orphan poetry population policy

- **Status:** reviewed policy
- **Date:** 2026-12-02
- **Generated worklist:** `.tools/content-audit/worklists/orphan-populations.json`

The full-tree audit reports **867 orphan poetry records**. In this integration,
orphan means only that the record has no exact owner in the reviewed
`exact_mappings` table. It does not mean that the record is corrupt, unrelated,
unwanted, or incomplete.

Filed treats orphan poetry as a population to understand, not a backlog to
clear.

## Evidence boundary

Ownership is narrower than relation. Boris `relations`, titles, filenames,
numeric prefixes, tags, and nearby subject matter can show affinity, but they
are not ownership evidence. The audit policy accepts only reviewed canonical
relationship evidence. That boundary is deliberate: it prevents the archive
from inventing a single owner where the historical record carries association,
participation, or unresolved ambiguity instead.

An ID shape is an investigative aid. `LLG`, `FREF`, `SEAM`, or a four-digit
number inside a poetry ID may suggest why a record exists. It never proves
which source record owns it.

## Disposition classes

| class | meaning | default action |
|---|---|---|
| intentional orphan | The poem is a boundary, seam, communal, or multi-party artifact for which single-owner mapping would falsify the record. | Preserve as orphan. |
| archival ambiguity | The poem appears associated with a lorelog, reference record, mascot, or incident, but the surviving evidence does not establish singular ownership. | Preserve as orphan. Record uncertainty if reviewed. |
| missing metadata | A local review finds direct ownership evidence that exists in the source artifact but is absent from accepted canonical mapping evidence. | Route to a bounded evidence-review change. Do not infer ownership from the ID shape. |
| true unattached residue | No ownership or editorial association is found. | Preserve unless a separate archival appraisal says otherwise. Orphanage alone is not a deletion reason. |

## Population taxonomy

The current heuristic population is:

| family | count | count by type | policy reading |
|---|---:|---|---|
| LLG-bound ID shape | 408 | aphorism 188, haiku 108, limerick 112 | Mostly archival ambiguity. These records look lorelog-adjacent, but the `LLG` marker is not ownership evidence. They remain valid orphans by default and receive row-level review only when a concrete editorial question names them. Do not bulk-map them to lorelog records. |
| FREF-bound ID shape | 321 | aphorism 112, haiku 98, limerick 111 | Outside the current ownership universe by design, mixed with archival ambiguity. `reference` is not an eligible owner collection, and reference affinity is not ownership. They remain valid orphans in telemetry unless maintainers separately decide that reference ownership is a meaningful archival concept and adopt evidence for it. Do not bulk-map them. |
| Numbered mascot-looking ID shape | 102 | aphorism 21, haiku 24, limerick 57 | High ambiguity. The numbering resembles mascot poetry, but a number is not a mascot reference. These are valid orphans until row-level evidence establishes otherwise. |
| Seam ID shape | 15 | aphorism 5, haiku 5, limerick 5 | Usually intentional orphans. Seam records mediate between mascots and reference records; assigning one owner would erase the boundary function. |
| MAP/MA miscellany | 1 | aphorism 1 | Archival ambiguity. No bulk action; review only if the record becomes editorially relevant. |
| Other miscellany | 20 | aphorism 8, haiku 5, limerick 7 | Mixed archival ambiguity and possible true unattached residue. Preservation is the default; review only as needed. |

The sum is 867. The categories are stable enough for triage, but they remain
heuristics. They must not be promoted into exact mappings.

## Migration and editing rules

1. Do not bulk-remap orphan poetry by ID shape, title similarity, tags,
   semantic `relations`, or collection proximity.
2. Do not delete orphan poetry because it is orphan. Unowned or multiply
   situated verse is a valid archival state.
3. Do not manufacture ownership metadata to make audit output cleaner.
4. Review a record only when there is a concrete editorial reason: a broken
   display, a disputed ownership claim, a new canonical evidence artifact, or
   a bounded verse-coverage project.
5. If review finds direct evidence that was omitted from the recovery inputs,
   document the evidence and change the canonical evidence pipeline through a
   reviewed patch. Do not hand-edit `policy.json`.
6. If review finds only plausible affinity, leave the record orphan and record
   the ambiguity. Uncertainty is a supported final state.
7. Preserve seam records as intentional orphans unless maintainers adopt a
   future ownership model that can represent multiple or boundary ownership
   without collapsing it into one source record.

## Review output standard

A reviewed orphan disposition should name:

- the poetry record;
- the candidate source record or records, if any;
- the evidence inspected;
- the disposition class;
- whether canonical evidence changed; and
- why no mapping was added when uncertainty remains.

This standard keeps the audit useful without pressuring editors to make the
graph falsely tidy.

## Consequence for the ratchet

The orphan count remains full-tree telemetry. It is not a regression target by
itself. The scoped enforcement lane protects the already reviewed exact-mapping
population; the full-tree orphan population remains visible so future editors
can make evidence-backed decisions without treating historical ambiguity as a
bug.
