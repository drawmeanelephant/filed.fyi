"""Replay this report's citations against Git. No discovery, writes, or audit policy."""
import csv
import hashlib
import json
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

REPORT = Path(__file__).resolve().parent
ROOT = REPORT.parent.parent
REV = "4e70340bf403bf1ee86f636923a7bd89a8b70552"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts"))
from verse_publish_stage import normalize_verse_text


def table(name):
    with (REPORT / (name + ".tsv")).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def items(name):
    with (REPORT / (name + ".jsonl")).open(encoding="utf-8") as f:
        return list(map(json.loads, f))


def norm(s):
    s = re.sub(r"\[\[(?:[^\]|]+\|)?([^\]]+)\]\]", r"\1", s)
    return "\n".join(" ".join(line.split()) for line in normalize_verse_text(s).splitlines()).strip()


def verify():
    # One local Git reader also works after the branch advances.
    batch = subprocess.Popen(["git", "cat-file", "--batch"], cwd=ROOT,
                             stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    @lru_cache(maxsize=5000)
    def lines(rev, path):
        batch.stdin.write(f"{rev}:{path}\n".encode())
        batch.stdin.flush()
        header = batch.stdout.readline().split()
        if len(header) != 3 or header[1] != b"blob":
            raise ValueError(f"No blob: {rev}:{path}")
        body = batch.stdout.read(int(header[2]))
        assert batch.stdout.read(1) == b"\n"
        return body.decode().splitlines()

    def span(rev, path, a, b=None):
        ls = lines(rev, path)
        a, b = int(a), int(a if b is None else b)
        assert 1 <= a <= b <= len(ls), (rev, path, a, b)
        return "\n".join(ls[a-1:b])

    try:
        paths = {r["id"]: r["path"] for r in table("records")}
        catalog = {}
        locations = 0
        for p in items("passages"):
            u, text = p["passage"], p["text"]
            assert u == hashlib.sha256(text.encode()).hexdigest()[:16] and u not in catalog, u
            catalog[u] = text
            for rid, a, b in p["locations"]:
                assert norm(span(REV, paths[rid], a, b)) == text, (rid, a, b)
                locations += 1
        work = table("ending-worklist")
        endings = {r["ending"] for r in work}
        slots = table("may-campaign-slots")
        for row in slots:
            rev, parent, path = row["revision"], row["parent"], row["path"]
            slot = f'id="{row["component_id"]}"'
            assert slot in span(rev, path, int(row["line"])-1)
            body = norm(span(rev, path, row["line"]))
            suffix, = (s for s in endings if body.endswith(" " + s))
            if row["parent_line"]:
                assert slot in span(parent, path, int(row["parent_line"])-1)
                old = norm(span(parent, path, row["parent_line"]))
                expected = "prefix_in_same_slot" if old == body[:-len(suffix)].rstrip() else "slot_rewritten"
                assert row["change"] == expected
            else:
                assert row["change"] == "no_aligned_parent" and not any(slot in s for s in lines(parent, path))
        for row in work:
            rid, path = row["record"], row["legacy_path"]
            current = norm(span(REV, paths[rid], row["line"]))
            assert current == catalog[row["passage"]] == row["surviving_prefix"] + " " + row["ending"], (rid, row["line"])
            after = span(row["revision"], path, row["legacy_line"])
            assert row["historical_body"] == norm(after), (rid, row["revision"], path)
            if row["parent_line"]:
                before = span(row["parent"], path, row["parent_line"])
                assert before.strip() == row["parent_body"], (rid, row["parent"], path)
                if row["disposition"] == "parent_wording":
                    assert norm(before) == row["surviving_prefix"]
                    for rev, n in [(row["parent"], row["parent_line"]), (row["revision"], row["legacy_line"])]:
                        assert f'id="{row["component_id"]}"' in span(rev, path, int(n)-1)
        civic = table("civic-opening-history")
        for row in civic:
            path = row["pre_ending_path"]
            assert span(row["pre_ending_revision"], path, row["pre_ending_line"]).strip() == row["pre_ending_body"]
            assert span(row["ending_revision"], path, row["ending_line"]).strip() == row["ending_body"]
            assert span(row["pre_backfill_revision"], row["pre_backfill_path"], row["pre_backfill_line"]).strip() == row["ending_body"]
            assert span(REV, row["current_path"], row["current_line"]) == row["current_body"]
        cases = items("acceptance-cases")
        anchors = [a for c in cases for a in c["evidence"]]
        for a in anchors:
            assert span(a["revision"], a["path"], *a["lines"]) == a["text"], a
        print(f"{len(catalog)} passages, {locations} source spans; {len(slots)} May slots; {len(work)} ending comparisons; "
              f"{len(civic)} civic opening histories; {len(cases)} cases, {len(anchors)} fixture citations: OK")
    finally:
        batch.stdin.close()
        batch.wait()
        batch.stdout.close()


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Run without -O so the evidence assertions are active.")
    verify()
