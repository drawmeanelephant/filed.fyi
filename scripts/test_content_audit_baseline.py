#!/usr/bin/env python3
"""Regression tests for the content-audit baseline ratchet."""

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True

from check_content_audit_baseline import check_report, extract_baseline  # noqa: E402

SCRIPT = Path(__file__).resolve().with_name("check_content_audit_baseline.py")


def source_record(record_id, coverage):
    return {
        "id": record_id,
        "kind": "source",
        "collection": record_id.split("/", 1)[0],
        "source_path": record_id + ".md",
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
        "mode": "poetry",
        "tool_version": "0.1.0",
        "policy_digest": "digest",
        "scope": {
            "type": "source_collection_and_mapped_poetry",
            "collections": ["lorelog", "mascots"],
        },
        "records": [
            source_record("mascots/M-0001", "aphorism:present_substantive,haiku:missing"),
            source_record("lorelog/LLG-0001", "haiku:present_substantive,limerick:missing"),
        ],
        "exceptions": [
            {
                "severity": "structural",
                "kind": "duplicate_coverage",
                "record_id": "mascots/M-0001",
                "detail": "multiple haiku poetry records are mapped to this source record",
            }
        ],
        "verse_totals": [
            {"type": "aphorism", "malformed_units": 0},
            {"type": "haiku", "malformed_units": 2},
        ],
    }


class ContentAuditBaselineTests(unittest.TestCase):
    def setUp(self):
        self.report = report_fixture()
        self.baseline = extract_baseline(self.report)

    def test_identical_report_passes(self):
        failures, notes = check_report(copy.deepcopy(self.report), copy.deepcopy(self.baseline))
        self.assertEqual(failures, [])
        self.assertEqual(notes, [])

    def test_new_structural_exception_fails(self):
        report = copy.deepcopy(self.report)
        report["exceptions"].append(
            {
                "severity": "structural",
                "kind": "duplicate_coverage",
                "record_id": "mascots/M-0002",
                "detail": "multiple limerick poetry records are mapped to this source record",
            }
        )
        failures, _ = check_report(report, copy.deepcopy(self.baseline))
        self.assertTrue(any("new structural exception" in failure for failure in failures))

    def test_resolved_structural_exception_is_note_not_failure(self):
        report = copy.deepcopy(self.report)
        report["exceptions"] = []
        failures, notes = check_report(report, copy.deepcopy(self.baseline))
        self.assertEqual(failures, [])
        self.assertTrue(any("resolved structural exceptions" in note for note in notes))

    def test_substantive_coverage_regression_fails(self):
        report = copy.deepcopy(self.report)
        report["records"][0]["coverage"] = "aphorism:missing,haiku:missing"
        failures, _ = check_report(report, copy.deepcopy(self.baseline))
        self.assertTrue(any("present_substantive -> missing" in failure for failure in failures))

    def test_missing_to_substantive_is_improvement_note(self):
        report = copy.deepcopy(self.report)
        report["records"][0]["coverage"] = "aphorism:present_substantive,haiku:present_substantive"
        failures, notes = check_report(report, copy.deepcopy(self.baseline))
        self.assertEqual(failures, [])
        self.assertTrue(any("improved to substantive" in note for note in notes))

    def test_malformed_verse_growth_fails(self):
        report = copy.deepcopy(self.report)
        report["verse_totals"][1]["malformed_units"] = 3
        failures, _ = check_report(report, copy.deepcopy(self.baseline))
        self.assertTrue(any("malformed haiku verse units increased" in failure for failure in failures))

    def test_new_unbaselined_source_record_is_note_not_failure(self):
        report = copy.deepcopy(self.report)
        report["records"].append(source_record("mascots/M-0003", "aphorism:missing,haiku:missing"))
        failures, notes = check_report(report, copy.deepcopy(self.baseline))
        self.assertEqual(failures, [])
        self.assertTrue(any("new source records" in note for note in notes))



    def test_duplicate_multiplicity_growth_fails_even_with_same_exception_text(self):
        baseline = copy.deepcopy(self.baseline)
        baseline["duplicate_coverage_counts"] = {"mascots/M-0001": {"haiku": 2}}
        report = copy.deepcopy(self.report)
        report["records"].extend([
            {
                "id": "haikus/HAI-0001",
                "kind": "poetry",
                "collection": "haikus",
                "source_path": "haikus/HAI-0001.md",
                "status": "published",
                "poetry_type": "haiku",
                "alignment": "mapped",
                "owner": "mascots/M-0001",
                "evidence": ["policy"],
                "verse_units": 3,
                "placeholder_units": 0,
                "substantive_units": 3,
                "malformed_units": 0,
                "density_in_band": False,
                "coverage": None,
            },
            {
                "id": "haikus/HAI-0002",
                "kind": "poetry",
                "collection": "haikus",
                "source_path": "haikus/HAI-0002.md",
                "status": "published",
                "poetry_type": "haiku",
                "alignment": "mapped",
                "owner": "mascots/M-0001",
                "evidence": ["policy"],
                "verse_units": 3,
                "placeholder_units": 0,
                "substantive_units": 3,
                "malformed_units": 0,
                "density_in_band": False,
                "coverage": None,
            },
            {
                "id": "haikus/HAI-0003",
                "kind": "poetry",
                "collection": "haikus",
                "source_path": "haikus/HAI-0003.md",
                "status": "published",
                "poetry_type": "haiku",
                "alignment": "mapped",
                "owner": "mascots/M-0001",
                "evidence": ["policy"],
                "verse_units": 3,
                "placeholder_units": 0,
                "substantive_units": 3,
                "malformed_units": 0,
                "density_in_band": False,
                "coverage": None,
            },
        ])
        failures, _ = check_report(report, baseline)
        self.assertTrue(any("duplicate coverage multiplicity increased" in failure for failure in failures))

    def test_full_tree_verse_report_growth_fails(self):
        verse_report = copy.deepcopy(self.report)
        verse_report["scope"] = {"type": "all"}
        verse_report["verse_totals"] = [
            {"type": "aphorism", "malformed_units": 0},
            {"type": "haiku", "malformed_units": 23},
        ]
        baseline = extract_baseline(copy.deepcopy(self.report), verse_report)
        current_verse_report = copy.deepcopy(verse_report)
        current_verse_report["verse_totals"][1]["malformed_units"] = 24
        failures, _ = check_report(
            copy.deepcopy(self.report), baseline, current_verse_report
        )
        self.assertTrue(any("malformed haiku verse units increased" in failure for failure in failures))

    def test_missing_full_tree_verse_report_scope_fails_when_baseline_scoped(self):
        verse_report = copy.deepcopy(self.report)
        verse_report["scope"] = {"type": "all"}
        baseline = extract_baseline(copy.deepcopy(self.report), verse_report)
        failures, _ = check_report(copy.deepcopy(self.report), baseline)
        self.assertTrue(any("verse-totals report scope changed" in failure for failure in failures))

    def test_policy_digest_change_fails(self):
        report = copy.deepcopy(self.report)
        report["policy_digest"] = "other-digest"
        failures, _ = check_report(report, copy.deepcopy(self.baseline))
        self.assertTrue(any("policy digest changed" in failure for failure in failures))

    def test_cli_write_then_check_passes(self):
        with tempfile.TemporaryDirectory(prefix="filed-audit-baseline-") as tmp:
            root = Path(tmp)
            report_path = root / "report.json"
            baseline_path = root / "baseline.json"
            report_path.write_text(json.dumps(self.report), encoding="utf-8")
            write = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    "--report",
                    str(report_path),
                    "--baseline",
                    str(baseline_path),
                    "--write-baseline",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(write.returncode, 0, write.stderr)
            check = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    "--report",
                    str(report_path),
                    "--baseline",
                    str(baseline_path),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(check.returncode, 0, check.stderr)
            self.assertIn("PASS", check.stdout)


if __name__ == "__main__":
    unittest.main()
