# Where the repeated passages came from

**1,539 of the 1,905 stock endings in standalone aphorisms can be removed to recover a complete, attested earlier wording.** They occur in 325 records. In each case, the Git parent has the same component ID and the same text that precedes the ending today, after normalizing display typography. No replacement writing is needed. This recovers the version immediately before the bulk edit, not necessarily the first version anyone wrote.

The other 366 endings require a different decision. Some accompanied a rewrite, some were present when a slot was created, and some came from another record's prose. There is also writing that *originally contained* one of the stock phrases. A global find-and-replace would damage it.

This investigation covers all 2,638 canonical Markdown pages at [the December 3 snapshot][base], including 579 aphorism, 553 haiku, and 584 limerick records. The [data guide](evidence-guide.md) gives the matching rules, limits, and file joins. The [historical diffs](historical.diff) are evidence, not patches to apply.

## The May edit added endings to existing writing

On May 15, [one commit][may15] touched all 346 then-existing aphorism files. Its parent has **one** non-markup body line ending in one of the eight phrases. The child has **1,899**, across all 346 files. These are standalone source lines, not counts inflated by host copies. The [snapshot counts](historical-ending-counts.tsv) separate each phrase and identify placeholder lines.

The [original slot ledger](may-campaign-slots.tsv) also covers writing that did not survive to December. Of those 1,899 May 15 lines, 1,628 kept the parent's prefix in the same slot, 222 changed it, and 49 had no earlier slot. A separate component begins with an HTML comment; its edit is in the ledger but not in the body-line census. Do not confuse the original 1,628 appends with today's 1,539 confirmed recoveries.

For example, the body of Blamey's `003-1` already read:

> Root cause reassigned to a less defendable department. Verification status: External.

The edit kept both sentences and appended “The system kept the ritual and misplaced the function.” It also changed the MDX component's title. Neither title belongs in the recovered body. The current [Blamey aphorism](../../content/aphorisms/APH-003.blamey-mctypoface.md#L12) puts the addition in bold. The underlying aphorism is older: an [earlier edit that day][early-may] replaced “Fault attribution was successfully rerouted to an unrelated module.” Recovery here has a specific target, not an interchangeable choice of earlier drafts.

| Current standalone cases | What the history establishes | Editorial action |
|---:|---|---|
| 1,539 | The surviving prefix matches the parent wording in the same slot. | Recover the prefix; preserve current markup belonging to it. |
| 39 | The prefix matches the parent's words only after ignoring case or punctuation. | Compare the two strings before choosing punctuation or emphasis. |
| 178 | The parent had a different aphorism in that slot. | Compare the two complete readings. Trimming the suffix does not restore the parent. |
| 148 | The slot appeared with the ending. | Do not claim an earlier standalone reading. Check for a prose source. |
| 1 | The Fellowship Steward aphorism was [filed in November][steward] with the ending already present. | No earlier version in this record supports a trim. |

The [ending worklist](ending-worklist.tsv) gives the parent body, introduced body, current prefix, component ID, and coordinates. Of the 1,905, 1,796 trace to the May 15 edit, 108 to a [nine-file May 24 edit][may24], and one to November. The May 24 cases include 99 new slots and nine replacements. A later date on today's Markdown file is not evidence that the addition happened then.

Three counterexamples matter:

- Cssandra's `008-1` already said “Specificity won. Meaning adjusted around the winning selector.” Only “The form remained intact. The situation did not.” was added. Two other phrases, “The form remained intact. The situation did not.” and “Nothing was resolved. The record now looks official.”, already occurred **inside** Bricky's earlier aphorisms. This is why one pre-edit terminal line does not mean one pre-edit use.
- Genny's `028-1` changed from “If it takes 8 hours, it's probably worth it.” to “The system requires itself to exist before it can be created.” *and* a stock ending. Both writings survive in Git. Deleting the ending would select the second, not recover the first.
- For 99 of the replacement or new-slot cases, the prefix already occurs in a non-verse record in the immediate parent: 38 replacements and 61 new slots. [The prose witnesses](earlier-prose-witnesses.tsv) include Neppy Sysdream's mascot description. They establish an earlier textual source, not a previous aphorism in the same slot or permission to transfer ownership.

Repetition also predates the stock-ending bank. “The archive does not forget; it misfiles with conviction.” appeared in 25 mascot files in an [April snapshot][april]. An [early May intake][intake] carried it into eight standalone aphorism files, where different endings later made the full lines look distinct. Recovering their prefixes does not answer whether the shared sentence was meant to recur.

## The civic records accumulated two different problems

On June 7, [one backfill][june] added five aphorisms apiece to 30 records. A [second commit][june2] did the same in five more. The 105 opening aphorisms already existed. The 175 new ones were *appended*, not substituted for those openings. The [opening histories](civic-opening-history.tsv) connect each pre-ending body to the May edit, the renamed file just before the June backfill, and today's text. The [backfill worklist](backfill-worklist.jsonl) gives the five additions, current locations, and an excerpt from each incident.

| Incident | What the added batch discussed | State at the snapshot |
|---|---|---|
| Memorial Quorum Miscount (`MQM`) | Message queue management | Corrected |
| Commemorative Ribbon Schism (`RCS`) | Remote control systems | Corrected |
| Memorial Scholarship Proxy (`MSP`) | Managing service providers | Corrected |
| Kitchen Credit Persistence (`KCL`) | Key control logs, locks, and key exchanges | Open: compare the five lines with the kitchen ledger |
| Auxiliary Kitchen Labor (`AKL`) | Access key logic | Open: compare with the memorial supper ledger |
| Chapter Consolidation (`LODGE-MERGE`) | Merge requests and branches | Open: compare with the consolidation of two local chapters |

The language fits alternate readings of the identifiers much better than the incidents in these examples. That is evidence about the text, not proof of a particular prompt, generator, or intended destination. The [December erratum][dec] corrected three populations on both their standalone and embedded copies. Exclude them from open corrections. Thirteen other populations have a concrete subject-mismatch lead; the remaining 19 are context comparisons, not 19 confirmed errors.

One important recovery is not today's wording. The older `MQM-2` was “We have enough history to pass this, but not enough bodies.” The May edit substituted “The quorum layer read only Present.” plus a stock ending. The [current incident](../../content/lorelog/LLG-0389-MQM.md) and the three historical readings give an editor more information than a suffix detector can.

The scholarship haiku is a separate question. The [May incident][harriet] names Harriet M. Wren. The [June haiku][boy] says “Like the boy we lost.” Both predate the five service-provider aphorisms. The provenance establishes when the two voices coexisted, not whom the speaker meant. Leave the contradiction unresolved.

## Repeated verse has several histories

- **A reference refrain.** [One June 6 intake][seed] introduced the same three haiku in 28 files. All 28 standalone successors retain the ordered opening, starting “Document the truth / The manual stands unchanged / Quiet policy”; their continuations are not identical. Some originals store all three components as literal `\n` escapes on one physical MDX line. The [August editorial review](../../content/changelog/2026-08-07-fnf-haiku-contextual-qa.md#L46) explicitly retained the civic refrain. Fourteen of the 28 current records carry both `civic-benevolence` and `procedural-echo`; 14 do not. Document the common seed without extending the civic ruling to every other subject.
- **A limerick with a replaceable opening.** Twenty-eight records have different first lines and the same last four, ending “And blame it on somebody's cat.” Their earliest matched standalone witnesses fall in three June 7 commits: four in [the expansion][june3], two in [the second backfill][june2], and 22 in [the constraints/backfill commit][june]. The [template inventory](verse-templates.jsonl) records the four shared positions and all variants. Neither exact-poem matching nor removing host duplicates finds this population by itself.
- **The same batch in different targets.** On July 9, four additions of five haiku apiece produced a shared 20-haiku stretch in *Tri-Directive Doctrine & Collisions* and *Progress Without Work*. It is not a duplicate of either complete record. In contrast, one [two-target edit][containment] accounts for the complete five-haiku bodies of *Mascot Containment & Breeding* and *Replacement Without Release*. Compare runs `02` and `06` in the [population worklist](population-worklist.jsonl). The July campaign materials explicitly specify target files, tones, and five-at-a-time appends. The [surviving instructions][prompt] are evidence for that practice, not proof that the July 11 script ran the July 9 edits.
- **A second insertion in the same target.** Htmlie and Kafkey received the [same five aphorisms][apathy]. A [later append][apathy2] repeated three of them within Htmlie and the other two within Kafkey. The [copy-increase table](within-record-additions.tsv) distinguishes the first witness from the commit that made the second copy. In *SOP Amnesia Cascade*, three limericks were already printed twice in the [May 5 revision][glp]. Its later quarantine and restoration history is not the origin of that repetition.
- **Verse native to the hosts.** “A record was signed in the night” was filed directly in 18 lorelogs on [October 9][religion]. Two haiku and a different limerick occur directly in five mascot logs each. None of these four passages has a standalone verse match. The [host-native list](host-native-verse.tsv) gives all 33 current and introductory spans. The [intake docket](../../content/changelog/2026-10-09-religion-pass-core.md#L27) expressly preserved the five mascot logs alongside bespoke standalone verse. The 18 lorelogs were filed as a suite; that common origin is not by itself an individual ruling on the refrain.

Context can reverse a decision. The [August review](../../content/changelog/2026-08-07-fnf-haiku-contextual-qa.md#L26) removed thermal haiku from a door-keeping record but kept thermal language in Boily's record, which documents fan overrides and throttling. *Emission Memory* gives another control: the aphorism about porting an error [names its source](../../content/aphorisms/APH-FREF-0896-EMEM.md#L15), and the [source wording survives](../../content/aphorisms/APH-LLG-0414-WAD.md#L20). Count the resemblance; keep the attribution.

## Publication explains a large share of the matches

The [July inline renderer][inline] deliberately rendered matched verse in host pages. The [August Boris migration][boris] preserved standalone records and materialized host copies. For `KCL`, for example, “Key control logs only track who lost the key last” was at `6abe4416:src/content/aphorisms/APH-LLG-0390-KCL.mdx:38`, absent from the contemporary lorelog source, then present at both `content/aphorisms/APH-LLG-0390-KCL.md:25` and `content/lorelog/LLG-0390-KCL.md:57` in the migration. The batch itself dates to June. The historical standalone ending count is 1,934 on **both sides** of the migration.

At the pinned snapshot, 3,807 canonical source blocks end in one of the eight phrases: **1,905 standalone, 1,819 inside complete host copies, and 83 other occurrences**. Those 83 need local interpretation. They include a punctuation variant in Reboota's mascot page supported only by a parallel witness. Across all verse, [1,536 complete matches](publication-copies.tsv) correspond to selected publication hosts; another 271 complete matches are in other locations. An additional match is not a claim that the publisher or editor chose it.

The totals also include the effects of cleanup. In June, a [separate stub intake][stub] filed “Awaiting procedural interpretation.” with a stock ending in 64 new files. Twenty-one such placeholders survived into Boris; [the September cleanup][cleanup] removed those 21. A surviving historical stub is not recovered literary writing. Conversely, later removals of boilerplate do not prove that every instance of its vocabulary was unintended.

## Start an errata batch

1. For recoveries, start with [recovery-surfaces.tsv](recovery-surfaces.tsv). Its 1,066 `literal_prefix_matches_parent` rows preserve the parent's literal body after the final suffix is omitted, ignoring trailing whitespace. Another 468 retain the wording but differ in source typography or markup. Five format the ending itself. Compare the recorded parent and all host locations; never strip emphasis delimiters from the surviving text.
2. For subject review, start with `subject_mismatch_review` in [backfill-worklist.jsonl](backfill-worklist.jsonl). Keep the opening-three comparison separate from the added-five decision. Where there is no earlier aphorism in an added slot, say so. History does not supply an alternative destination for the batch.
3. For repeated verse, start with runs `02`, `06`, `08`, and `12` in [population-worklist.jsonl](population-worklist.jsonl): partial population, whole population, cross-record plus later local duplication, and duplication already present in an early witness. Use the smaller of the affected spans, not an entire record, as the review unit.
4. For audit development, use the [21 acceptance cases](acceptance-cases.jsonl). They pair raw Git excerpts with expected findings, including when to report reuse but abstain from correction. They are proposed fixtures, not assertions that the current `boris-content-audit` implements these checks.

[base]: https://github.com/drawmeanelephant/filed.fyi/commit/4e70340bf403bf1ee86f636923a7bd89a8b70552
[april]: https://github.com/drawmeanelephant/filed.fyi/commit/875d2b44
[glp]: https://github.com/drawmeanelephant/filed.fyi/commit/23d428b8
[intake]: https://github.com/drawmeanelephant/filed.fyi/commit/24e45438
[early-may]: https://github.com/drawmeanelephant/filed.fyi/commit/0c4a72b9
[may15]: https://github.com/drawmeanelephant/filed.fyi/commit/7dd29f5a
[may24]: https://github.com/drawmeanelephant/filed.fyi/commit/7816940e
[harriet]: https://github.com/drawmeanelephant/filed.fyi/commit/23737b6b
[boy]: https://github.com/drawmeanelephant/filed.fyi/commit/109899b2
[seed]: https://github.com/drawmeanelephant/filed.fyi/commit/c7da0b7f
[june]: https://github.com/drawmeanelephant/filed.fyi/commit/f5951e56
[june2]: https://github.com/drawmeanelephant/filed.fyi/commit/d7fcd308
[june3]: https://github.com/drawmeanelephant/filed.fyi/commit/32e48ae0
[stub]: https://github.com/drawmeanelephant/filed.fyi/commit/e4ea2ba0
[containment]: https://github.com/drawmeanelephant/filed.fyi/commit/37f96399
[apathy]: https://github.com/drawmeanelephant/filed.fyi/commit/5eecbf20
[apathy2]: https://github.com/drawmeanelephant/filed.fyi/commit/13dc9e19
[prompt]: https://github.com/drawmeanelephant/filed.fyi/blob/0f45d360/scripts/poetry-prompt-princess.js#L188-L239
[inline]: https://github.com/drawmeanelephant/filed.fyi/commit/ee575949
[boris]: https://github.com/drawmeanelephant/filed.fyi/commit/8e7db007
[cleanup]: https://github.com/drawmeanelephant/filed.fyi/commit/c31164c8
[religion]: https://github.com/drawmeanelephant/filed.fyi/commit/ef76e41e
[steward]: https://github.com/drawmeanelephant/filed.fyi/commit/de428fd1
[dec]: https://github.com/drawmeanelephant/filed.fyi/commit/e45ec7ca
