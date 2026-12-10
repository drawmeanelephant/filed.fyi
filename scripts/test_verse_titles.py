#!/usr/bin/env python3
"""Focused regressions for the verse collection-label title check."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True

from check_verse_titles import check_directory  # noqa: E402


SCRIPT = Path(__file__).resolve().with_name("check_verse_titles.py")


def record(title, h1=None, collection="limericks"):
    h1 = title if h1 is None else h1
    return (
        "---\n"
        f'title: "{title}"\n'
        f"id: {collection}/TEST-0001\n"
        f"parent: {collection}\n"
        "status: published\n"
        "---\n\n"
        f"# {h1}\n\n"
        "Verse body.\n"
    )


class VerseTitleTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="verse-title-check-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def write(self, collection, name, text):
        target = self.root / collection / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        return target

    def test_detects_colonated_prefixes_in_titles_and_h1s(self):
        self.write(
            "limericks",
            "LIM-TEST.md",
            record("Limericks: Subak Scribe", collection="limericks"),
        )
        findings = check_directory(self.root)
        self.assertTrue(any("title begins with redundant collection label" in f for f in findings))
        self.assertTrue(any("first H1 begins with redundant collection label" in f for f in findings))

    def test_detects_plural_title_suffix_without_flagging_aphorism_h1_convention(self):
        self.write(
            "aphorisms",
            "APH-TEST.md",
            record("Metrics of Care Aphorisms", collection="aphorisms"),
        )
        findings = check_directory(self.root)
        self.assertEqual(len(findings), 1)
        self.assertIn("title ends with redundant collection label", findings[0])
        self.assertNotIn("first H1", findings[0])

    def test_detects_plural_h1_suffix_in_exact_mirror_collections(self):
        self.write(
            "haikus",
            "HAI-TEST.md",
            record("Metrics of Care", "Metrics of Care Haikus", collection="haikus"),
        )
        findings = check_directory(self.root)
        self.assertEqual(len(findings), 1)
        self.assertIn("first H1 ends with redundant collection label", findings[0])

    def test_collection_word_inside_a_real_title_is_allowed(self):
        self.write(
            "haikus",
            "HAI-TEST.md",
            record("The Haiku Machine", collection="haikus"),
        )
        self.assertEqual(check_directory(self.root), [])

    def test_exact_plural_collection_title_is_rejected(self):
        self.write(
            "aphorisms",
            "APH-TEST.md",
            record("Aphorisms", collection="aphorisms"),
        )
        findings = check_directory(self.root)
        self.assertTrue(any("title ends with redundant collection label" in f for f in findings))

    def test_single_quoted_title_is_still_checked(self):
        target = self.write(
            "limericks",
            "LIM-TEST.md",
            record("Limericks: Subak Scribe", collection="limericks"),
        )
        target.write_text(
            target.read_text(encoding="utf-8").replace(
                'title: "Limericks: Subak Scribe"',
                "title: 'Limericks: Subak Scribe'",
            ),
            encoding="utf-8",
        )
        findings = check_directory(self.root)
        self.assertTrue(any("title begins with redundant collection label" in f for f in findings))

    def test_cli_is_read_only_and_returns_one_for_findings(self):
        target = self.write(
            "limericks",
            "LIM-TEST.md",
            record("Limericks: Subak Scribe", collection="limericks"),
        )
        before = target.read_bytes()
        result = subprocess.run(
            [sys.executable, str(SCRIPT), str(self.root)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertEqual(target.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
