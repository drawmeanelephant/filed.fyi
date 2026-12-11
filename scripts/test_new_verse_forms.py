#!/usr/bin/env python3
"""Regressions for new-form ownership, routing, and residue boundaries."""

import json
import tempfile
import unittest
from pathlib import Path

from fix_verse_hard_breaks import transform_with_scope
from verse_publish_stage import stage_verse_publication
from verse_residue import check_directory
from verse_stage import transform_markdown


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


class NewVerseFormsTests(unittest.TestCase):
    def test_duplicate_placeholders_keep_declared_owner_and_no_legacy_routes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "content"
            for collection in ("aphorisms", "haikus", "limericks", "epitaphs", "virelais"):
                write(root / f"{collection}.md", f"# {collection.title()}\n")
            for number in (1, 2):
                write(root / "mascots" / f"{number}.md", f"""---
title: "Host {number}"
id: mascots/M-000{number}
parent: mascots
status: published
---

# Host {number}

## Related Virelais

### Waiting Verse {number} {{#waiting-verse-{number}}}

A repeated placeholder.  
A line held open.

## Related Epitaphs

### Waiting Inscription {number} {{#waiting-inscription-{number}}}

A repeated inscription.
""")
            for collection, prefix, text in (
                ("virelais", "VIR", "A repeated placeholder.  \nA line held open."),
                ("epitaphs", "EPI", "A repeated inscription."),
            ):
                for number, owner in ((1, 1), (2, 2), (3, 3)):
                    write(root / collection / f"{prefix}-{number}.md", f"""---
title: "Waiting {prefix} {number}"
id: {collection}/{prefix}-000{number}
parent: {collection}
status: published
relations: [relates_to=mascots/M-000{owner}]
---

# Waiting {prefix} {number}

{text}
""")
            host = root / "mascots" / "1.md"
            host.write_text(host.read_text() + "\n### Wrong Host\n\nA unique misplaced inscription.\n")
            write(root / "epitaphs" / "wrong-host.md", """---
title: "Misplaced Inscription"
id: epitaphs/EPI-WRONG
parent: epitaphs
status: published
relations: [relates_to=mascots/M-0002]
---

# Misplaced Inscription

A unique misplaced inscription.
""")
            mapping = Path(tmp) / "map.json"
            redirects = Path(tmp) / "_redirects"
            stage_verse_publication(root, map_output=mapping, redirects_output=redirects)
            entries = {e["id"]: e for e in json.loads(mapping.read_text())["verses"]}
            for collection, prefix in (("virelais", "VIR"), ("epitaphs", "EPI")):
                for number in (1, 2):
                    entry = entries[f"{collection}/{prefix}-000{number}"]
                    self.assertEqual(entry["host_id"], f"mascots/M-000{number}")
                    self.assertEqual(entry["method"], "declared-relation")
                    expected = "waiting-verse" if collection == "virelais" else "waiting-inscription"
                    self.assertEqual(entry["fragment"], f"{expected}-{number}")
                    self.assertNotIn("legacy_path", entry)
                self.assertEqual(entries[f"{collection}/{prefix}-0003"]["method"], "trunk-fallback")
                self.assertNotIn(f"/{collection}/", redirects.read_text())
            self.assertEqual(entries["epitaphs/EPI-WRONG"]["method"], "trunk-fallback")

    def test_residue_and_hard_break_scope_keep_epitaph_prose(self):
        source = """# Host

## Related Virelais

### Song

First line  
Second line

## Related Epitaphs

### Inscription

Wrapped prose is allowed
without forced line breaks.
"""
        staged, _ = transform_markdown(source)
        self.assertIn('class="verse-residue"', staged)
        self.assertIn('>Related Virelais</p>', staged)
        self.assertIn('>Related Epitaphs</p>', staged)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            host = root / "mascots" / "host.md"
            write(host, source)
            self.assertEqual(transform_with_scope(host, root)[1], [])
            write(root / "flat.html", '<h2 id="related-virelais">Related Virelais</h2>')
            self.assertTrue(check_directory(root))


if __name__ == "__main__":
    unittest.main()
