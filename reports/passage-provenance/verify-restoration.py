"""Check this one restoration against the investigated tree; never write content.

Pass the restoration commit (not a later tip), or --worktree before committing.
Run verify-evidence.py separately to replay the historical component witnesses.
"""
import io
import runpy
import subprocess
import sys
import tarfile
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
report = Path(__file__).resolve().parent
root = report.parent.parent
evidence = runpy.run_path(str(report / "verify-evidence.py"))
norm, table = evidence["norm"], evidence["table"]
docket = "content/changelog/2026-12-03-may-aphorism-restoration.md"


def snapshot(rev):
    data = subprocess.check_output(["git", "archive", rev, "content"], cwd=root)
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        return {f.name: archive.extractfile(f).read() for f in archive
                if f.isfile() and f.name.endswith(".md")}


def verify(target):
    before = snapshot(evidence["REV"])
    after = (snapshot(target) if target != "--worktree" else
             {p.relative_to(root).as_posix(): p.read_bytes() for p in (root / "content").rglob("*.md")})
    assert after.keys() - before.keys() == {docket} and not before.keys() - after.keys()
    paths = {r["id"]: r["path"] for r in table("records")}
    sources = {(r["record"], r["line"], r["passage"]): r for r in table("ending-worklist")
               if r["disposition"] == "parent_wording"}
    assert set(sources) == {(r["record"], r["line"], r["passage"]) for r in table("recovery-surfaces")}
    wording = {u: (norm(r["parent_body"]), r["ending"]) for (_, _, u), r in sources.items()}
    assert len(sources) == 1539 and len({rid for rid, _, _ in sources}) == 325
    assert all(r["revision"].startswith("7dd29f5a") and r["basis"] == "standalone_lineage"
               and wording[u] == (r["surviving_prefix"], r["ending"]) for (_, _, u), r in sources.items())
    sites = defaultdict(dict)
    roles = Counter()
    for r in table("ending-locations"):
        u, rid, n = r["passage"], r["record"], r["line"]
        if u not in wording:
            continue
        if r["role"] == "standalone":
            assert (rid, n, u) in sources
        assert int(n) not in sites[paths[rid]]
        sites[paths[rid]][int(n)] = wording[u]
        roles[r["role"]] += 1
    assert roles == {"standalone": 1539, "complete_host_copy": 1464, "other_source_match": 75}
    for path, original in before.items():
        if path == "content/changelog.md":
            assert after[path] == original.replace(b"Count: 260 records.", b"Count: 261 records.")
            continue
        if path not in sites:
            assert after[path] == original, path
            continue
        seen = set()
        for n, (old, new) in enumerate(zip(original.splitlines(keepends=True),
                                           after[path].splitlines(keepends=True), strict=True), 1):
            if n not in sites[path]:
                assert new == old, (path, n)
                continue
            prefix, ending = sites[path][n]
            old_body, new_body = old.rstrip(), new.rstrip()
            # Require source-byte prefix identity and keep original trailing spaces and line endings.
            assert old[len(old_body):] == new[len(new_body):] and old_body.startswith(new_body + b" "), (path, n)
            removed = old_body[len(new_body)+1:].decode()
            assert norm(new_body.decode()) == prefix and norm(removed) == ending, (path, n)
            seen.add(n)
        assert seen == sites[path].keys(), path
    print(f"PASS: 1,539 standalone + 1,539 embedded restorations in {len(sites)} files; "
          "all other pre-existing content bytes unchanged except the changelog count.")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        sys.exit("Usage: python3 verify-restoration.py <restoration-commit | --worktree> (without -O)")
    verify(sys.argv[1])
