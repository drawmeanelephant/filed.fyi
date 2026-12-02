# Lorelog verse-writing pilot plan

- **Status:** bounded cohort selected; authoring deferred pending ownership representation
- **Date:** 2026-12-02
- **Generated worklist:** `.tools/content-audit/worklists/missing-coverage.json`

The scoped audit reports thin lorelog verse coverage: 66 of 210 lorelog records
have substantive haiku coverage and 74 of 210 have substantive limerick
coverage. That is editorial visibility, not a defect count. This pilot selects
a small cohort where verse is likely to add archival value and deliberately
leaves the broader counts untouched.

## Constraint found during planning

The pilot should not start by adding unowned satellite verse. Current Filed
policy treats ordinary `relates_to` links as semantic cross-references, not
poetry-ownership evidence. The audit can consume explicit
`filed_poetry_ownership` relations, but Filed has not approved that custom
relation kind for content use. A past migration note explicitly says no
synthetic kinds were introduced despite the compiler's open kind grammar. The
exact-mapping pipeline derives from reviewed recovery evidence; it is not a
place to hand-enter new ownership claims.

Writing satellite poems now would therefore increase the orphan population
without reducing scoped missing coverage. That would make the archive look
busier while making the audit less clear.

The authoring step is deferred behind a small ownership-representation
decision:

1. either approve `filed_poetry_ownership` as a documented Filed relation kind
   for author-intended verse ownership; or
2. extend the canonical evidence pipeline so reviewed post-migration ownership
   evidence can enter `exact_mappings` without hand-editing `policy.json`.

Until one path is chosen, this plan is the bounded pilot artifact. It does not
manufacture ownership metadata. When unblocked, the writing order is
`LLG-0447-SLA` haiku, `LLG-0447-SLA` limerick, `LLG-0418-RSK`,
`LLG-0422-SCP`, then `LLG-0436-ASF`, followed by the validation and audit-delta
review below.

## Selection method

Candidates came from the 124 lorelog records missing both haiku and limerick
coverage in the scoped audit. Selection did not follow report order. The review
favored:

- editorial significance inside the successor-drift and queue-theatre cluster;
- mature records whose factual shape is stable;
- existing relation context and mascot witness behavior;
- a mixture of haiku, limerick, both, and neither;
- avoidance of records where the real problem is already-owned or
  already-written verse that lacks audit-visible ownership.

Many recent lorelog records contain embedded verse-like sections even though no
canonical poetry satellite is mapped. Those embedded sections are relevant
context, but they do not by themselves justify another poem. The pilot avoids
copying filler into satellites merely to improve a count.

## Bounded cohort

| lorelog record | editorial role | planned verse | rationale |
|---|---|---|---|
| `lorelog/LLG-0447-SLA` — Successor Lane, Ancestral Burden | Central successor-drift case: a replacement preserves predecessor obligations while appearing stable. | both | Strongest pilot candidate. The record has a complete causal shape, a mascot witness, and a compact final doctrine. A haiku can hold the false-release image; a limerick can carry the operational sequence. |
| `lorelog/LLG-0418-RSK` — RoboShirker Queue Preservation Event | Queue-theatre threshold case where visible handling survives better than handling. | limerick only | The incident has enough sequence and consequence for a limerick. Haiku is deferred because the record already contains a large embedded haiku block and another short meditation risks duplication. |
| `lorelog/LLG-0422-SCP` — Support Structure for Prior Failure Established | Domestication of an exception until support becomes load-bearing. | haiku only | The record's power is compression: brace, dependency, nonrelease. A short haiku population can carry that shape. It already carries a substantial embedded limerick population. |
| `lorelog/LLG-0436-ASF` — Active State Freshness Event | Freshness metrics suppress deeper review. | limerick only | The procedural sequence is strong enough for narrative verse. Haiku is deferred because the record already contains a large embedded haiku block. |
| `lorelog/LLG-0452-SOMA-COMA-CHRONOLOGY` — SOMA–COMA Conflict Chronology | Synthesis index across an existing conflict sequence. | neither | Excluded as a writing target. The record is a synthesis surface with existing verse material; adding pilot verse would decorate the index rather than clarify an incident. |
| `lorelog/LLG-0921-CURIA-ARCHIVE` through `lorelog/LLG-0941-VEST-QUORUM` | Religious-administration and seam-adjacent batch. | neither | Excluded from this pilot. Compact verse satellites already exist for much of this population but remain audit orphans. The problem is ownership representation, not missing authorship. |

The authored ceiling is therefore **five satellite records across four lorelog
records**: two for `LLG-0447-SLA`, one each for `LLG-0418-RSK`,
`LLG-0422-SCP`, and `LLG-0436-ASF`, and none for the excluded record or batch.
No additional lorelog enters the pilot without maintainer review.

## Authoring rules when unblocked

1. Follow `docs/lorewriting.md`. The procedure carries the joke. No filler
   verse, no editorial winking, no meme vocabulary.
2. Follow existing poetry record layout: collection parent, canonical explicit
   ID, concise title, restrained tags, hard line breaks where the collection
   uses them, and no explanatory prose that repeats the lorelog.
3. Use incident-specific facts rather than generic registry language. Existing
   embedded verse may inform tone but should not be copied wholesale unless it
   already represents the intended canonical poem.
4. Wire ownership only through the approved representation path. Do not use
   generic `relates_to` as a quiet ownership claim.
5. Update affected trunk `Count: N records.` lines and any required totals in
   the same change.
6. Review the audit delta after writing. Coverage-state changes are expected
   for the authored pairs, but the delta still requires inspection rather than
   being assumed beneficial.

## Current coverage delta

No verse content was authored in this planning pass, so the audit delta is
intentionally zero. The current scoped coverage remains 66 substantive lorelog
haiku mappings against 144 missing, and 74 substantive lorelog limerick
mappings against 136 missing. That unchanged delta is the correct outcome for
this pass: the plan avoids fabricating ownership merely to make coverage move.

## Acceptance check for the eventual content patch

The content patch is complete only when:

```sh
python3 scripts/build_content_audit_policy.py --check
./scripts/filed-content-audit.sh
./bin/validate_graph.sh
```

all pass, and the coverage delta names exactly which of the five planned
records became audit-visible. If a record remains orphan because the ownership
mechanism is still unresolved, the patch is not complete.

## Pilot boundary

This plan does not establish a completeness program. It does not set a target
percentage. It does not make missing verse a publication failure. It leaves
most lorelog absence visible as telemetry and tests whether a small number of
mature incident records benefit from formal verse satellites without damaging
the ownership evidence model.
