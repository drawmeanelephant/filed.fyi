#!/usr/bin/env python3
"""test_verse_publish_stage.py — Regression tests for staged verse publication.

The transform under test is pre-render-only: canonical Markdown remains in the
input tree, while the staged tree loses standalone verse inputs, gains mapped
public links, carries fallback verse text on collection trunks, and emits the
redirect/map evidence consumed by the post-render gate.

Usage:
    python3 scripts/test_verse_publish_stage.py
"""

import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from verse_publish_stage import (  # noqa: E402
    boris_slug,
    normalize_verse_text,
    stage_verse_publication,
    stable_fallback_anchor,
)

FAILURES = []


def check(label, condition):
    if condition:
        print(f"  ok  {label}")
    else:
        FAILURES.append(label)
        print(f"  !!  {label}")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def fixture_root(tmp):
    root = Path(tmp) / "content"
    write(root / "haikus.md", """---
title: "Haikus"
id: haikus
status: published
---

# Haikus

Count: 1 records.
""")
    write(root / "limericks.md", """---
title: "Limericks"
id: limericks
status: published
---

# Limericks

Count: 1 records.
""")
    write(root / "haikus" / "hai-test.md", """---
title: "Test Haiku"
id: haikus/HAI-0001
parent: haikus
status: archived
---

# Test Haiku


First cold ledger  
Second line of snow  

Third line alone  
""")
    write(root / "limericks" / "lim-fallback.md", """---
title: "Fallback Limerick"
id: limericks/LIM-0002
parent: limericks
status: archived
---

# Fallback Limerick


A fallback verse must remain,  
Its stanza breaks not drift or wane.  
The second beat,  
Is also complete,  
And closes the test refrain.  
""")
    write(root / "mascots" / "001.test-host.md", """---
title: "Test Host"
id: mascots/M-0001
parent: mascots
status: published
relations: [relates_to=haikus/HAI-0001]
---

# Test Host

## Related Haikus

### Test Haiku {#test-haiku-inline}

First cold ledger  
Second line of snow  

Third line alone  
""")
    write(root / "posts" / "linker.md", """---
title: "Linker"
id: posts/POST-0001
parent: posts
status: published
---

# Linker

See [[haikus/HAI-0001|Test Haiku]] and [[limericks/LIM-0002|Fallback Limerick]].
""")
    return root


def test_inline_owner_and_fallback():
    print("== inline owner, link rewrite, fallback, redirects ==")
    tmp = tempfile.mkdtemp(prefix="verse-publication-test-")
    try:
        root = fixture_root(tmp)
        map_path = Path(tmp) / "map.json"
        redirects_path = Path(tmp) / "_redirects"
        html_output = Path(tmp) / "html"
        (html_output / "haikus").mkdir(parents=True)
        (html_output / "haikus" / "stale.html").write_text("stale", encoding="utf-8")

        summary = stage_verse_publication(
            root,
            map_output=map_path,
            redirects_output=redirects_path,
            clean_html_output=html_output,
        )
        check("one inline owner", summary["inline_hosts"] == 1)
        check("one trunk fallback", summary["fallbacks"] == 1)
        check("two wiki links rewritten", summary["wiki_links_rewritten"] == 2)
        check("verse relation stripped", summary["relations_stripped"] == 1)
        check("standalone verse inputs removed",
              not (root / "haikus" / "hai-test.md").exists()
              and not (root / "limericks" / "lim-fallback.md").exists())
        check("stale legacy output directory removed",
              not (html_output / "haikus").exists())

        linker = (root / "posts" / "linker.md").read_text(encoding="utf-8")
        check("inline wiki link rewritten to owner fragment",
              "[Test Haiku](/mascots/M-0001.html#test-haiku-inline)" in linker)
        fallback_anchor = stable_fallback_anchor("limericks/LIM-0002")
        check("fallback wiki link rewritten to trunk fragment",
              f"[Fallback Limerick](/limericks.html#{fallback_anchor})" in linker)
        check("no verse wiki target remains", "[[haikus/" not in linker and "[[limericks/" not in linker)

        host = (root / "mascots" / "001.test-host.md").read_text(encoding="utf-8")
        check("staged relation target removed", "haikus/HAI-0001" not in host)

        haiku_trunk = (root / "haikus.md").read_text(encoding="utf-8")
        limerick_trunk = (root / "limericks.md").read_text(encoding="utf-8")
        check("haiku trunk index uses inline destination",
              'href="/mascots/M-0001.html#test-haiku-inline"' in haiku_trunk)
        check("limerick trunk index uses fallback destination",
              f'href="/limericks.html#{fallback_anchor}"' in limerick_trunk)
        check("fallback body staged on trunk",
              "A fallback verse must remain," in limerick_trunk
              and "Its stanza breaks not drift or wane." in limerick_trunk)
        check("fallback stanza blank line preserved",
              "wane.  \nThe second beat" in limerick_trunk)
        check("fallback anchor explicit",
              f"{{#{fallback_anchor}}}" in limerick_trunk)

        payload = json.loads(map_path.read_text(encoding="utf-8"))
        entries = {entry["id"]: entry for entry in payload["verses"]}
        check("map uses explicit format", payload["format"] == "filed-verse-publication-map")
        check("map inline destination explicit",
              entries["haikus/HAI-0001"]["destination"]
              == "mascots/M-0001.html#test-haiku-inline")
        check("map fallback destination explicit",
              entries["limericks/LIM-0002"]["destination"]
              == f"limericks.html#{fallback_anchor}")
        check("map carries stanza count", entries["haikus/HAI-0001"]["stanza_count"] == 2)

        redirects = redirects_path.read_text(encoding="utf-8")
        check("inline legacy redirect present",
              "/haikus/HAI-0001.html /mascots/M-0001.html#test-haiku-inline 301" in redirects)
        check("fallback legacy redirect present",
              f"/limericks/LIM-0002.html /limericks.html#{fallback_anchor} 301" in redirects)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_normalization_preserves_stanza_boundaries():
    print("== normalization and slug behavior ==")
    left = normalize_verse_text("One  \nTwo\n\n\nThree’\n")
    right = normalize_verse_text("One\nTwo\n\nThree'\n")
    check("typography and blank-run normalization match", left == right)
    different = normalize_verse_text("One\nTwo\nThree'\n")
    check("missing stanza break does not match", left != different)
    check("Boris drops en dashes in slugs",
          boris_slug("SOMA–COMA Cross-Audit Simulation") == "somacoma-cross-audit-simulation")
    check("Boris keeps underscores in slugs",
          boris_slug("Foo & Bar_Baz Quux’s") == "foo-bar_baz-quuxs")


def main():
    test_inline_owner_and_fallback()
    print()
    test_normalization_preserves_stanza_boundaries()
    print()
    if FAILURES:
        print("FAILED:")
        for failure in FAILURES:
            print(f"  - {failure}")
        sys.exit(1)
    print("PASS — staged verse publication behavior is pinned.")


if __name__ == "__main__":
    main()
