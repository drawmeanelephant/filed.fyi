# Evidence guide

All unqualified locations refer to Filed commit `4e70340bf403bf1ee86f636923a7bd89a8b70552`. Historical locations carry their own commit, path, and line. Ranges are one-based and inclusive. A passage key is the first 16 hex characters of the SHA-256 digest of its normalized UTF-8 text. It identifies wording in this report, not an archive record. Use the existing canonical ID for the record.

## Read the files

| File | Unit and use |
|---|---|
| [records.tsv](records.tsv) | One row per canonical Markdown file, including trunks. Maps `id` to `path`, collection, and title. |
| [passages.jsonl](passages.jsonl) | One row per cited normalized block. `locations` lists `[record_id, first_line, last_line]`. The catalog contains cited evidence, not every paragraph in the archive. |
| [ending-worklist.tsv](ending-worklist.tsv) | One current standalone occurrence per row, plus one host-only spelling (`basis=parallel_text_witness`). `parent_body` is the earlier source body; `surviving_prefix` and `historical_body` are normalized. A blank parent body is not an invitation to invent one. |
| [recovery-surfaces.tsv](recovery-surfaces.tsv) | The 1,539 same-slot recoveries only, split by literal source comparison. `complete_host_locations` is a comma-separated list of `id:line` matches. An empty list does not rule out a partial, quoted, or differently formatted host match. |
| [ending-locations.tsv](ending-locations.tsv) | Every terminal occurrence in a canonical body block, classified as standalone, within a complete host copy, or other. `complete_sources` can contain more than one standalone ID; the row still counts as one occurrence. |
| [historical-ending-counts.tsv](historical-ending-counts.tsv) | Eight rows per historical snapshot, one per ending. Sum `ending_lines` across phrases. `files_scanned` and `files_with_any_ending` repeat across those eight rows; do not sum them. `placeholder_lines` is a subset. |
| [may-campaign-slots.tsv](may-campaign-slots.tsv) | The original two May edit populations, whether or not today's source has the line. Look up `path:line` in `revision` and `path:parent_line` in `parent`. `slot_rewritten` includes case or punctuation changes. `source_form` separates a comment-leading component from ordinary body lines. |
| [earlier-prose-witnesses.tsv](earlier-prose-witnesses.tsv) | Earlier non-verse uses of prefixes without a matching prior aphorism body. Join on `revision=parent` **and** `prefix=surviving_prefix`. |
| [backfill-worklist.jsonl](backfill-worklist.jsonl) | One of 35 records per line. Five additions have legacy line numbers and all current exact locations. `host_context` is a sample, not the whole incident. `corrected` cases are controls. |
| [civic-opening-history.tsv](civic-opening-history.tsv) | Three openings for each of those 35 records. Read left to right: component and immediate pre-ending body, introduced version, pre-backfill file and line, current source. The May body is also the June pre-backfill body. |
| [publication-copies.tsv](publication-copies.tsv) | One complete verse sequence in a host, including exact bounds. `role=selected` means publication chose that host; `additional_full_match` means it did not. `publication_method` is the decision for the verse, not an endorsement of every listed host. |
| [repeated-blocks.tsv](repeated-blocks.tsv) | Cross-record exact matches under normalization. `source_spellings=1` means one literal spelling at all cited locations. `verse_records` counts distinct standalone verse records, not hosts. |
| [repeated-sentences.jsonl](repeated-sentences.jsonl) | Recurrent sentences of at least four words in single-line standalone aphorism blocks. Locations are `[record_id, line, passage_key]`. A two-sentence ending is one ending in the worklist but can yield two sentence matches here. |
| [record-overlaps.tsv](record-overlaps.tsv) | Pairs of standalone records sharing at least two distinct non-furniture blocks of at least four words. Lists the keys; order is not required. |
| [population-worklist.jsonl](population-worklist.jsonl) | Fifteen observed ordered runs, including repeats within a record. `whole` refers to all extracted body blocks of that member, not the file with its frontmatter and headings. Cases can overlap. |
| [near-pairs.tsv](near-pairs.tsv) | Pairs of distinct passage keys with similar word sequences. Join **both** keys to the passage catalog. These are candidates, not an error score. |
| [verse-templates.jsonl](verse-templates.jsonl) | Three- or five-line variants sharing at least two lines in the same positions across standalone records. Positions start at one. Families can overlap. |
| [verse-origins.tsv](verse-origins.tsv) | Earliest matched witness on the traced source lineage for each selected record and passage. `unit` matches normalized text; `case_or_punctuation` matches the word sequence only. |
| [source-transfers.tsv](source-transfers.tsv) | 370 surviving passage transfers in 45 records. Read the deleted path at `transfer_commit^` and the receiving path at `transfer_commit`. `common_units` is the size of the overlap used to identify the receiving file, not a new count per row. |
| [within-record-additions.tsv](within-record-additions.tsv) | Witnessed increases from one or more copies to more copies in an existing file. Absence from this table does not exclude repetition already present in the first version. |
| [host-native-verse.tsv](host-native-verse.tsv) | Four specific verse blocks in 23 host files. For each of the 33 placements: current span, introduction span, and the parent in which the host file did not exist. |
| [historical.diff](historical.diff) | Fifteen path-scoped Git diffs. Separate the component title from its body and the hunk's context from its additions. These are not proposed changes to the present tree. |
| [acceptance-cases.jsonl](acceptance-cases.jsonl) | Each case has a stable name, a rule, expected outcomes, and named excerpts with `revision`, `path`, `lines`, and literal `text`. Corpus totals describe the pinned archive, not the number of sample excerpts in the case. |

## How comparisons work

**Corpus.** The source is `content/**/*.md`, not `dist/`, search excerpts, or compiled HTML. Frontmatter and headings are excluded. A contiguous set of nonblank lines is a block; one stanza is not one line. A record can have both embedded poems and original prose. Exact matching preserves line order, case, and meaningful punctuation. It compares wiki-link display text, uses Filed's `normalize_verse_text` for rendered typography, paired emphasis, and backticks, and collapses whitespace within each line. Source spellings and raw Git citations remain separately inspectable.

**Exact matches.** The cross-record table requires at least four words if a standalone verse record contains the block, eight otherwise. The 13,252 matches divide into 12,719 `publication_copy`, 345 `other_body_witness`, 80 `distinct_verse_records`, 54 `record_furniture`, and 54 `other_repeated_prose`. The labels are routing hints. `publication_copy` means the *other* occurrences sit inside matching complete host sequences; it says nothing about whether the underlying writing fits the subject. `other_repeated_prose` means no standalone verse witness, and can include a poem inside a host.

**Host copies.** The investigation used Filed's publication map and candidate-host matching, then compared the full ordered sequence of standalone blocks at specific host lines. A title, shared hashtag, owner number, one matching line, or a graph edge does not establish a publication copy. A complete match in a different host is recorded even when the publisher uses a trunk fallback. For ownership decisions, consult the separate [duplicate-ownership triage](../duplicate-poetry-ownership-triage.md).

**Near matches.** At least one side has a standalone verse witness. Strip one of the eight known terminal phrases first; otherwise a shared closer can make unrelated prefixes seem similar. Candidate blocks have at least six case-folded word tokens, one shared three-token sequence, and occurrences spanning at least two IDs. `difflib.SequenceMatcher(..., autojunk=False)` must score at least 0.82 on the remaining ordered tokens. This misses paraphrases without a shared trigram, short rewrites, and host-only near matches. The line-position template search is independent of this score. Neither test measures subject appropriateness.

**History.** The historical pass compared MDX component bodies, plain Markdown blocks, and parent/child Git blobs. It followed file renames backward from the last pre-Boris source using `metadata/relationship-map.jsonl`, with a unique same-name fallback. For two consolidation commits, a deleted donor had to match at least three entire units in a uniquely best receiving file. Those transfers explain why a simple `git blame` or a search under today's `content/` misses older versions. “Earliest witness” is bounded by this trace; it is not proof of first composition or of a unique donor anywhere in the archive. Historical lines containing several escaped MDX components can legitimately have the same start and end for several units.

**Recovery.** The unit of comparison is a body in a component slot, not the MDX title or slug. Parent text equal to today's normalized prefix supports `parent_wording`. Word equality alone supports only `case_or_punctuation`; a different body in the same slot is `different_parent_wording`. The parallel mascot witness is not part of the 1,905 standalone denominator. Historical counts use physical aphorism source lines, excluding markup-leading lines, imports, headings, and title/description metadata. They are not counts of phrase substrings, component titles, lines inside comments beginning with markup, or rendered copies.

**Limits.** The inventory is broad, not a semantic search of every paraphrase. A member can have a common seed, a later continuation, a cited passage, and an inline host at once. A close match, an acronym expansion, or a campaign's name cannot identify an intended owner. The investigation proposes no graph changes.

## Replay the evidence

From the repository root, with the cited Git objects available:

```sh
python3 reports/passage-provenance/verify-evidence.py
git show 7dd29f5a -- src/content/docs/aphorisms/008.cssandra-cascade-aphorisms.mdx
git show f5951e56 -- src/content/docs/aphorisms/APH-LLG-0390-KCL.mdx
git grep -l -F 'Document the truth' c7da0b7f -- src/content/docs/haikus
```

The first command replays the frozen passage, May slot, ending, civic, and fixture citations; it does not scan for new findings or apply edits. TSV files use standard CSV quoting with a tab delimiter, so use a TSV reader rather than splitting text on newlines. The following query reads the actual review lanes:

```sh
python3 - <<'PY'
import collections, csv
with open("reports/passage-provenance/ending-worklist.tsv", newline="") as f:
    print(collections.Counter(r["disposition"] for r in csv.DictReader(f, delimiter="\t")
                              if r["basis"] == "standalone_lineage"))
PY
```
