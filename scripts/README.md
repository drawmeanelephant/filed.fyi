# Filed & Forgotten Utility Scripts

This directory contains the Python, Shell, and automation scripts used to build, validate, audit, and publish the **filed.fyi** archive compiled with **Boris**.

---

## 🛠️ Build & Publication Pipeline Scripts

### 📜 `filed-build.sh`
* **Purpose**: Primary site build pipeline. Executes pre-render inline Cooklang staging (`cooklang_stage.py`) and verse staging (`verse_stage.py`) on a copied content tree, compiles that staged tree with Boris using the Cantilever production theme into `dist/cantilever/`, verifies post-render verse residue (`verse_residue.py`), audits HTML IDs (`audit_html_ids.py`), and executes the mandatory publication certification gate (`certify_publication.py`).
* **Usage**: `./scripts/filed-build.sh`

### 📜 `filed-publish.sh`
* **Purpose**: Generates publication artifacts under `publish/`, including HTML site, Intermediate Representation (IR), RAG data, AI Context projections, sitemap, and `llms.txt`. The HTML export uses the same pre-rendered staged input as the production build; IR, RAG, Context, and `llms.txt` remain source-based exports of `content/`. Runs relationship recovery and validation checks before release.
* **Usage**: `./scripts/filed-publish.sh`

### 📜 `cloudflare-build.sh`
* **Purpose**: CI/CD build script executed during Cloudflare Pages deployment. Provisions Boris and runs the production build pipeline.
* **Usage**: `./scripts/cloudflare-build.sh`

### 📜 `ensure-boris.sh`
* **Purpose**: Performs local-only resolution for the `./bin/boris` compiler binary (`BORIS_BIN`, `./bin/boris` + manifest, or prebuilt/source sibling matching pinned commit). Pass `--provision` or `BORIS_AUTO_PROVISION=1` to permit network downloading of Zig and compiling of Boris. Emits exactly one absolute path on stdout.
* **Usage**: `./scripts/ensure-boris.sh --provision`

### 📜 `clean-binaries.sh`
* **Purpose**: Cleans provisioner-owned compiler artifacts in `bin/` (`bin/boris`, `bin/boris.json`, `bin/boris-content-audit`, and `bin/boris-content-audit.json`). Pass `--cache` or `--all` to clean provisioner build cache (`.tools/`).
* **Usage**: `./scripts/clean-binaries.sh --all`

### 📜 `build-boris-main.sh`
* **Purpose**: Builds the active local Boris main worktree in place (no fetch/checkout) and runs the full Filed publishing bundle against the fresh binary.
* **Usage**: `./scripts/build-boris-main.sh`

### 📜 `filed-migration-ci.sh`
* **Purpose**: Complete CI verification script used to validate corpus integrity, graph relationships, and build outputs.
* **Usage**: `./scripts/filed-migration-ci.sh`

### 📜 `export-rag-types.sh`
* **Purpose**: Builds per-type RAG working-context packs. Resolves the Boris PR #317 binary (`BORIS_PR_BIN`, a reused `bin/boris-pr317` whose `bin/boris-pr317.json` manifest matches the pinned commit, or a fresh build in `.tools/boris-pr317` with Zig 0.16.0), then runs a scoped `--rag` export for each collection directory under `content/`. Replaces `OUT_DIR` (default `publish/rag/`) with `<type>/<type>-NN.md` packs, a `<type>.manifest.json` provenance sidecar per type, and an `INDEX.md` with token counts. Overrides: `BORIS_PR_COMMIT`, `BORIS_PR_REF`, `BORIS_REPOSITORY`, `CONTENT_DIR`, `OUT_DIR`.
* **Usage**: `./scripts/export-rag-types.sh`

---

## 🔍 Graph & Content Audit Helpers

### 📜 `build_content_audit_policy.py`
* **Purpose**: Audits poetry ownership relationships, cross-references, and content categories against the corpus metadata policy under `metadata/content-audit-policy/`.
* **Usage**: `python3 scripts/build_content_audit_policy.py --check`

### 📜 `ensure-boris-content-audit.sh`
* **Purpose**: Resolves or provisions the pinned standalone `boris-content-audit` binary into `bin/` using the commit and Zig toolchain metadata in `metadata/boris-content-audit-version.json`. Emits exactly one absolute binary path on stdout.
* **Usage**: `./scripts/ensure-boris-content-audit.sh --provision`

### 📜 `filed-content-audit.sh`
* **Purpose**: Runs the poetry-policy drift check, builds full-tree and scoped `boris-content-audit` reports under `.tools/content-audit/`, and enforces the committed regression ratchet. Generated reports are local artifacts and are never committed. The wrapper passes explicit revision provenance: `ci:<sha>` in CI, `commit:<sha>` for a clean local worktree, or `commit:<sha>+dirty-worktree` for a dirty local worktree. See `reports/boris-content-audit-integration.md` for lane semantics and upstream caveats, especially [boris-content-audit#3](https://github.com/drawmeanelephant/boris-content-audit/issues/3), [boris-content-audit#4](https://github.com/drawmeanelephant/boris-content-audit/issues/4), and [boris-content-audit#9](https://github.com/drawmeanelephant/boris-content-audit/issues/9).
* **Usage**: `./scripts/filed-content-audit.sh` (add `--provision` when the pinned binary is absent; add `--update-baseline` only when intentionally reviewing and refreshing the ratchet contract)

### 📜 `check_content_audit_baseline.py`
* **Purpose**: Compares the scoped audit report with `metadata/content-audit-baseline.json` while using the full-tree report for malformed verse totals. Fails new structural exceptions, duplicate-coverage multiplicity growth, loss of previously present coverage, malformed-coverage appearance, and growth in malformed verse units while allowing historical baseline findings to remain visible.
* **Usage**: `python3 scripts/check_content_audit_baseline.py --report .tools/content-audit/scoped/report.json --verse-report .tools/content-audit/full/report.json`

### 📜 `export_content_audit_worklists.py`
* **Purpose**: Exports deterministic local triage worklists from the scoped and full-tree audit reports: duplicate coverage, malformed verse units with mapped/orphan alignment, orphan populations, missing coverage, and optional report deltas. Permitted inputs are the report JSON files and, when a human reviewer needs more context, the referenced source paths/frontmatter or reviewed baseline exports; the script itself remains a conservative report consumer. Orphan categories are ID-shape heuristics for investigation, not ownership evidence. JSON nulls and per-record `unreported_fields` mark evidence omitted by the upstream schema rather than silently zeroing or inventing it. Generated output belongs under ignored local tooling directories unless a reviewed snapshot is intentionally committed. Relevant upstream caveats: [boris-content-audit#4](https://github.com/drawmeanelephant/boris-content-audit/issues/4) and [boris-content-audit#5](https://github.com/drawmeanelephant/boris-content-audit/issues/5).
* **Usage**: `python3 scripts/export_content_audit_worklists.py --report .tools/content-audit/scoped/report.json --full-report .tools/content-audit/full/report.json --out .tools/content-audit/worklists`

### 📜 `check_collection_counts.py`
* **Purpose**: **Read-only** source census of Markdown files under `content/`. Checks that each collection trunk declares exactly one `Count: N records.` line matching its nested record count, that every record has a collection trunk, and that the page, trunk, and satellite totals claimed in `README.md` match the source. Not a Boris graph/schema validator.
* **Usage**: `python3 scripts/check_collection_counts.py`

### 📜 `reconcile_counts.py`
* **Purpose**: **Write-mode** twin of `check_collection_counts.py`. Rewrites each collection trunk's `Count: N records.` line and the `README.md` page/trunk/satellite claims so they match the actual Markdown census, then re-runs the read-only check to confirm convergence. Only repairs drift it owns — missing or duplicated `Count:` lines, unowned records, and absent README claims are reported and left for a human. Used by the `Reconcile collection counts` workflow to heal merge-preview count drift on pull requests and `main`.
* **Usage**: `python3 scripts/reconcile_counts.py [--check]` (`--check` is a dry run that reports drift without writing)

### 📜 `normalize_literal_newline_haikus.py`
* **Purpose**: Idempotent syntax normalizer for literal escaped `\n` characters in haikus/limericks verse blocks, converting literal escapes into physical line breaks while preserving frontmatter and prose.
* **Usage**: `python3 scripts/normalize_literal_newline_haikus.py --check`

### 📜 `fix_tag_truncation.py`
* **Purpose**: Detects and repairs truncated tag strings in frontmatter blocks across `content/`.
* **Usage**: `python3 scripts/fix_tag_truncation.py --apply`

### 📜 `remove_stub_verses.py`
* **Purpose**: Removes `### Stub: ...` sections whose body contains one of the known placeholder verses, across all Markdown files under the given directory. Other stub sections are kept. Rewrites files in place (no dry-run mode) and prints a per-file and total removal count.
* **Usage**: `python3 scripts/remove_stub_verses.py content`

### 📜 `audit_html_ids.py`
* **Purpose**: Scans compiled HTML output to ensure unique element IDs and valid anchor navigation targets.
* **Usage**: `python3 scripts/audit_html_ids.py dist/cantilever`

### 📜 `audit_markdown_links.py`
* **Purpose**: Scans Markdown content under `content/` to verify internal relative linkages and cross-record citations.
* **Usage**: `python3 scripts/audit_markdown_links.py content`

---

## 🛡️ Presentation & Certification Gates

### 📜 `cooklang_stage.py`
* **Purpose**: **Pre-render** inline recipe staging for the bounded Cooklang pilot. Rewrites a *staged copy* of the Markdown host so Boris itself renders the recipe panel. The canonical inline fence is copied verbatim to a one-page scratch tree and compiled with the pinned Boris `--cooklang` mode solely to reuse its Oliver-backed parser, structured recipe IR facet, and adapted Markdown; this script does not parse Cooklang or build a parallel site. During the pilot exactly one marked recipe is permitted.
* **Usage**: `python3 scripts/cooklang_stage.py <staged-content-dir> --boris-bin <boris>`

### 📜 `verse_stage.py`
* **Purpose**: **Pre-render** presentation staging. Rewrites a *staged copy* of the Markdown content tree so Boris itself renders the **Related residue** panel — the appended verse sections (`## Related Aphorisms / Haikus / Limericks`) become one labelled panel (`<h2 id="verse-residue">`, id-free `<h3>` labels, `<h4>` poem titles) with all original heading ids preserved, empty/`Stub:`-only sections dropped, and long collections collapsed behind a native `<details>` element. Run automatically by `filed-build.sh` before the Boris compile.
* **Usage**: `python3 scripts/verse_stage.py <staged-content-dir>`

### 📜 `verse_residue.py`
* **Purpose**: **Read-only** post-render verification of certified verse-residue output. Verifies that no flat verse `<h2 id="related-...">` heading survives (i.e. staging ran before Boris) and that TOC links stay clean.
* **Usage**: `python3 scripts/verse_residue.py dist/cantilever`

### 📜 `certify_publication.py`
* **Purpose**: **Mandatory publication evidence gate.** Fails the build unless the complete Boris evidence set under `<html-dir>/_boris/proof/` is present (`artifacts.json`, `checks.json`, `claims.json`, `touches.json`, `proof-pack.json`, `index.html`), every check is `passed`/`not-applicable`, every claim is `verified`, embedded model digests match, the presentation contains no `<script>`, and every committed artifact matches on-disk bytes.
* **Usage**: `python3 scripts/certify_publication.py dist/cantilever`

---

## 🔗 Relationship Recovery & Validation

### 📜 `recover_relationships.py`
* **Purpose**: Manifest-driven relationship recovery tool that maps pre-migration relationships to canonical target IDs using `metadata/relationship-map.jsonl`.
* **Usage**: `python3 scripts/recover_relationships.py --check`

### 📜 `repair_relationships.py`
* **Purpose**: Rebuilds explicit `relations` fields from source Markdown in RAG and Context output directories when Boris exports structural adjacency into `related` blocks.
* **Usage**: `python3 scripts/repair_relationships.py --content content --rag-dir publish/rag`

### 📜 `validate_relationships.py`
* **Purpose**: Validates relationship integrity across `content/`, `rag/`, and `context/` export directories and generates diagnostic integrity reports.
* **Usage**: `python3 scripts/validate_relationships.py --content content --rag-dir publish/rag --context-dir publish/context`

---

## 🧪 Unit & Regression Test Suites

Run test suites individually to verify pipeline components:

* `python3 scripts/test_certify_publication.py` — Tests stale-proof tamper matrix and certification gate invariants.
* `python3 scripts/test_cooklang_stage.py` — Tests inline Cooklang directive extraction, Boris-adapter use, panel shape, and pilot bounds.
* `python3 scripts/test_content_audit_baseline.py` — Tests the poetry-audit regression ratchet transitions and CLI write/check loop.
* `python3 scripts/test_content_audit_policy.py` — Tests poetry ownership mapping and content audit policy verification.
* `python3 scripts/test_ensure_boris.py` — Tests Boris binary resolution and checksum validation.
* `python3 scripts/test_ensure_boris_content_audit.py` — Tests audit-tool binary resolution, manifest verification, and fail-closed provisioning behavior.
* `python3 scripts/test_export_content_audit_worklists.py` — Tests deterministic audit worklist exports, orphan-shape categories, malformed/missing worklists, and delta output.
* `python3 scripts/test_normalize_literal_newline_haikus.py` — Tests literal `\n` normalization safety and idempotency.
* `python3 scripts/test_reconcile_counts.py` — Tests write-mode declared-count repair, convergence, and human-only residue.
* `python3 scripts/test_relationship_repair.py` — Tests relationship repair and export parity.
* `python3 scripts/test_tag_roundtrip.py` — Tests tag parsing and round-trip preservation.
* `python3 scripts/test_verse_residue.py` — Tests post-render verse residue verification.
* `python3 scripts/test_verse_stage.py` — Tests pre-render Markdown verse staging transforms.
