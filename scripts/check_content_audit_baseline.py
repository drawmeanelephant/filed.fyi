#!/usr/bin/env python3
"""Regression ratchet for boris-content-audit poetry reports.

The committed baseline is a contract against inherited archive conditions, not
a claim that those conditions are ideal. The check fails new structural
exceptions, duplicate-coverage multiplicity growth, loss of previously present
coverage, malformed-coverage appearance, and growth in malformed verse units
across the full poetry tree. It does not fail
merely because a newly added source record begins life unmapped or missing poetry; Filed treats that
as a valid archival state while still surfacing it in audit telemetry.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REPORT = ROOT / ".tools" / "content-audit" / "scoped" / "report.json"
DEFAULT_BASELINE = ROOT / "metadata" / "content-audit-baseline.json"

PRESENT_STATES = {"present_empty", "present_placeholder", "present_substantive"}


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def deterministic_json(obj: dict) -> bytes:
    return (json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


def parse_coverage(value: str | None) -> dict[str, str]:
    if not value:
        return {}
    coverage: dict[str, str] = {}
    for item in value.split(","):
        poetry_type, state = item.split(":", 1)
        coverage[poetry_type] = state
    return dict(sorted(coverage.items()))


def exception_fingerprint(exception: dict) -> tuple[str, str, str, str]:
    return (
        str(exception.get("severity") or ""),
        str(exception.get("kind") or ""),
        str(exception.get("record_id") or ""),
        str(exception.get("detail") or ""),
    )


def exception_object(fingerprint: tuple[str, str, str, str]) -> dict:
    severity, kind, record_id, detail = fingerprint
    return {
        "severity": severity,
        "kind": kind,
        "record_id": record_id,
        "detail": detail,
    }


def duplicate_coverage_counts(records: list[dict]) -> dict[str, dict[str, int]]:
    """Count mapped poetry multiplicity by owner and poetry type.

    The audit emits one duplicate_coverage exception per owner/type pair. Its
    detail text does not change when multiplicity grows from two to three, so
    exception fingerprints alone cannot detect that regression.
    """
    counts: dict[str, dict[str, int]] = {}
    for record in records:
        if record.get("kind") != "poetry":
            continue
        owner = record.get("owner")
        poetry_type = record.get("poetry_type")
        if not owner or not poetry_type:
            continue
        owner_counts = counts.setdefault(owner, {})
        owner_counts[poetry_type] = owner_counts.get(poetry_type, 0) + 1
    return {
        owner: dict(sorted((poetry_type, count) for poetry_type, count in types.items() if count > 1))
        for owner, types in sorted(counts.items())
        if any(count > 1 for count in types.values())
    }


def validate_report_contract(report: dict) -> list[str]:
    failures = []
    if report.get("format_id") != "boris-content-audit":
        failures.append("report format_id is not boris-content-audit")
    if report.get("schema_version") != 1:
        failures.append("report schema_version is not 1")
    if report.get("mode") != "poetry":
        failures.append("report mode is not poetry")
    for key in ("policy_digest", "scope", "records", "exceptions", "verse_totals"):
        if key not in report:
            failures.append(f"report is missing required key {key}")
    return failures


def extract_baseline(report: dict, verse_report: dict | None = None) -> dict:
    failures = validate_report_contract(report)
    if failures:
        raise ValueError("; ".join(failures))
    verse_source = verse_report or report
    if "verse_totals" not in verse_source or "scope" not in verse_source:
        raise ValueError("verse report is missing required verse_totals or scope")

    scope = report.get("scope") or {}
    verse_scope = verse_source.get("scope") or {}
    structural = sorted(
        {
            exception_fingerprint(exception)
            for exception in report.get("exceptions", [])
            if exception.get("severity") == "structural"
        }
    )
    source_coverage = {}
    for record in report.get("records", []):
        if record.get("kind") == "source" and record.get("id"):
            source_coverage[record["id"]] = parse_coverage(record.get("coverage"))

    verse_totals = {}
    for row in verse_source.get("verse_totals", []):
        verse_totals[row["type"]] = {
            "malformed_units": int(row.get("malformed_units", 0)),
        }

    return {
        "schema_version": 1,
        "tool": {
            "format_id": report["format_id"],
            "mode": report["mode"],
            "tool_version": report.get("tool_version"),
        },
        "policy_digest": report["policy_digest"],
        "scope": {
            "type": scope.get("type"),
            "collections": sorted(scope.get("collections") or []),
        },
        "structural_exceptions": [exception_object(item) for item in structural],
        "duplicate_coverage_counts": duplicate_coverage_counts(report.get("records", [])),
        "source_coverage": dict(sorted(source_coverage.items())),
        "verse_totals_scope": {
            "type": verse_scope.get("type"),
            "collections": sorted(verse_scope.get("collections") or []),
        },
        "verse_totals": dict(sorted(verse_totals.items())),
    }


def current_scope(report: dict) -> dict:
    scope = report.get("scope") or {}
    return {
        "type": scope.get("type"),
        "collections": sorted(scope.get("collections") or []),
    }


def current_tool(report: dict) -> dict:
    return {
        "format_id": report.get("format_id"),
        "mode": report.get("mode"),
        "tool_version": report.get("tool_version"),
    }


def source_coverage_map(report: dict) -> dict[str, dict[str, str]]:
    return {
        record["id"]: parse_coverage(record.get("coverage"))
        for record in report.get("records", [])
        if record.get("kind") == "source" and record.get("id")
    }


def verse_malformed_map(report: dict) -> dict[str, int]:
    return {
        row["type"]: int(row.get("malformed_units", 0))
        for row in report.get("verse_totals", [])
        if row.get("type")
    }


def check_report(report: dict, baseline: dict, verse_report: dict | None = None) -> tuple[list[str], list[str]]:
    failures = validate_report_contract(report)
    if failures:
        return failures, []
    if baseline.get("schema_version") != 1:
        return ["baseline schema_version is not 1"], []

    notes: list[str] = []

    if report.get("policy_digest") != baseline.get("policy_digest"):
        failures.append(
            "policy digest changed; regenerate and review the audit baseline "
            "with --write-baseline after the policy change"
        )
    if current_scope(report) != baseline.get("scope"):
        failures.append("audit scope changed; review and refresh the committed baseline")
    if current_tool(report) != baseline.get("tool"):
        failures.append("audit tool identity changed; review and refresh the committed baseline")

    baseline_exceptions = {
        exception_fingerprint(exception)
        for exception in baseline.get("structural_exceptions", [])
    }
    current_exceptions = {
        exception_fingerprint(exception)
        for exception in report.get("exceptions", [])
        if exception.get("severity") == "structural"
    }
    new_exceptions = sorted(current_exceptions - baseline_exceptions)
    resolved_exceptions = sorted(baseline_exceptions - current_exceptions)
    for severity, kind, record_id, detail in new_exceptions:
        failures.append(f"new structural exception: {kind} {record_id}: {detail}")
    if resolved_exceptions:
        notes.append(f"resolved structural exceptions since baseline: {len(resolved_exceptions)}")

    baseline_duplicate_counts = baseline.get("duplicate_coverage_counts", {})
    current_duplicate_counts = duplicate_coverage_counts(report.get("records", []))
    for owner, baseline_types in sorted(baseline_duplicate_counts.items()):
        current_types = current_duplicate_counts.get(owner, {})
        for poetry_type, baseline_count in sorted(baseline_types.items()):
            current_count = current_types.get(poetry_type, 0)
            if current_count > baseline_count:
                failures.append(
                    "duplicate coverage multiplicity increased: "
                    f"{owner} {poetry_type}: {baseline_count} -> {current_count}"
                )
    for owner, current_types in sorted(current_duplicate_counts.items()):
        baseline_types = baseline_duplicate_counts.get(owner, {})
        for poetry_type, current_count in sorted(current_types.items()):
            if poetry_type not in baseline_types:
                failures.append(
                    "duplicate coverage multiplicity appeared: "
                    f"{owner} {poetry_type}: {current_count} mapped poems"
                )

    baseline_coverage = baseline.get("source_coverage", {})
    current_coverage = source_coverage_map(report)
    coverage_regressions = []
    coverage_improvements = 0
    for record_id, baseline_types in sorted(baseline_coverage.items()):
        current_types = current_coverage.get(record_id)
        if current_types is None:
            continue
        for poetry_type, old_state in sorted(baseline_types.items()):
            new_state = current_types.get(poetry_type)
            if new_state is None or new_state == old_state:
                continue
            if old_state == "present_substantive" and new_state != "present_substantive":
                coverage_regressions.append(
                    f"{record_id} {poetry_type}: present_substantive -> {new_state}"
                )
            elif old_state in PRESENT_STATES and new_state not in PRESENT_STATES:
                coverage_regressions.append(
                    f"{record_id} {poetry_type}: {old_state} -> {new_state}"
                )
            elif new_state == "malformed" and old_state != "malformed":
                coverage_regressions.append(
                    f"{record_id} {poetry_type}: {old_state} -> malformed"
                )
            elif old_state != "present_substantive" and new_state == "present_substantive":
                coverage_improvements += 1
    for regression in coverage_regressions:
        failures.append(f"coverage regression: {regression}")
    if coverage_improvements:
        notes.append(f"coverage states improved to substantive since baseline: {coverage_improvements}")

    new_sources = sorted(set(current_coverage) - set(baseline_coverage))
    if new_sources:
        notes.append(f"new source records observed but not baselined: {len(new_sources)}")

    verse_source = verse_report or report
    verse_scope = verse_source.get("scope") or {}
    current_verse_scope = {
        "type": verse_scope.get("type"),
        "collections": sorted(verse_scope.get("collections") or []),
    }
    if current_verse_scope != baseline.get("verse_totals_scope"):
        failures.append("verse-totals report scope changed; review and refresh the committed baseline")

    baseline_verse = baseline.get("verse_totals", {})
    current_verse = verse_malformed_map(verse_source)
    for poetry_type, baseline_row in sorted(baseline_verse.items()):
        if isinstance(baseline_row, dict):
            baseline_malformed = int(baseline_row.get("malformed_units", 0))
        else:
            baseline_malformed = int(baseline_row)
        current_malformed = current_verse.get(poetry_type, 0)
        if current_malformed > baseline_malformed:
            failures.append(
                f"malformed {poetry_type} verse units increased: "
                f"{baseline_malformed} -> {current_malformed}"
            )
    for poetry_type, current_malformed in sorted(current_verse.items()):
        if poetry_type not in baseline_verse and current_malformed > 0:
            failures.append(f"malformed {poetry_type} verse units appeared: {current_malformed}")

    return failures, notes


def write_baseline(path: Path, baseline: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_bytes(deterministic_json(baseline))
    os.replace(temporary, path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--baseline", type=Path, default=DEFAULT_BASELINE)
    parser.add_argument(
        "--verse-report",
        type=Path,
        help="optional full-tree report used only for all-poetry malformed verse totals",
    )
    parser.add_argument(
        "--write-baseline",
        action="store_true",
        help="replace the committed baseline contract from the current report",
    )
    args = parser.parse_args(argv)

    try:
        report = load_json(args.report)
    except Exception as exc:
        print(f"content audit baseline: error: cannot read report: {exc}", file=sys.stderr)
        return 2

    verse_report = None
    if args.verse_report:
        try:
            verse_report = load_json(args.verse_report)
        except Exception as exc:
            print(f"content audit baseline: error: cannot read verse report: {exc}", file=sys.stderr)
            return 2

    if args.write_baseline:
        try:
            baseline = extract_baseline(report, verse_report)
        except ValueError as exc:
            print(f"content audit baseline: error: {exc}", file=sys.stderr)
            return 2
        write_baseline(args.baseline, baseline)
        print(
            "content audit baseline: wrote {} ({} structural exception(s), {} source record(s))".format(
                args.baseline,
                len(baseline["structural_exceptions"]),
                len(baseline["source_coverage"]),
            )
        )
        return 0

    try:
        baseline = load_json(args.baseline)
    except Exception as exc:
        print(f"content audit baseline: error: cannot read baseline: {exc}", file=sys.stderr)
        return 2

    failures, notes = check_report(report, baseline, verse_report)
    for note in notes:
        print(f"content audit baseline: note: {note}")
    if failures:
        for failure in failures:
            print(f"content audit baseline: FAIL: {failure}", file=sys.stderr)
        print(f"content audit baseline: {len(failures)} regression(s)", file=sys.stderr)
        return 1

    print(
        "content audit baseline: PASS ({} baseline structural exception(s), {} source record(s) checked)".format(
            len(baseline.get("structural_exceptions", [])),
            len(baseline.get("source_coverage", {})),
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
