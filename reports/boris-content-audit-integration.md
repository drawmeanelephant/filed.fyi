# Boris Content Audit Integration — Pinned Runner and Regression Ratchet

**Status:** ACTIVE
**Date:** 2026-12-02
**Tool:** [`drawmeanelephant/boris-content-audit`](https://github.com/drawmeanelephant/boris-content-audit) `v0.8.2`, commit `a87537230595c4b4e9ed0cf48432a7c1416e0f7f`
**Tool pin:** `metadata/boris-content-audit-version.json`
**Policy digest (SHA-256):** `b2e308857178e885bc924977f7998a1590404fe1af509043ce22e8739b2c86b3`
**Ratchet contract:** `metadata/content-audit-baseline.json`

This report records how the standalone `boris-content-audit` project fits
Filed. The short version: it is useful operational telemetry with a small,
enforceable regression surface. It is not a second compiler, not publication
evidence, and not a license to invent ownership metadata.

---

## 1. What the upstream tool provides

`boris-content-audit` is a deterministic, read-only Zig executable. Its initial
mode, `--mode=poetry`, audits verse presence, canonical parent or relationship
alignment, verse density, placeholders, malformed verse units, and mapping
exceptions. It writes `report.json`, `REPORT.md`, and a static HTML report site
into a caller-selected output directory. It never mutates `content/`.

Useful properties for Filed:

- no Node, JavaScript, package manager, network service, or framework shim;
- stable JSON/Markdown/HTML output with deterministic ordering;
- output ownership checks and atomic report replacement;
- exact policy-driven ownership mappings;
- collection scoping;
- explicit exit-code classes; and
- no generated poetry, assignments, placeholders, or editorial instructions.

The tool observes. Filed decides what, if anything, deserves repair.

## 2. Why a ratchet instead of a purity gate

The archive carries historical ambiguity deliberately. A naive CI lane using
`--fail-on=structural` would fail every pull request on inherited evidence,
including conditions that predate the integration. A report-only lane would be
easier to ignore than the documentation already is.

The integrated lane therefore does three things:

1. runs the audit deterministically on every pull request;
2. uploads the complete full/scoped reports as artifacts and writes the scoped
   executive summary to the GitHub Actions step summary; and
3. enforces `metadata/content-audit-baseline.json`, a reviewed ratchet that
   fails only regressions: new structural exceptions, growth in
   duplicate-coverage multiplicity, loss of previously present coverage,
   appearance of malformed coverage, and growth in malformed verse units
   across the full poetry tree.

New source records may begin unmapped or missing poetry. That remains a valid
archival state. The ratchet surfaces the state but does not retroactively make
every new record carry verse before it is editorially ready.

## 3. Policy correction made during integration

The first dogfood run used `mapping_relation_kinds: ["relates_to"]` from the
original population template. That was wrong for Filed. In this archive,
`relates_to` is a semantic cross-reference, not a poetry-ownership assertion.
The run therefore manufactured ownership ambiguity from ordinary archival
links: 56 scoped structural exceptions, including duplicate claims and
ineligible reference targets.

The population policy now uses the deliberately unassigned kind
`filed_poetry_ownership`. Under the current Boris semantic-relations contract,
lowercase opaque custom relation tokens fit the grammar, so Boris can carry
that token. Boris does not assign it ownership semantics. Filed also does not
use ordinary semantic relations as ownership evidence. Ownership therefore
comes only from the reviewed `exact_mappings` table generated from canonical
recovery evidence. This is the conservative reading required by `rules.md`:
missing or unlinked states are valid; metadata must not be invented to make the
graph look complete.

The same run regenerated `metadata/content-audit-policy/summary.json`. The
committed summary had drifted in its poetry census (`records_total` and
`records_unmapped`) even though `policy.json` still matched. The drift gate now
runs before every audit.

## 4. Two report lanes

`./scripts/filed-content-audit.sh` writes two local, gitignored report trees:

- `.tools/content-audit/full/` — whole-tree telemetry. This lane preserves
  orphan-poem visibility: 1,704 poetry records, 837 mapped and 867 orphan at
  integration time.
- `.tools/content-audit/scoped/` — the enforcement lane. It scopes the two
  eligible source collections (`lorelog`, `mascots`) and their exactly mapped
  poetry. At integration time it contains 468 source records, 837 mapped
  poetry records, and 14 inherited duplicate-coverage structural exceptions.

The split is necessary because the standalone v0.8.2 auditor requires an
explicit frontmatter `id` for every record it indexes. Current Boris and Filed
correctly derive changelog identity from paths. Consequently the full lane
reports 257 `malformed record: missing_id` exceptions, all in `changelog/`.
Those are upstream false positives, not Boris diagnostics or Filed policy
violations. They remain visible in telemetry but are outside the ratchet lane.
Upstream tracks the identity mismatch as
[boris-content-audit#3](https://github.com/drawmeanelephant/boris-content-audit/issues/3).

The lanes have different jobs. The full lane is telemetry. It shows orphan,
missing, malformed, and tool-limitation counts without turning those counts
into quotas. The scoped lane is the regression control. It protects the reviewed
ownership population from silent deterioration while leaving editorial absence
and historical ambiguity visible.

## 5. Integration-time measurements

Scoped enforcement lane:

| metric | value |
|---|---:|
| Source records | 468 |
| Exactly mapped poetry records | 837 |
| Expected coverage pairs | 1,194 |
| Substantive coverage | 801 |
| Missing coverage | 379 |
| Ambiguous coverage | 14 |
| Structural exceptions | 14 duplicate-coverage findings |
| Malformed verse units in scoped mapped poetry | 40 limerick units |

Full-tree telemetry:

| metric | value |
|---|---:|
| Records discovered | 2,614 |
| Poetry records | 1,704 |
| Mapped poetry | 837 |
| Orphan poetry | 867 |
| Verse units | 13,645 |
| Malformed verse units | 23 haiku + 65 limerick |
| Tool-limitation malformed records | 257 changelog `missing_id` findings |

These numbers are telemetry at integration time, not targets. The ratchet does
not require the orphan or missing counts to improve before unrelated work can
land; it prevents them from becoming silently worse in the protected ways
listed above.

Malformed-unit counts need the same care. They mean that the auditor observed a
shape mismatch in a verse unit. They do not mean that the archive contains that
many broken poems. A one-line archival form, overlapping shape failures, or
intentional marginalia can produce counts that need classification before any
content edit is justified.

The follow-up disposition records are:

- `reports/duplicate-poetry-ownership-triage.md` for the 14 inherited duplicate
  owner/type cases;
- `reports/malformed-verse-classification.md` for malformed-unit classes and
  representative orphan cases;
- `reports/orphan-poetry-population-policy.md` for the 867-record orphan
  taxonomy; and
- `reports/lorelog-verse-pilot-plan.md` for the bounded lorelog verse cohort.

## 6. Known upstream limitations and follow-ups

These upstream issues now bound what Filed should expect from this integration:

- [boris-content-audit#3](https://github.com/drawmeanelephant/boris-content-audit/issues/3):
  path-derived identity false positives. This explains the integration-time
  count of 257 changelog `missing_id` findings; the count can move with the
  changelog census.
- [boris-content-audit#4](https://github.com/drawmeanelephant/boris-content-audit/issues/4):
  filtered reports can drop stale exact-mapping findings. Filed's policy drift
  check currently masks this in normal operation because stale committed
  mappings fail `python3 scripts/build_content_audit_policy.py --check` before
  the scoped audit runs. Direct hand-edited policy input would not receive that
  protection.
- [boris-content-audit#5](https://github.com/drawmeanelephant/boris-content-audit/issues/5):
  report provenance and findings need more structured evidence. Until that
  lands, `scripts/export_content_audit_worklists.py` is the local conservative
  consumer for duplicate participants, malformed cohorts, orphan populations,
  and missing-coverage rows. It preserves absent upstream fields as JSON nulls
  and per-record `unreported_fields` rather than treating missing evidence as
  zero or inventing it.
- [boris-content-audit#9](https://github.com/drawmeanelephant/boris-content-audit/issues/9):
  non-verse record furniture can be counted as malformed verse blocks. Filed's
  core/seam malformed-unit findings are therefore parser-boundary telemetry
  pending an upstream or local content-convention decision.
- [boris#1197](https://github.com/drawmeanelephant/boris/issues/1197): Boris
  may expose a canonical machine-readable source model. That would let audit
  tools consume compiler identity and frontmatter semantics instead of cloning
  them.

The wrapper passes an explicit `--revision` value. CI runs use `ci:<sha>`.
Local runs use `commit:<sha>` for a clean worktree or
`commit:<sha>+dirty-worktree` when the worktree has uncommitted or untracked
changes. The value is provenance, not a claim that the committed revision alone
describes a dirty tree.

## 7. Toolchain constraints

The upstream repository builds with Zig 0.16. The host's Zig 0.17.1 compiler
fails before compiling source because the build script uses the Zig 0.16 build
API. For that reason the integration pins both:

- the audit-tool commit (`a87537230595c4b4e9ed0cf48432a7c1416e0f7f`), and
- the Zig version/checksums (`0.16.0`) in
  `metadata/boris-content-audit-version.json`.

`./scripts/ensure-boris-content-audit.sh` follows the existing
`ensure-boris.sh` contract: explicit binary first, verified local binary and
manifest second, exact-commit sibling source when available, and network
provisioning only with `--provision` or
`BORIS_CONTENT_AUDIT_AUTO_PROVISION=1`. Stdout is exactly one binary path.

One upstream inconsistency is preserved in reports: the CLI identifies itself
as `boris-content-audit/0.8.2`, while `report.json` carries `tool_version:
"0.1.0"`. Because the commit is pinned, this is deterministic but confusing.
It is upstream evidence, not something Filed rewrites.

## 8. Operational commands

Normal local use:

```sh
./scripts/filed-content-audit.sh
```

First-time local provisioning:

```sh
./scripts/filed-content-audit.sh --provision
```

Intentional baseline refresh, only after reviewing the audit diff:

```sh
./scripts/filed-content-audit.sh --update-baseline
git diff -- metadata/content-audit-baseline.json metadata/content-audit-policy/
```

Supporting checks:

```sh
python3 scripts/build_content_audit_policy.py --check
python3 scripts/test_content_audit_policy.py
python3 scripts/test_content_audit_baseline.py
python3 scripts/test_ensure_boris_content_audit.py
```

The publication gate remains `./bin/validate_graph.sh`. The content audit is
additional development telemetry and CI regression control; it does not alter
Boris graph semantics, publication certification, or archive canon.

## 9. Verification already performed during integration

Executed against the working tree before writing this report:

```text
python3 scripts/build_content_audit_policy.py --check
  PASS — committed policy.json and summary.json match fresh deterministic generation

python3 scripts/test_content_audit_policy.py
  PASS — all 16 checks passed

python3 scripts/test_content_audit_baseline.py
  PASS — 12 tests passed

python3 scripts/test_ensure_boris_content_audit.py
  PASS — 4 tests passed

./scripts/ensure-boris-content-audit.sh --provision
  PASS — built bin/boris-content-audit at pinned commit a8753723 with Zig 0.16.0

./scripts/filed-content-audit.sh
  PASS — policy check passed; full and scoped reports generated;
  ratchet passed with 14 baseline structural exceptions and 468 source records checked
```

Final publication validation is recorded in the maintenance docket for this
change rather than asserted before it ran.
