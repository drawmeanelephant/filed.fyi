# Filed identity metadata

Filed uses Boris entity IDs as stable graph identities. By default, Boris derives identity directly from source paths under `content/` (e.g. `changelog/2026-08-07-docket-convention`). An explicit `id:` override in frontmatter remains available when a stable identity independent of the source path is desired (e.g. `mascots/M-0005`, `reference/FREF-0340-TSAB`).

Validate the graph directly with:

```sh
./bin/validate_graph.sh
```

Boris validates document identity uniqueness, missing collection trunks, invalid parent targets, and graph topology directly during `boris check`.

## Content audit metadata

`boris-content-audit-version.json` pins the standalone audit-tool repository,
commit, and Zig toolchain. `content-audit-baseline.json` is the reviewed
regression-ratchet contract for scoped poetry telemetry. The derived ownership
policy lives under `content-audit-policy/`; regenerate it with
`python3 scripts/build_content_audit_policy.py` and verify it with `--check`.
