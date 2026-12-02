#!/usr/bin/env python3
"""Export deterministic triage worklists from boris-content-audit reports."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 1

POEM_FIELDS = [
    "id",
    "source_path",
    "status",
    "poetry_type",
    "alignment",
    "owner",
    "evidence",
    "verse_units",
    "substantive_units",
    "malformed_units",
]
SOURCE_FIELDS = ["id", "source_path", "collection", "status", "coverage"]
FIELD_REPORTING = {
    "convention": (
        "null means the input report did not provide a field; "
        "an empty evidence list means the report explicitly provided no evidence entries."
    ),
    "surface": (
        "Each record carries unreported_fields listing expected fields "
        "absent from the input report."
    ),
}

ORPHAN_CATEGORIES = {
    "llg_bound_id_shape": {
        "label": "LLG-bound ID shape",
        "description": "Poetry IDs containing the LLG marker. The marker is a naming pattern, not ownership evidence.",
    },
    "fref_bound_id_shape": {
        "label": "FREF-bound ID shape",
        "description": "Poetry IDs containing the FREF marker. The marker is a naming pattern, not ownership evidence.",
    },
    "numbered_mascot_looking_id_shape": {
        "label": "numbered mascot-looking ID shape",
        "description": "Numbered poetry IDs that resemble mascot poem numbering. The number is not ownership evidence.",
    },
    "seam_id_shape": {
        "label": "seam ID shape",
        "description": "Poetry IDs in the SEAM family. These may be deliberate boundary artifacts.",
    },
    "map_or_ma_miscellany": {
        "label": "MAP/MA miscellany",
        "description": "Poetry IDs beginning with MAP or MA after the poetry-type prefix.",
    },
    "other_miscellany": {
        "label": "other miscellany",
        "description": "Orphan poetry IDs outside the recognized heuristic families.",
    },
}


def load_report(path: Path) -> dict[str, Any]:
    try:
        report = json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise ValueError(f"cannot read {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"cannot parse {path}: {exc}") from exc
    if not isinstance(report, dict):
        raise ValueError(f"{path} does not contain a JSON object")
    if report.get("format_id") != "boris-content-audit":
        raise ValueError(f"{path} is not a boris-content-audit report")
    if not isinstance(report.get("records"), list):
        raise ValueError(f"{path} does not contain a records list")
    if not isinstance(report.get("exceptions"), list):
        raise ValueError(f"{path} does not contain an exceptions list")
    return report


def stable_write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(text, encoding="utf-8", newline="\n")
    temporary.replace(path)


def write_json(path: Path, value: Any) -> None:
    stable_write(path, json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n")


def md_cell(value: Any) -> str:
    text = "" if value is None else str(value)
    return text.replace("|", "\\|").replace("\n", " ")


def markdown_table(headers: list[str], rows: list[list[Any]]) -> str:
    lines = [
        "| " + " | ".join(md_cell(header) for header in headers) + " |",
        "|" + "|".join("---" for _ in headers) + "|",
    ]
    for row in rows:
        lines.append("| " + " | ".join(md_cell(value) for value in row) + " |")
    return "\n".join(lines) + "\n"


def report_metadata(report: dict[str, Any]) -> dict[str, Any]:
    return {
        "format_id": report.get("format_id"),
        "schema_version": report.get("schema_version"),
        "tool_version": report.get("tool_version"),
        "mode": report.get("mode"),
        "source_revision": report.get("source_revision"),
        "policy_digest": report.get("policy_digest"),
        "scope": report.get("scope"),
    }


def unreported_fields(record: dict[str, Any], expected: list[str]) -> list[str]:
    return [field for field in expected if field not in record]


def evidence_summary(record: dict[str, Any]) -> list[str] | None:
    evidence = record.get("evidence")
    if not isinstance(evidence, list):
        return None
    return sorted(str(item) for item in evidence)


def poem_summary(record: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": record.get("id"),
        "source_path": record.get("source_path"),
        "status": record.get("status"),
        "poetry_type": record.get("poetry_type"),
        "alignment": record.get("alignment"),
        "owner": record.get("owner"),
        "evidence": evidence_summary(record),
        "verse_units": record.get("verse_units"),
        "substantive_units": record.get("substantive_units"),
        "malformed_units": record.get("malformed_units"),
        "unreported_fields": unreported_fields(record, POEM_FIELDS),
    }


def source_summary(record: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": record.get("id"),
        "source_path": record.get("source_path"),
        "collection": record.get("collection"),
        "status": record.get("status"),
        "coverage": parse_coverage(record.get("coverage")),
        "unreported_fields": unreported_fields(record, SOURCE_FIELDS),
    }


def duplicate_coverage_worklist(report: dict[str, Any]) -> dict[str, Any]:
    grouped: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for record in report["records"]:
        if record.get("kind") == "poetry" and record.get("alignment") == "mapped" and record.get("owner"):
            grouped[(record["owner"], record.get("poetry_type") or "unknown")].append(record)

    exceptions: dict[tuple[str, str], list[str]] = defaultdict(list)
    for exception in report["exceptions"]:
        if exception.get("kind") != "duplicate_coverage":
            continue
        detail = exception.get("detail") or ""
        match = re.search(r"multiple ([a-z]+) poetry records", detail)
        poetry_type = match.group(1) if match else "unknown"
        exceptions[(exception.get("record_id"), poetry_type)].append(detail)

    cases = []
    for key in sorted(set(grouped) | set(exceptions)):
        owner, poetry_type = key
        poems = sorted(grouped.get(key, []), key=lambda record: record.get("id") or "")
        if len(poems) <= 1 and key not in exceptions:
            continue
        cases.append(
            {
                "owner": owner,
                "poetry_type": poetry_type,
                "mapped_poetry_count": len(poems),
                "exception_details": sorted(exceptions.get(key, [])),
                "poems": [poem_summary(record) for record in poems],
            }
        )

    return {
        "artifact": "boris-content-audit-duplicate-coverage-worklist",
        "field_reporting": FIELD_REPORTING,
        "schema_version": SCHEMA_VERSION,
        "report": report_metadata(report),
        "case_count": len(cases),
        "cases": cases,
    }


def malformed_verse_worklist(scoped_report: dict[str, Any], full_report: dict[str, Any]) -> dict[str, Any]:
    def malformed_records(report: dict[str, Any]) -> list[dict[str, Any]]:
        records = [
            poem_summary(record)
            for record in report["records"]
            if record.get("kind") == "poetry" and (record.get("malformed_units") or 0) > 0
        ]
        return sorted(records, key=lambda record: (record.get("poetry_type") or "", record.get("id") or ""))

    scoped = malformed_records(scoped_report)
    full = malformed_records(full_report)
    return {
        "artifact": "boris-content-audit-malformed-verse-worklist",
        "field_reporting": FIELD_REPORTING,
        "schema_version": SCHEMA_VERSION,
        "caveat": "Malformed-unit counts are shape findings. They are prompts for classification, not literal counts of broken poems.",
        "scoped_report": report_metadata(scoped_report),
        "full_report": report_metadata(full_report),
        "scoped_record_count": len(scoped),
        "full_record_count": len(full),
        "scoped_records": scoped,
        "full_records": full,
    }


def orphan_category(record_id: str) -> str:
    local_id = record_id.split("/", 1)[1] if "/" in record_id else record_id
    if re.match(r"^(APH|HAI|LIM)-SEAM-", local_id, re.IGNORECASE):
        return "seam_id_shape"
    if re.match(r"^(APH|HAI|LIM)-LLG-", local_id, re.IGNORECASE):
        return "llg_bound_id_shape"
    if re.match(r"^(APH|HAI|LIM)-FREF-", local_id, re.IGNORECASE):
        return "fref_bound_id_shape"
    if re.match(r"^(APH|HAI|LIM)-[0-9]{4}(?:-|$)", local_id, re.IGNORECASE):
        return "numbered_mascot_looking_id_shape"
    if re.match(r"^(APH|HAI|LIM)-(?:MAP|MA)-", local_id, re.IGNORECASE):
        return "map_or_ma_miscellany"
    return "other_miscellany"


def orphan_population_worklist(report: dict[str, Any]) -> dict[str, Any]:
    categories: dict[str, list[dict[str, Any]]] = {key: [] for key in ORPHAN_CATEGORIES}
    type_counts: dict[str, Counter[str]] = {key: Counter() for key in ORPHAN_CATEGORIES}
    for record in report["records"]:
        if record.get("kind") != "poetry" or record.get("alignment") != "orphan":
            continue
        record_id = record.get("id") or ""
        category = orphan_category(record_id)
        categories[category].append(poem_summary(record) | {"id": record_id})
        type_counts[category][record.get("poetry_type") or "unknown"] += 1

    rendered_categories = []
    for key in sorted(ORPHAN_CATEGORIES):
        records = sorted(categories[key], key=lambda record: record.get("id") or "")
        rendered_categories.append(
            {
                "key": key,
                "label": ORPHAN_CATEGORIES[key]["label"],
                "description": ORPHAN_CATEGORIES[key]["description"],
                "count": len(records),
                "count_by_type": dict(sorted(type_counts[key].items())),
                "records": records,
            }
        )

    return {
        "artifact": "boris-content-audit-orphan-population-worklist",
        "field_reporting": FIELD_REPORTING,
        "schema_version": SCHEMA_VERSION,
        "caveat": "Categories are investigative aids derived from ID shapes. They are not ownership evidence.",
        "report": report_metadata(report),
        "orphan_count": sum(len(category["records"]) for category in rendered_categories),
        "categories": rendered_categories,
    }


def parse_coverage(value: Any) -> dict[str, str]:
    if not value:
        return {}
    states = {}
    for part in str(value).split(","):
        if ":" not in part:
            continue
        poetry_type, state = part.split(":", 1)
        states[poetry_type] = state
    return dict(sorted(states.items()))


def missing_coverage_worklist(report: dict[str, Any]) -> dict[str, Any]:
    rows = []
    counts = Counter()
    for record in report["records"]:
        if record.get("kind") != "source":
            continue
        coverage = parse_coverage(record.get("coverage"))
        missing_types = sorted(poetry_type for poetry_type, state in coverage.items() if state == "missing")
        for poetry_type, state in coverage.items():
            counts[f"{record.get('collection')}:{poetry_type}:{state}"] += 1
        if not missing_types:
            continue
        rows.append(source_summary(record) | {"missing_types": missing_types})

    rows.sort(key=lambda record: record.get("id") or "")
    return {
        "artifact": "boris-content-audit-missing-coverage-worklist",
        "field_reporting": FIELD_REPORTING,
        "schema_version": SCHEMA_VERSION,
        "caveat": "Missing poetry is a valid archival state. This worklist is editorial visibility, not a completion quota.",
        "report": report_metadata(report),
        "source_count_with_missing_coverage": len(rows),
        "coverage_state_counts": dict(sorted(counts.items())),
        "records": rows,
    }


def exception_key(exception: dict[str, Any]) -> str:
    return "\x1f".join(
        str(exception.get(part) or "") for part in ("severity", "kind", "record_id", "detail")
    )


def delta_worklist(report: dict[str, Any], previous_report: dict[str, Any]) -> dict[str, Any]:
    current_exceptions = Counter(exception_key(exception) for exception in report["exceptions"])
    previous_exceptions = Counter(exception_key(exception) for exception in previous_report["exceptions"])
    added = sorted((current_exceptions - previous_exceptions).elements())
    resolved = sorted((previous_exceptions - current_exceptions).elements())

    current_records = {record.get("id") or record.get("source_path"): record for record in report["records"]}
    previous_records = {record.get("id") or record.get("source_path"): record for record in previous_report["records"]}
    changed_records = []
    for record_id in sorted(set(current_records) & set(previous_records), key=str):
        current = current_records[record_id]
        previous = previous_records[record_id]
        changes = {}
        for field in ("coverage", "alignment", "owner", "verse_units", "substantive_units", "malformed_units"):
            if current.get(field) != previous.get(field):
                changes[field] = {"before": previous.get(field), "after": current.get(field)}
        if changes:
            changed_records.append(
                {
                    "id": record_id,
                    "source_path": current.get("source_path"),
                    "changes": changes,
                }
            )

    totals = {}
    for key in sorted(set(report.get("totals", {})) | set(previous_report.get("totals", {}))):
        before = previous_report.get("totals", {}).get(key)
        after = report.get("totals", {}).get(key)
        if before != after:
            totals[key] = {"before": before, "after": after}

    return {
        "artifact": "boris-content-audit-delta-summary",
        "schema_version": SCHEMA_VERSION,
        "report": report_metadata(report),
        "previous_report": report_metadata(previous_report),
        "total_changes": totals,
        "added_exception_count": len(added),
        "resolved_exception_count": len(resolved),
        "added_exceptions": added,
        "resolved_exceptions": resolved,
        "added_record_ids": sorted((set(current_records) - set(previous_records)), key=str),
        "removed_record_ids": sorted((set(previous_records) - set(current_records)), key=str),
        "changed_records": changed_records,
    }


def evidence_text(evidence: list[str] | None) -> str:
    if evidence is None:
        return "evidence not reported"
    if not evidence:
        return "no evidence entries"
    return "evidence: " + ",".join(evidence)


def poem_reference(poem: dict[str, Any]) -> str:
    source_path = poem.get("source_path") or "source path not reported"
    return f"{poem.get('id')} ({source_path}; {evidence_text(poem.get('evidence'))})"


def render_duplicate_markdown(worklist: dict[str, Any]) -> str:
    lines = [
        "# Duplicate poetry coverage worklist",
        "",
        "Each row groups poetry records that the report maps to the same owner and poetry type.",
        "The grouping is audit telemetry. It is not proof that a mapping is wrong.",
        "Field reporting: " + FIELD_REPORTING["convention"],
        "",
        markdown_table(
            ["owner", "type", "mapped poems", "poetry IDs, source paths, and evidence"],
            [
                [
                    case["owner"],
                    case["poetry_type"],
                    case["mapped_poetry_count"],
                    "; ".join(poem_reference(poem) for poem in case["poems"]),
                ]
                for case in worklist["cases"]
            ],
        ).rstrip(),
        "",
    ]
    return "\n".join(lines)


def render_malformed_markdown(worklist: dict[str, Any]) -> str:
    lines = [
        "# Malformed verse-unit worklist",
        "",
        worklist["caveat"],
        "Field reporting: " + FIELD_REPORTING["convention"],
        "",
        "## Scoped mapped poetry",
        "",
        markdown_table(
            ["record", "type", "alignment", "owner", "verse units", "malformed units", "source path"],
            [
                [
                    record["id"],
                    record["poetry_type"],
                    record["alignment"],
                    record["owner"],
                    record["verse_units"],
                    record["malformed_units"],
                    record["source_path"],
                ]
                for record in worklist["scoped_records"]
            ],
        ).rstrip(),
        "",
        "## Full-tree poetry",
        "",
        markdown_table(
            ["record", "type", "alignment", "owner", "verse units", "malformed units", "source path"],
            [
                [
                    record["id"],
                    record["poetry_type"],
                    record["alignment"],
                    record["owner"],
                    record["verse_units"],
                    record["malformed_units"],
                    record["source_path"],
                ]
                for record in worklist["full_records"]
            ],
        ).rstrip(),
        "",
    ]
    return "\n".join(lines)


def render_orphan_markdown(worklist: dict[str, Any]) -> str:
    lines = [
        "# Orphan poetry population worklist",
        "",
        worklist["caveat"],
        "Field reporting: " + FIELD_REPORTING["convention"],
        "",
    ]
    for category in worklist["categories"]:
        counts = ", ".join(f"{key}: {value}" for key, value in category["count_by_type"].items()) or "none"
        lines.extend(
            [
                f"## {category['label']}",
                "",
                f"{category['description']} Count: {category['count']} ({counts}).",
                "",
                markdown_table(
                    ["record", "type", "verse units", "malformed units", "source path"],
                    [
                        [record["id"], record["poetry_type"], record["verse_units"], record["malformed_units"], record["source_path"]]
                        for record in category["records"]
                    ],
                ).rstrip(),
                "",
            ]
        )
    return "\n".join(lines)


def render_missing_markdown(worklist: dict[str, Any]) -> str:
    lines = [
        "# Missing poetry coverage worklist",
        "",
        worklist["caveat"],
        "Field reporting: " + FIELD_REPORTING["convention"],
        "",
        markdown_table(
            ["source record", "collection", "missing types", "coverage states", "source path"],
            [
                [
                    record["id"],
                    record["collection"],
                    ", ".join(record["missing_types"]),
                    ", ".join(f"{key}: {value}" for key, value in record["coverage"].items()),
                    record["source_path"],
                ]
                for record in worklist["records"]
            ],
        ).rstrip(),
        "",
    ]
    return "\n".join(lines)


def render_delta_markdown(worklist: dict[str, Any]) -> str:
    rows = []
    for record in worklist["changed_records"]:
        rows.append(
            [
                record["id"],
                ", ".join(sorted(record["changes"])),
                record["source_path"],
            ]
        )
    lines = [
        "# Content-audit delta summary",
        "",
        f"Added exceptions: {worklist['added_exception_count']}",
        f"Resolved exceptions: {worklist['resolved_exception_count']}",
        f"Changed records: {len(worklist['changed_records'])}",
        "",
        markdown_table(["record", "changed fields", "source path"], rows).rstrip(),
        "",
    ]
    return "\n".join(lines)


def export_worklists(
    report: dict[str, Any],
    full_report: dict[str, Any],
    out_dir: Path,
    previous_report: dict[str, Any] | None = None,
) -> dict[str, Path]:
    duplicate = duplicate_coverage_worklist(report)
    malformed = malformed_verse_worklist(report, full_report)
    orphan = orphan_population_worklist(full_report)
    missing = missing_coverage_worklist(report)

    outputs = {
        "duplicate_json": out_dir / "duplicate-coverage.json",
        "duplicate_markdown": out_dir / "duplicate-coverage.md",
        "malformed_json": out_dir / "malformed-verse.json",
        "malformed_markdown": out_dir / "malformed-verse.md",
        "orphan_json": out_dir / "orphan-populations.json",
        "orphan_markdown": out_dir / "orphan-populations.md",
        "missing_json": out_dir / "missing-coverage.json",
        "missing_markdown": out_dir / "missing-coverage.md",
    }
    write_json(outputs["duplicate_json"], duplicate)
    stable_write(outputs["duplicate_markdown"], render_duplicate_markdown(duplicate))
    write_json(outputs["malformed_json"], malformed)
    stable_write(outputs["malformed_markdown"], render_malformed_markdown(malformed))
    write_json(outputs["orphan_json"], orphan)
    stable_write(outputs["orphan_markdown"], render_orphan_markdown(orphan))
    write_json(outputs["missing_json"], missing)
    stable_write(outputs["missing_markdown"], render_missing_markdown(missing))

    if previous_report is not None:
        delta = delta_worklist(report, previous_report)
        outputs["delta_json"] = out_dir / "delta-summary.json"
        outputs["delta_markdown"] = out_dir / "delta-summary.md"
        write_json(outputs["delta_json"], delta)
        stable_write(outputs["delta_markdown"], render_delta_markdown(delta))

    return outputs


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", required=True, type=Path, help="scoped report.json")
    parser.add_argument("--full-report", required=True, type=Path, help="full-tree report.json")
    parser.add_argument("--previous-report", type=Path, help="optional earlier scoped report.json for delta output")
    parser.add_argument("--out", required=True, type=Path, help="output directory")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    try:
        report = load_report(args.report)
        full_report = load_report(args.full_report)
        previous_report = load_report(args.previous_report) if args.previous_report else None
        outputs = export_worklists(report, full_report, args.out, previous_report)
    except ValueError as exc:
        print(f"export_content_audit_worklists: {exc}", file=sys.stderr)
        return 2
    for key in sorted(outputs):
        print(f"{key}: {outputs[key]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
