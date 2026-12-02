#!/usr/bin/env python3
"""Regression tests for content-audit worklist exports."""

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True

from export_content_audit_worklists import (  # noqa: E402
    duplicate_coverage_worklist,
    export_worklists,
    malformed_verse_worklist,
    missing_coverage_worklist,
    orphan_category,
    orphan_population_worklist,
)

SCRIPT = Path(__file__).resolve().with_name("export_content_audit_worklists.py")


def poetry(record_id, owner=None, poetry_type="haiku", malformed=0, alignment=None):
    return {
        "id": record_id,
        "kind": "poetry",
        "collection": record_id.split("/", 1)[0],
        "source_path": record_id.split("/", 1)[1] + ".md",
        "status": "published",
        "poetry_type": poetry_type,
        "alignment": alignment or ("mapped" if owner else "orphan"),
        "owner": owner,
        "evidence": ["policy"] if owner else [],
        "verse_units": 3,
        "placeholder_units": 0,
        "substantive_units": 3,
        "malformed_units": malformed,
        "density_in_band": False,
        "coverage": None,
    }


def source(record_id, coverage):
    return {
        "id": record_id,
        "kind": "source",
        "collection": record_id.split("/", 1)[0],
        "source_path": record_id.split("/", 1)[1] + ".md",
        "status": "published",
        "poetry_type": None,
        "alignment": None,
        "owner": None,
        "evidence": [],
        "verse_units": 0,
        "placeholder_units": 0,
        "substantive_units": 0,
        "malformed_units": 0,
        "density_in_band": False,
        "coverage": coverage,
    }


def report_fixture():
    return {
        "format_id": "boris-content-audit",
        "schema_version": 1,
        "tool_version": "0.1.0",
        "mode": "poetry",
        "source_root_label": "content",
        "source_revision": "commit:abc123",
        "policy_digest": "digest",
        "collection_filter": ["mascots"],
        "scope": {"type": "source_collection_and_mapped_poetry", "collections": ["mascots"]},
        "totals": {"records_discovered": 5, "source_records": 1, "poetry_records": 4},
        "exceptions": [
            {
                "kind": "duplicate_coverage",
                "severity": "structural",
                "record_id": "mascots/M-0001",
                "detail": "multiple haiku poetry records are mapped to this source record",
            }
        ],
        "records": [
            source("mascots/M-0001", "aphorism:missing,haiku:present_substantive,limerick:missing"),
            poetry("haikus/HAI-0001", "mascots/M-0001", "haiku"),
            poetry("haikus/HAI-0002", "mascots/M-0001", "haiku"),
            poetry("limericks/LIM-0001", "mascots/M-0001", "limerick", malformed=2),
            poetry("aphorisms/APH-SEAM-CLER", None, "aphorism"),
        ],
        "delta": None,
    }


def full_report_fixture():
    report = report_fixture()
    report["collection_filter"] = []
    report["scope"] = {"type": "all"}
    report["records"].extend(
        [
            poetry("aphorisms/APH-LLG-0001-NAV", None, "aphorism"),
            poetry("haikus/HAI-FREF-0020-MAPS", None, "haiku"),
            poetry("limericks/LIM-0002", None, "limerick"),
            poetry("haikus/HAI-MAP-INC-0014", None, "haiku"),
            poetry("limericks/LIM-FFP-0380", None, "limerick", malformed=1),
        ]
    )
    return report


class ExportContentAuditWorklistTests(unittest.TestCase):
    def setUp(self):
        self.report = report_fixture()
        self.full_report = full_report_fixture()

    def test_duplicate_worklist_groups_owner_type_cases(self):
        worklist = duplicate_coverage_worklist(copy.deepcopy(self.report))
        self.assertEqual(worklist["case_count"], 1)
        case = worklist["cases"][0]
        self.assertEqual(case["owner"], "mascots/M-0001")
        self.assertEqual(case["poetry_type"], "haiku")
        self.assertEqual([poem["id"] for poem in case["poems"]], ["haikus/HAI-0001", "haikus/HAI-0002"])

    def test_malformed_worklist_separates_scoped_and_full_records(self):
        worklist = malformed_verse_worklist(copy.deepcopy(self.report), copy.deepcopy(self.full_report))
        self.assertEqual([record["id"] for record in worklist["scoped_records"]], ["limericks/LIM-0001"])
        self.assertEqual(worklist["scoped_records"][0]["alignment"], "mapped")
        self.assertEqual(worklist["scoped_records"][0]["owner"], "mascots/M-0001")
        self.assertEqual(
            [record["id"] for record in worklist["full_records"]],
            ["limericks/LIM-0001", "limericks/LIM-FFP-0380"],
        )
        self.assertIn("not literal counts", worklist["caveat"])

    def test_orphan_categories_match_documented_id_shape_families(self):
        examples = {
            "aphorisms/APH-LLG-0001-NAV": "llg_bound_id_shape",
            "haikus/HAI-FREF-0020-MAPS": "fref_bound_id_shape",
            "limericks/LIM-0002": "numbered_mascot_looking_id_shape",
            "aphorisms/APH-SEAM-CLER": "seam_id_shape",
            "aphorisms/APH-MAP-INC-0014": "map_or_ma_miscellany",
            "limericks/LIM-FFP-0380": "other_miscellany",
        }
        for record_id, expected in examples.items():
            self.assertEqual(orphan_category(record_id), expected)

    def test_orphan_worklist_counts_only_orphan_poetry(self):
        worklist = orphan_population_worklist(copy.deepcopy(self.full_report))
        counts = {category["key"]: category["count"] for category in worklist["categories"]}
        self.assertEqual(counts["llg_bound_id_shape"], 1)
        self.assertEqual(counts["fref_bound_id_shape"], 1)
        self.assertEqual(counts["numbered_mascot_looking_id_shape"], 1)
        self.assertEqual(counts["seam_id_shape"], 1)
        self.assertEqual(counts["map_or_ma_miscellany"], 1)
        self.assertEqual(counts["other_miscellany"], 1)
        self.assertIn("not ownership evidence", worklist["caveat"])

    def test_missing_coverage_worklist_preserves_missing_as_telemetry(self):
        worklist = missing_coverage_worklist(copy.deepcopy(self.report))
        self.assertEqual(worklist["source_count_with_missing_coverage"], 1)
        self.assertEqual(worklist["records"][0]["missing_types"], ["aphorism", "limerick"])
        self.assertIn("not a completion quota", worklist["caveat"])

    def test_export_is_byte_deterministic_and_writes_expected_files(self):
        with tempfile.TemporaryDirectory(prefix="filed-audit-worklists-") as tmp:
            first = Path(tmp) / "first"
            second = Path(tmp) / "second"
            export_worklists(copy.deepcopy(self.report), copy.deepcopy(self.full_report), first)
            export_worklists(copy.deepcopy(self.report), copy.deepcopy(self.full_report), second)
            names = sorted(path.name for path in first.iterdir())
            self.assertEqual(
                names,
                [
                    "duplicate-coverage.json",
                    "duplicate-coverage.md",
                    "malformed-verse.json",
                    "malformed-verse.md",
                    "missing-coverage.json",
                    "missing-coverage.md",
                    "orphan-populations.json",
                    "orphan-populations.md",
                ],
            )
            for name in names:
                self.assertEqual((first / name).read_bytes(), (second / name).read_bytes(), name)

    def test_missing_report_fields_are_explicit_not_zeroed(self):
        report = copy.deepcopy(self.report)
        poem = next(record for record in report["records"] if record["id"] == "haikus/HAI-0001")
        del poem["evidence"]
        del poem["malformed_units"]
        worklist = duplicate_coverage_worklist(report)
        exported = next(poem for poem in worklist["cases"][0]["poems"] if poem["id"] == "haikus/HAI-0001")
        self.assertIsNone(exported["evidence"])
        self.assertIsNone(exported["malformed_units"])
        self.assertEqual(exported["unreported_fields"], ["evidence", "malformed_units"])
        self.assertIn("null means the input report did not provide", worklist["field_reporting"]["convention"])

    def test_previous_report_adds_delta_outputs(self):
        previous = copy.deepcopy(self.report)
        previous["records"][3]["malformed_units"] = 1
        with tempfile.TemporaryDirectory(prefix="filed-audit-worklists-") as tmp:
            out = Path(tmp)
            outputs = export_worklists(copy.deepcopy(self.report), copy.deepcopy(self.full_report), out, previous)
            self.assertIn("delta_json", outputs)
            delta = json.loads(outputs["delta_json"].read_text(encoding="utf-8"))
            self.assertEqual(len(delta["changed_records"]), 1)
            self.assertEqual(delta["changed_records"][0]["id"], "limericks/LIM-0001")

    def test_cli_rejects_non_report_json(self):
        with tempfile.TemporaryDirectory(prefix="filed-audit-worklists-") as tmp:
            root = Path(tmp)
            bad = root / "bad.json"
            good = root / "good.json"
            bad.write_text("{}", encoding="utf-8")
            good.write_text(json.dumps(self.full_report), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--report", str(bad), "--full-report", str(good), "--out", str(root / "out")],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("not a boris-content-audit report", result.stderr)


if __name__ == "__main__":
    unittest.main()
