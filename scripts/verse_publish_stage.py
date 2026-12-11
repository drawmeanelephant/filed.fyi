#!/usr/bin/env python3
"""verse_publish_stage.py — retire standalone verse routes before Boris renders.

Filed keeps verse Markdown records in ``content/`` as
canonical graph/source records.  Public HTML is compiled from a staged copy.
This script rewrites that staged copy before Boris runs:

  * finds complete inline verse copies in mascot, lorelog, reference, and post
    records using a typography/markup-insensitive comparison that still
    preserves verse lines, paragraph blocks, and blank-line boundaries;
  * chooses one explicit owner when a verse is copied into more than one host;
  * stages unmatched, ambiguous, partial, or stub-titled verse records onto the
    appropriate collection trunk beneath stable explicit anchors;
  * adds a verse index to each collection trunk whose links use the selected
    public ``path#fragment`` destinations;
  * rewrites wiki links to verse IDs as ordinary root-relative Markdown links;
  * remaps staged relation edges that target omitted verse entities to their
    public owner records, dropping only impossible self-edges or duplicates;
  * removes the standalone verse Markdown files from the staged input only;
  * writes the explicit verse-ID-to-destination map used by the post-render
    gate, plus Cloudflare Pages ``_redirects`` for legacy collections; and
  * optionally removes stale legacy verse HTML directories from a prior output
    tree before Boris rewrites that tree.

The canonical ``content/`` tree is never modified.  Run this only against the
staged copy created by ``scripts/filed-build.sh``.

Usage:
    python3 scripts/verse_publish_stage.py STAGED_CONTENT \
        --map-output dist/.stage-verse-publication/verse-map.json \
        --redirects-output dist/.stage-hosting/_redirects \
        --clean-html-output dist/cantilever
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import sys
import unicodedata
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

HOST_COLLECTIONS = {"mascots", "lorelog", "reference", "posts"}
LEGACY_VERSE_COLLECTIONS = {"aphorisms", "haikus", "limericks"}
NEW_VERSE_COLLECTIONS = {"epitaphs", "virelais"}
VERSE_COLLECTIONS = LEGACY_VERSE_COLLECTIONS | NEW_VERSE_COLLECTIONS
VERSE_COLLECTION_TITLES = {
    "aphorisms": "Aphorism",
    "haikus": "Haiku",
    "limericks": "Limerick",
    "epitaphs": "Epitaph",
    "virelais": "Virelai",
}
VERSE_CONTAINER_LABELS = {
    "Aphorisms",
    "Haiku Log",
    "Haikus",
    "Limerick Log",
    "Limericks",
    "Related Aphorisms",
    "Related Haikus",
    "Related Limericks",
    "Related Epitaphs",
    "Related Virelais",
}
VERSE_INTERNAL_LABELS = {
    "9",
    "Archival Additions",
    "Archival Limericks",
    "Archival Records",
    "Archival Residue",
    "Archival Verses",
    "Continuity Renderings",
    "Haikus",
    "Inherited Assumptions",
    "Limericks",
}

HEADING_RE = re.compile(r"^(#{1,6})[ \t]+(.*?)\s*$", re.M)
EXPLICIT_ID_RE = re.compile(r"\s*\{#([A-Za-z0-9][A-Za-z0-9_-]*)\}\s*$")
WIKI_LINK_RE = re.compile(
    r"\[\[([^\]|#\n]+)(#[^\]|\n]+)?(?:\|([^\]\n]+))?\]\]"
)

# Rendered-text comparison, not source canonicalization: typography and local
# emphasis are presentation residue, while line order and blank-line stanza
# boundaries remain significant.
_TYPOGRAPHY = str.maketrans(
    {
        "’": "'",
        "‘": "'",
        "“": '"',
        "”": '"',
        "—": "-",
        "–": "-",
    }
)


def split_frontmatter(text: str) -> tuple[str, str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end >= 0:
            return text[4:end], text[end + 5 :]
    return "", text


def frontmatter_field(frontmatter: str, name: str) -> str:
    match = re.search(
        rf"^{re.escape(name)}:[ \t]*\"?([^\"\n]+?)\"?[ \t]*$",
        frontmatter,
        re.M,
    )
    return match.group(1).strip() if match else ""


def relation_targets(frontmatter: str) -> set[str]:
    match = re.search(r"^relations:[ \t]*\[(.*?)\][ \t]*$", frontmatter, re.M)
    if not match:
        return set()
    targets = set()
    for item in match.group(1).split(","):
        if "=" in item:
            targets.add(item.split("=", 1)[1].strip())
    return targets


def verse_body(text: str) -> str:
    """Return the Markdown body after the record's first H1."""
    _, body = split_frontmatter(text)
    lines = body.splitlines()
    for index, line in enumerate(lines):
        if line.startswith("# "):
            return "\n".join(lines[index + 1 :]).strip("\n")
    return body.strip("\n")


def normalize_verse_text(text: str) -> str:
    """Normalize rendered verse text for ownership comparison.

    The comparison deliberately ignores curly-versus-straight punctuation,
    trailing hard-break spaces, repeated blank lines, code-span backticks, and
    emphasis delimiters that actually pair within a Markdown block.  Unbalanced
    delimiter characters remain significant because Markdown renders them as
    visible text; dropping them would mistake a partial host copy for a complete
    verse.  The comparison does not collapse nonblank lines or remove blank-line
    stanza boundaries: every retained line and every stanza break must still
    appear in order for a host to count as carrying the full verse.
    """
    text = text.replace("\r\n", "\n").replace("\r", "\n").translate(_TYPOGRAPHY)
    input_lines = []
    for raw in text.split("\n"):
        line = raw.rstrip().replace("`", "")
        heading = HEADING_RE.match(line)
        if heading:
            label, _ = heading_parts(heading.group(2).strip())
            line = heading.group(1) + " " + label
        input_lines.append(line)

    lines: list[str] = []
    block: list[str] = []

    def flush_block() -> None:
        nonlocal block
        if block:
            rendered_block = strip_emphasis_delimiters("\n".join(block))
            lines.extend(rendered_block.split("\n"))
            block = []

    for line in input_lines:
        stripped = line.strip()
        if not stripped or line.lstrip().startswith("#") or _THEMATIC_BREAK_RE.fullmatch(stripped):
            flush_block()
            lines.append(line)
        else:
            block.append(line)
    flush_block()

    collapsed: list[str] = []
    in_blank_run = False
    for line in lines:
        if line.strip():
            collapsed.append(line)
            in_blank_run = False
        elif not in_blank_run:
            collapsed.append("")
            in_blank_run = True
    return "\n".join(collapsed).strip("\n")


_ASCII_PUNCTUATION = set("!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~")
_SAFE_INLINE_HTML_TAGS = {
    "a",
    "abbr",
    "b",
    "bdi",
    "bdo",
    "cite",
    "code",
    "data",
    "del",
    "dfn",
    "em",
    "i",
    "ins",
    "kbd",
    "mark",
    "q",
    "rp",
    "rt",
    "ruby",
    "s",
    "samp",
    "small",
    "span",
    "strong",
    "sub",
    "sup",
    "time",
    "u",
    "var",
}
_RAW_HTML_TAG_RE = re.compile(r"</?([A-Za-z][A-Za-z0-9:-]*)(?:\s[^>]*)?>")
_THEMATIC_BREAK_RE = re.compile(
    r"(?:(?:\*[ \t]*){3,}|(?:-[ \t]*){3,}|(?:_[ \t]*){3,})"
)


def _placeholder(index: int) -> str:
    return f"\ue000{index}\ue001"


def _protect_escapes_and_code_spans(line: str, protected: list[str]) -> str:
    """Protect literal escaped punctuation and code-span text from inline parsing."""

    def protect(text: str) -> str:
        protected.append(text)
        return _placeholder(len(protected) - 1)

    escaped: list[str] = []
    index = 0
    while index < len(line):
        if index + 1 < len(line) and line[index] == "\\" and line[index + 1] in _ASCII_PUNCTUATION:
            escaped.append(protect(line[index + 1]))
            index += 2
        else:
            escaped.append(line[index])
            index += 1
    line = "".join(escaped)

    def code_replacement(match: re.Match[str]) -> str:
        content = match.group(2)
        if len(content) >= 2 and content.startswith(" ") and content.endswith(" ") and content.strip():
            content = content[1:-1]
        return protect(content)

    return re.sub(r"(`+)(.+?)\1", code_replacement, line)


def _is_punctuation(character: str) -> bool:
    return bool(character) and unicodedata.category(character).startswith("P")


def _delimiter_flanking(text: str, start: int, end: int) -> tuple[bool, bool]:
    before = text[start - 1] if start else ""
    after = text[end] if end < len(text) else ""
    before_whitespace = not before or before.isspace()
    after_whitespace = not after or after.isspace()
    before_punctuation = _is_punctuation(before)
    after_punctuation = _is_punctuation(after)
    left_flanking = not after_whitespace and (
        not after_punctuation or before_whitespace or before_punctuation
    )
    right_flanking = not before_whitespace and (
        not before_punctuation or after_whitespace or after_punctuation
    )
    return left_flanking, right_flanking


def strip_emphasis_delimiters(text: str) -> str:
    """Remove emphasis delimiter characters that participate in emphasis.

    This is intentionally limited to delimiter visibility.  The gate does not
    care whether Boris emitted ``em`` or ``strong``; it cares that markup
    delimiters disappear while literal intraword identifiers such as
    ``mod_access`` and punctuation-separated expressions such as ``2 * 3``
    remain visible text.  Delimiters that are valid emphasis candidates but do
    not pair are left in the visible text.
    """
    runs = []
    index = 0
    while index < len(text):
        marker = text[index]
        if marker not in "*_":
            index += 1
            continue
        end = index + 1
        while end < len(text) and text[end] == marker:
            end += 1
        left, right = _delimiter_flanking(text, index, end)
        if marker == "*":
            can_open, can_close = left, right
        else:
            can_open = left and (not right or _is_punctuation(text[index - 1] if index else ""))
            can_close = right and (not left or _is_punctuation(text[end] if end < len(text) else ""))
        if can_open or can_close:
            runs.append(
                {
                    "marker": marker,
                    "start": index,
                    "end": end,
                    "length": end - index,
                    "can_open": can_open,
                    "can_close": can_close,
                }
            )
        index = end

    openers: dict[str, list[dict[str, int]]] = {"*": [], "_": []}
    removed: set[int] = set()
    for run in runs:
        remaining = run["length"]
        close_consumed = 0
        if run["can_close"]:
            while remaining and openers[run["marker"]]:
                opener = openers[run["marker"]][-1]
                use = min(remaining, opener["remaining"])
                opener_end = opener["end"]
                opener_consumed = opener["consumed"]
                removed.update(range(opener_end - opener_consumed - use, opener_end - opener_consumed))
                opener["remaining"] -= use
                opener["consumed"] += use
                close_start = run["start"] + close_consumed
                removed.update(range(close_start, close_start + use))
                close_consumed += use
                remaining -= use
                if opener["remaining"] == 0:
                    openers[run["marker"]].pop()
        if remaining and run["can_open"]:
            openers[run["marker"]].append(
                {
                    "start": run["start"] + close_consumed,
                    "end": run["end"],
                    "remaining": remaining,
                    "consumed": 0,
                }
            )
    return "".join(character for index, character in enumerate(text) if index not in removed)


def rendered_witness_lines(raw_lines: list[str]) -> list[tuple[str, str | None]]:
    """Return rendered-text witnesses for one source stanza, or exceptions.

    Most Markdown inline markup is a reliable witness once links are reduced
    to their labels, code spans and backslash escapes are made literal, safe
    inline HTML tags are removed, emphasis delimiters are dropped, and entities
    are decoded.  Emphasis is parsed across the stanza as Markdown does, so an
    emphasis span may legitimately open on one rendered verse line and close on
    the next without either line being treated as markup-damaged.

    The precise exceptions are bounded.  Raw HTML outside the safe inline
    vocabulary (``br``, ``img``, and similar) can split a line or produce
    resource-dependent fallback text, so the line is not a reliable single
    rendered-text witness.  Thematic breaks are rendered structure rather than
    text.  A line may otherwise have no visible rendered text at all (for
    example an HTML-comment-only line); such lines are explicitly accounted as
    ``no-visible-rendered-text`` instead of being silently dropped.
    """
    protected: list[str] = []
    prepared: list[tuple[str, str | None]] = []
    for raw_line in raw_lines:
        line = raw_line.strip()
        structural_reason = None
        if _THEMATIC_BREAK_RE.fullmatch(line):
            structural_reason = "thematic-break-is-rendered-structure-not-text"
        line = re.sub(r"^\s*(?:[-+*]|\d+[.)])\s+", "", line)
        line = re.sub(r"^\s*>\s?", "", line)
        line = _protect_escapes_and_code_spans(line, protected)

        if structural_reason is None:
            for tag in _RAW_HTML_TAG_RE.finditer(line):
                tag_name = tag.group(1).lower().split(":", 1)[-1]
                if tag_name not in _SAFE_INLINE_HTML_TAGS:
                    structural_reason = f"raw-html-{tag_name}-not-a-single-line-text-witness"
                    break
        prepared.append((line, structural_reason))

    text = "\n".join(line for line, _ in prepared)
    text = re.sub(r"\[\[([^\]|#\n]+)(?:#[^\]|\n]+)?\|([^\]\n]+)\]\]", r"\2", text)
    text = re.sub(r"\[\[([^\]|#\n]+)(?:#[^\]|\n]+)?\]\]", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"<((?:https?|mailto):[^>\s]+)>", r"\1", text)
    text = re.sub(r"<!--.*?-->", "", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = strip_emphasis_delimiters(text)
    text = html.unescape(text)
    for index, protected_text in enumerate(protected):
        text = text.replace(_placeholder(index), protected_text)
    text = text.translate(_TYPOGRAPHY)
    rendered_lines = text.split("\n")

    witnesses: list[tuple[str, str | None]] = []
    for index, (_, structural_reason) in enumerate(prepared):
        line = re.sub(r"\s+", " ", rendered_lines[index]).strip()
        if structural_reason is not None:
            witnesses.append(("", structural_reason))
        elif not line:
            witnesses.append(("", "no-visible-rendered-text"))
        else:
            witnesses.append((line, None))
    return witnesses


def verse_witnesses(raw_body: str) -> tuple[list[list[str]], list[dict[str, object]], int]:
    """Witness lines, explicit exceptions, and source-line accounting.

    The returned stanza groups are blank-line-separated source blocks.  Every
    nonblank, non-heading source line is accounted exactly once: either its
    normalized rendered text appears in the corresponding witness group, or it
    appears in the exception list with the precise reason it cannot certify a
    single rendered text line.
    """
    groups: list[list[str]] = []
    exceptions: list[dict[str, object]] = []
    source_line_count = 0
    source_blocks: list[list[tuple[int, str]]] = []
    current_block: list[tuple[int, str]] = []

    def close_block() -> None:
        nonlocal current_block
        if current_block:
            source_blocks.append(current_block)
            current_block = []

    for line_number, raw_line in enumerate(raw_body.splitlines(), start=1):
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            close_block()
            continue
        source_line_count += 1
        if _THEMATIC_BREAK_RE.fullmatch(raw_line.strip()):
            close_block()
            source_blocks.append([(line_number, raw_line)])
            continue
        current_block.append((line_number, raw_line))
    close_block()

    for block in source_blocks:
        witnesses = rendered_witness_lines([raw_line for _, raw_line in block])
        group: list[str] = []
        for (line_number, raw_line), (rendered, exception) in zip(block, witnesses):
            if rendered:
                group.append(rendered)
            else:
                exceptions.append(
                    {
                        "line": line_number,
                        "source": raw_line.strip(),
                        "reason": exception or "no-visible-rendered-text",
                    }
                )
        if group:
            groups.append(group)
    return groups, exceptions, source_line_count


def verse_stanzas(raw_body: str) -> list[list[str]]:
    """Rendered-text witness lines grouped into blank-line-separated stanzas."""
    return verse_witnesses(raw_body)[0]


def verse_text_lines(raw_body: str) -> list[str]:
    """Rendered-text witness lines for post-render destination checks."""
    return [line for stanza in verse_stanzas(raw_body) for line in stanza]


def stanza_count(normalized_body: str) -> int:
    """Count blank-line-separated verse blocks, ignoring headings and thematic breaks."""
    count = 0
    in_text = False
    for line in normalized_body.splitlines():
        stripped = line.strip()
        if not stripped or line.lstrip().startswith("#") or _THEMATIC_BREAK_RE.fullmatch(stripped):
            in_text = False
            continue
        if not in_text:
            count += 1
            in_text = True
    return count


def boris_slug(text: str) -> str:
    """Mirror Boris's rendered heading slug behavior for ASCII-compatible IDs.

    Boris lowercases, turns whitespace into hyphens, keeps ASCII letters,
    digits, underscores, and hyphens, and drops other characters (including
    non-ASCII letters rather than transliterating them).
    """
    text = re.sub(r"\s+", "-", text.strip().lower())
    text = "".join(ch for ch in text if ch in "abcdefghijklmnopqrstuvwxyz0123456789_-")
    text = re.sub(r"-+", "-", text)
    return text.strip("-")


def stable_fallback_anchor(record_id: str) -> str:
    slug = boris_slug(record_id.replace("/", "-"))
    return f"verse-{slug}"


def plain_key(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def heading_parts(raw_heading: str) -> tuple[str, str | None]:
    explicit = EXPLICIT_ID_RE.search(raw_heading)
    anchor = explicit.group(1) if explicit else None
    label = EXPLICIT_ID_RE.sub("", raw_heading).strip()
    return label, anchor


@dataclass(frozen=True)
class VerseRecord:
    collection: str
    source_path: Path
    staged_path: Path
    record_id: str
    title: str
    body: str
    normalized_body: str
    relations: frozenset[str]


@dataclass(frozen=True)
class HostRecord:
    source_path: Path
    staged_path: Path
    collection: str
    record_id: str
    title: str
    status: str
    normalized_text: str
    original_headings: tuple[tuple[str, str | None], ...]


@dataclass(frozen=True)
class Destination:
    public_path: str
    fragment: str
    host_path: str
    host_id: str
    method: str
    anchor_heading: str

    @property
    def public_fragment(self) -> str:
        return f"{self.public_path}#{self.fragment}"

    @property
    def redirect_fragment(self) -> str:
        public_path = self.public_path
        if public_path.endswith(".html"):
            public_path = public_path[:-5]
        return f"{public_path}#{self.fragment}"


def _collection_of(path: Path, root: Path) -> str:
    relative = path.relative_to(root)
    return relative.parts[0] if len(relative.parts) > 1 else ""


def _record_id(frontmatter: str, path: Path, root: Path) -> str:
    explicit = frontmatter_field(frontmatter, "id")
    if explicit:
        return explicit
    return str(path.relative_to(root).with_suffix(""))


def scan_headings(text: str) -> tuple[tuple[str, str | None], ...]:
    return tuple(heading_parts(match.group(2).strip()) for match in HEADING_RE.finditer(text))


def internal_heading_labels(verses: list[VerseRecord]) -> set[str]:
    labels = set(VERSE_INTERNAL_LABELS)
    for verse in verses:
        for match in HEADING_RE.finditer(verse.body):
            label, _ = heading_parts(match.group(2).strip())
            if label:
                labels.add(label)
    return labels


def internal_heading_levels(verses: list[VerseRecord]) -> dict[str, set[int]]:
    levels: dict[str, set[int]] = defaultdict(set)
    for verse in verses:
        for match in HEADING_RE.finditer(verse.body):
            label, _ = heading_parts(match.group(2).strip())
            if label:
                levels[label].add(len(match.group(1)))
    return levels


def load_verse_records(root: Path) -> list[VerseRecord]:
    records: list[VerseRecord] = []
    for collection in sorted(VERSE_COLLECTIONS):
        directory = root / collection
        if not directory.is_dir():
            continue
        for path in sorted(directory.glob("*.md")):
            text = path.read_text(encoding="utf-8")
            frontmatter, _ = split_frontmatter(text)
            body = verse_body(text)
            record_id = _record_id(frontmatter, path, root)
            title = frontmatter_field(frontmatter, "title") or record_id.rsplit("/", 1)[-1]
            records.append(
                VerseRecord(
                    collection=collection,
                    source_path=path,
                    staged_path=path,
                    record_id=record_id,
                    title=title,
                    body=body,
                    normalized_body=normalize_verse_text(body),
                    relations=frozenset(relation_targets(frontmatter)),
                )
            )
    return records


def load_host_records(root: Path) -> list[HostRecord]:
    hosts: list[HostRecord] = []
    for path in sorted(root.rglob("*.md")):
        collection = _collection_of(path, root)
        if collection not in HOST_COLLECTIONS:
            continue
        text = path.read_text(encoding="utf-8")
        frontmatter, _ = split_frontmatter(text)
        status = frontmatter_field(frontmatter, "status") or "published"
        if status == "draft":
            # Boris emits draft HTML but omits drafts from search and sitemap.
            # A draft therefore cannot be the public owner of a verse.
            continue
        hosts.append(
            HostRecord(
                source_path=path,
                staged_path=path,
                collection=collection,
                record_id=_record_id(frontmatter, path, root),
                title=frontmatter_field(frontmatter, "title"),
                status=status,
                normalized_text=normalize_verse_text(text),
                original_headings=scan_headings(text),
            )
        )
    return hosts


def build_line_index(hosts: list[HostRecord]) -> dict[str, set[int]]:
    index: dict[str, set[int]] = defaultdict(set)
    for host_index, host in enumerate(hosts):
        # A per-file set prevents long verse appendices from making one host
        # dominate every probe-line bucket.
        for line in set(host.normalized_text.splitlines()):
            stripped = line.strip()
            if len(stripped) >= 8 and not stripped.startswith("#"):
                index[stripped].add(host_index)
    return index


def candidate_hosts(
    verse: VerseRecord,
    hosts: list[HostRecord],
    line_index: dict[str, set[int]],
) -> set[int]:
    probe_lines = []
    for line in verse.normalized_body.splitlines():
        stripped = line.strip()
        if len(stripped) >= 8 and not stripped.startswith("#"):
            probe_lines.append(stripped)
        if len(probe_lines) >= 8:
            break
    ranked = sorted(
        (line for line in probe_lines if line in line_index),
        key=lambda line: len(line_index[line]),
    )
    candidates: set[int] = set()
    # Union several rare probes. This tolerates one locally edited or
    # markup-damaged line without opening the scan to every host in the archive.
    for line in ranked[:4]:
        candidates.update(line_index[line])
    return candidates


def occurrence_positions(text: str, needle: str) -> list[int]:
    positions: list[int] = []
    start = 0
    while needle:
        position = text.find(needle, start)
        if position < 0:
            break
        before_ok = position == 0 or text[position - 1] == "\n"
        end = position + len(needle)
        after_ok = end == len(text) or text[end] == "\n"
        if before_ok and after_ok:
            positions.append(position)
        start = position + 1
    return positions


def nearest_heading(text: str, position: int) -> tuple[str, str | None] | None:
    nearest: tuple[str, str | None] | None = None
    for match in HEADING_RE.finditer(text[:position]):
        nearest = heading_parts(match.group(2).strip())
    return nearest


def best_heading_for_occurrence(
    host: HostRecord, verse: VerseRecord
) -> tuple[str, str | None, int] | None:
    positions = occurrence_positions(host.normalized_text, verse.normalized_body)
    if not positions:
        return None
    normalized_headings = scan_headings(host.normalized_text)
    wanted = plain_key(verse.title)
    best: tuple[int, int, str, str | None, int] | None = None
    for position in positions:
        heading_index = -1
        for index, match in enumerate(HEADING_RE.finditer(host.normalized_text[:position])):
            heading_index = index
        if heading_index < 0:
            continue

        # Heading order is stable under the line-preserving comparison
        # normalization. Use the original source heading for slug generation:
        # typography normalization intentionally turns en dashes into ASCII
        # hyphens for comparison, while Boris drops en dashes when slugging.
        if heading_index < len(host.original_headings):
            label, explicit = host.original_headings[heading_index]
        elif heading_index < len(normalized_headings):
            label, explicit = normalized_headings[heading_index]
        else:
            continue

        label_key = plain_key(label)
        score = 0
        if wanted and label_key == wanted:
            score = 3
        elif wanted and (wanted in label_key or label_key in wanted):
            score = 2
        elif label_key:
            score = 1
        # Earlier occurrences win ties deterministically.
        candidate = (score, -position, label, explicit, position)
        if best is None or candidate > best:
            best = candidate
    if best is None:
        return None
    _, _, label, explicit, position = best
    return label, explicit, position


def preferred_collection(verse: VerseRecord) -> str | None:
    stem = verse.record_id.split("/", 1)[-1]
    evidence = f"{stem} {verse.source_path.name}".lower()
    if "-llg-" in evidence or "-ds-" in evidence:
        return "lorelog"
    if "-fref-" in evidence:
        return "reference"
    if "-ffp-" in evidence or re.fullmatch(r"(?:APH|HAI|LIM)-FFP-\d+", stem):
        return "posts"
    if re.fullmatch(r"(?:APH|HAI|LIM)-\d+", stem):
        return "mascots"
    return None


def choose_owner(
    verse: VerseRecord, hits: list[tuple[HostRecord, str, str | None, int]]
) -> tuple[HostRecord, str, str | None, int, str] | None:
    """Choose one explicit owner, or return None for trunk fallback."""
    # New forms have no legacy copies: a host must be explicitly identified.
    # This prevents identical placeholders from acquiring another record's host.
    if verse.collection in NEW_VERSE_COLLECTIONS:
        declared = [hit for hit in hits if hit[0].record_id in verse.relations]
        if len(declared) == 1:
            host, label, explicit, position = declared[0]
            return host, label, explicit, position, "declared-relation"
        return None
    if len(hits) == 1:
        host, label, explicit, position = hits[0]
        return host, label, explicit, position, "only-copy"

    relation_matches = [hit for hit in hits if hit[0].record_id in verse.relations]
    if len(relation_matches) == 1:
        host, label, explicit, position = relation_matches[0]
        return host, label, explicit, position, "declared-relation"

    pool = hits
    numeric = re.fullmatch(r"(?:APH|HAI|LIM)-(\d+)", verse.record_id.split("/", 1)[-1])
    if numeric:
        lorelog_id = f"lorelog/LLG-{int(numeric.group(1)):04d}"
        lorelog_number_hits = [hit for hit in hits if hit[0].record_id == lorelog_id]
        if len(lorelog_number_hits) == 1:
            host, label, explicit, position = lorelog_number_hits[0]
            return host, label, explicit, position, "lorelog-number"

    preferred = preferred_collection(verse)
    if preferred:
        preferred_hits = [hit for hit in hits if hit[0].collection == preferred]
        if len(preferred_hits) == 1:
            host, label, explicit, position = preferred_hits[0]
            return host, label, explicit, position, f"preferred-{preferred}"
        if preferred_hits:
            pool = preferred_hits
    else:
        for collection in ("lorelog", "mascots", "reference", "posts"):
            collection_hits = [hit for hit in hits if hit[0].collection == collection]
            if len(collection_hits) == 1:
                host, label, explicit, position = collection_hits[0]
                return host, label, explicit, position, f"preferred-{collection}"
            if collection_hits:
                pool = collection_hits
                break

    title_key = plain_key(verse.title)
    title_hits = [hit for hit in pool if plain_key(hit[0].title) == title_key]
    if len(title_hits) == 1:
        host, label, explicit, position = title_hits[0]
        return host, label, explicit, position, "host-title"

    if numeric:
        number = str(int(numeric.group(1)))
        numeric_hits = [
            hit
            for hit in pool
            if hit[0].collection == "mascots"
            and hit[0].source_path.name.split(".", 1)[0].lstrip("0") == number
        ]
        if len(numeric_hits) == 1:
            host, label, explicit, position = numeric_hits[0]
            return host, label, explicit, position, "mascot-number"

    # Ambiguous duplicate copies are not given an arbitrary public owner.
    return None


def relevel_fallback_body(body: str, internal_labels: set[str]) -> str:
    """Re-level headings inside a fallback verse beneath its h3 title."""
    output: list[str] = []
    for line in body.splitlines():
        match = HEADING_RE.match(line)
        if not match:
            output.append(line)
            continue
        label, explicit = heading_parts(match.group(2))
        # Internal collection/scaffolding labels belong to the copied verse
        # container, not the public heading outline; keep their visible text
        # without letting them split the titled verse search section.
        if label in internal_labels:
            id_attribute = f' id="{html.escape(explicit, quote=True)}"' if explicit else ""
            output.append(f'<p class="verse-copy__label"{id_attribute}>{label}</p>')
            continue
        level = len(match.group(1))
        new_level = 4 if level in (1, 2, 3) else min(6, level + 1)
        output.append("#" * new_level + " " + match.group(2))
    return "\n".join(output).strip("\n")


def verse_navigation_sort_key(item: tuple[VerseRecord, Destination]) -> tuple[str, str, str]:
    """Sort generated verse navigation by reader-visible title, not archive ID.

    Record IDs remain the canonical ordering and tie-breaker; the publication
    index is a finding aid, so its primary key is the title a reader scans.
    """

    verse, _ = item
    return (verse.title.casefold(), verse.title, verse.record_id)


def append_trunk_publication(
    root: Path,
    collection: str,
    entries: list[tuple[VerseRecord, Destination]],
    fallbacks: list[tuple[VerseRecord, Destination]],
    internal_labels: set[str],
) -> None:
    trunk = root / f"{collection}.md"
    text = trunk.read_text(encoding="utf-8")
    title = VERSE_COLLECTION_TITLES[collection]

    lines = ["", f"## {title} index", ""]
    lines.append(
        f'<nav class="verse-index" data-boris-search-exclude aria-label="{title} index">'
    )
    lines.append("<ul>")
    for verse, destination in sorted(entries, key=verse_navigation_sort_key):
        label = html.escape(verse.title, quote=True)
        href = html.escape(f"/{destination.public_fragment}", quote=True)
        lines.append(f'<li><a href="{href}">{label}</a></li>')
    lines.extend(["</ul>", "</nav>"])

    if fallbacks:
        lines.extend(
            [
                "",
                '<section class="verse-fallback" aria-labelledby="unhosted-verse">',
                "",
                f'<h2 id="unhosted-verse">Recovered standalone verse</h2>',
                "",
                '<details class="verse-fallback__body">',
                f"<summary>Show {len(fallbacks)} recovered verse records</summary>",
                "",
            ]
        )
        for verse, destination in sorted(fallbacks, key=verse_navigation_sort_key):
            lines.append(f"### {verse.title} {{#{destination.fragment}}}")
            lines.append("")
            lines.append(f"**Canonical record:** `{verse.record_id}`")
            lines.append("")
            body = relevel_fallback_body(verse.body, internal_labels)
            if body:
                lines.append(body)
                lines.append("")
        lines.extend(["</details>", "", "</section>"])

    trunk.write_text(text.rstrip("\n") + "\n" + "\n".join(lines).rstrip("\n") + "\n", encoding="utf-8")


def soften_nested_generic_verse_headings(
    root: Path,
    internal_labels: set[str],
    internal_levels: dict[str, set[int]],
) -> int:
    """Keep copied verse labels from splitting their titled search section."""
    softened = 0
    for path in sorted(root.rglob("*.md")):
        if _collection_of(path, root) not in HOST_COLLECTIONS:
            continue
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        changed = False
        for index, line in enumerate(lines):
            match = HEADING_RE.match(line.rstrip("\n"))
            if not match:
                continue
            label, explicit = heading_parts(match.group(2).strip())
            if label in VERSE_INTERNAL_LABELS:
                internal = True
            elif label in internal_labels and len(match.group(1)) in internal_levels.get(label, set()):
                internal = True
            else:
                internal = False
            if not internal:
                continue
            id_attribute = f' id="{html.escape(explicit, quote=True)}"' if explicit else ""
            newline = "\n" if line.endswith("\n") else ""
            lines[index] = f'<p class="verse-copy__label"{id_attribute}>{label}</p>{newline}'
            softened += 1
            changed = True
        if changed:
            path.write_text("".join(lines), encoding="utf-8")
    return softened


def rewrite_wiki_links(root: Path, destinations: dict[str, Destination], titles: dict[str, str]) -> int:
    rewritten = 0

    def replacement(match: re.Match[str]) -> str:
        nonlocal rewritten
        target = match.group(1).strip()
        destination = destinations.get(target)
        if destination is None:
            return match.group(0)
        label = match.group(3) or titles.get(target, target)
        rewritten += 1
        return f"[{label}](/{destination.public_fragment})"

    for path in sorted(root.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        updated = WIKI_LINK_RE.sub(replacement, text)
        if updated != text:
            path.write_text(updated, encoding="utf-8")
    return rewritten


def rewrite_verse_relations(
    root: Path, destinations: dict[str, Destination]
) -> tuple[int, int, list[dict[str, str]]]:
    remapped = 0
    dropped = 0
    rewrites: list[dict[str, str]] = []
    relation_line = re.compile(r"^relations:[ \t]*\[(.*?)\][ \t]*(?:\n|$)", re.M)
    for path in sorted(root.rglob("*.md")):
        if _collection_of(path, root) in VERSE_COLLECTIONS and path.parent != root:
            continue
        text = path.read_text(encoding="utf-8")
        frontmatter, _ = split_frontmatter(text)
        source_id = _record_id(frontmatter, path, root)

        def rewrite(match: re.Match[str]) -> str:
            nonlocal remapped, dropped
            kept = []
            seen: set[tuple[str, str]] = set()
            changed = False
            for raw_item in match.group(1).split(","):
                item = raw_item.strip()
                if not item:
                    continue
                if "=" not in item:
                    kept.append(item)
                    continue
                kind, target = (part.strip() for part in item.split("=", 1))
                mapped_target = target
                destination = destinations.get(target)
                if destination is not None:
                    mapped_target = destination.host_id
                    changed = True
                    if mapped_target == source_id:
                        dropped += 1
                        continue
                    remapped += 1
                    rewrites.append(
                        {
                            "source": source_id,
                            "kind": kind,
                            "verse": target,
                            "target": mapped_target,
                            "target_path": f"{mapped_target}.html",
                            "verse_destination": destination.public_fragment,
                        }
                    )
                key = (kind, mapped_target)
                if key in seen:
                    dropped += 1
                    changed = True
                    continue
                seen.add(key)
                kept.append(f"{kind}={mapped_target}")
            if not kept:
                return ""
            if not changed:
                return match.group(0)
            newline = "\n" if match.group(0).endswith("\n") else ""
            return "relations: [" + ", ".join(kept) + "]" + newline

        updated = relation_line.sub(rewrite, text)
        if updated != text:
            path.write_text(updated, encoding="utf-8")
    return remapped, dropped, rewrites


def remove_staged_verse_files(records: list[VerseRecord]) -> None:
    for record in records:
        record.staged_path.unlink(missing_ok=True)


def build_redirects(records: list[VerseRecord], destinations: dict[str, Destination]) -> str:
    lines = [
        "# Legacy standalone verse article routes retired by inline publication.",
        "# Dynamic rules normalize legacy .html and trailing-slash spellings to",
        "# the extensionless paths below. Source fragments are client-side and",
        "# cannot be evaluated by Pages; each canonical legacy path redirects",
        "# directly to the extensionless inline verse destination so fragments",
        "# are not dropped by a subsequent Pages .html canonicalization hop.",
    ]
    for record in sorted(records, key=lambda item: item.record_id):
        if record.collection not in LEGACY_VERSE_COLLECTIONS:
            continue
        destination = destinations[record.record_id]
        lines.append(f"/{record.record_id} /{destination.redirect_fragment} 301")
    for collection in sorted(LEGACY_VERSE_COLLECTIONS):
        lines.append(f"/{collection}/:verse_id/ /{collection}/:verse_id 301")
        lines.append(f"/{collection}/:verse_id.html /{collection}/:verse_id 301")
    return "\n".join(lines) + "\n"


def clean_legacy_output(html_output: Path) -> None:
    for name in sorted(VERSE_COLLECTIONS):
        target = html_output / name
        if target.exists():
            if not target.is_dir() or target.is_symlink():
                raise ValueError(f"refusing to clean non-directory legacy output: {target}")
            shutil.rmtree(target)


def stage_verse_publication(
    root: Path,
    *,
    map_output: Path | None = None,
    redirects_output: Path | None = None,
    clean_html_output: Path | None = None,
) -> dict:
    root = root.resolve()
    verses = load_verse_records(root)
    if not verses:
        raise ValueError(f"no verse records found beneath {root}")
    hosts = load_host_records(root)
    line_index = build_line_index(hosts)
    internal_labels = internal_heading_labels(verses)
    internal_levels = internal_heading_levels(verses)

    destinations: dict[str, Destination] = {}
    fallback_records: list[VerseRecord] = []
    owner_methods: dict[str, int] = defaultdict(int)
    duplicate_copies = 0

    for verse in verses:
        hits: list[tuple[HostRecord, str, str | None, int]] = []
        # Stub-titled residue headings are deliberately dropped by the legacy
        # residue presentation, so they cannot provide dependable public
        # anchors even when their verse text survives nearby.
        if not verse.title.startswith("Stub:"):
            for host_index in candidate_hosts(verse, hosts, line_index):
                host = hosts[host_index]
                occurrence = best_heading_for_occurrence(host, verse)
                if occurrence is not None:
                    label, explicit, position = occurrence
                    if label not in VERSE_CONTAINER_LABELS:
                        hits.append((host, label, explicit, position))

        owner = choose_owner(verse, hits) if hits else None
        if owner is None:
            fallback_records.append(verse)
            owner_methods["trunk-fallback"] += 1
            if len(hits) > 1:
                owner_methods["ambiguous-copy-fallback"] += 1
            continue

        host, label, explicit, _, method = owner
        if len(hits) > 1:
            duplicate_copies += 1
        anchor = explicit or boris_slug(label)
        if not anchor:
            fallback_records.append(verse)
            owner_methods["missing-anchor-fallback"] += 1
            continue
        destinations[verse.record_id] = Destination(
            public_path=f"{host.record_id}.html",
            fragment=anchor,
            host_path=str(host.source_path.relative_to(root)),
            host_id=host.record_id,
            method=method,
            anchor_heading=label,
        )
        owner_methods[method] += 1

    # Stable unique trunk anchors are explicit, so they survive re-leveling and
    # duplicate slug behavior in the compiled page.
    used_fallback_anchors: set[str] = set()
    for verse in fallback_records:
        base = stable_fallback_anchor(verse.record_id)
        anchor = base
        suffix = 2
        while anchor in used_fallback_anchors:
            anchor = f"{base}-{suffix}"
            suffix += 1
        used_fallback_anchors.add(anchor)
        destinations[verse.record_id] = Destination(
            public_path=f"{verse.collection}.html",
            fragment=anchor,
            host_path=f"{verse.collection}.md",
            host_id=verse.collection,
            method="trunk-fallback",
            anchor_heading=verse.title,
        )

    by_collection: dict[str, list[tuple[VerseRecord, Destination]]] = {
        collection: [] for collection in sorted(VERSE_COLLECTIONS)
    }
    fallback_by_collection: dict[str, list[tuple[VerseRecord, Destination]]] = {
        collection: [] for collection in sorted(VERSE_COLLECTIONS)
    }
    verse_by_id = {verse.record_id: verse for verse in verses}
    for record_id, destination in destinations.items():
        verse = verse_by_id[record_id]
        by_collection[verse.collection].append((verse, destination))
        if destination.method == "trunk-fallback":
            fallback_by_collection[verse.collection].append((verse, destination))

    for collection in sorted(VERSE_COLLECTIONS):
        append_trunk_publication(
            root,
            collection,
            by_collection[collection],
            fallback_by_collection[collection],
            internal_labels,
        )

    generic_headings_softened = soften_nested_generic_verse_headings(
        root,
        internal_labels,
        internal_levels,
    )
    titles = {verse.record_id: verse.title for verse in verses}
    rewritten_links = rewrite_wiki_links(root, destinations, titles)
    relations_remapped, relations_dropped, relation_rewrites = rewrite_verse_relations(root, destinations)

    remaining = []
    verse_target_re = re.compile(r"\[\[(?:" + "|".join(sorted(VERSE_COLLECTIONS)) + r")/")
    for path in sorted(root.rglob("*.md")):
        if _collection_of(path, root) in VERSE_COLLECTIONS and path.parent != root:
            text = path.read_text(encoding="utf-8")
            if verse_target_re.search(text):
                remaining.append(str(path.relative_to(root)))
    if remaining:
        raise ValueError(
            "unrewritten verse wiki links remain in staged input: " + ", ".join(remaining[:8])
        )

    remove_staged_verse_files(verses)

    if clean_html_output is not None:
        clean_legacy_output(clean_html_output)

    witness_data = {verse.record_id: verse_witnesses(verse.body) for verse in verses}
    stanza_groups = {
        verse.record_id: witness_data[verse.record_id][0]
        for verse in verses
    }
    map_payload = {
        "format": "filed-verse-publication-map",
        "schema_version": 1,
        "relation_rewrites": sorted(
            relation_rewrites,
            key=lambda item: (item["source"], item["kind"], item["verse"]),
        ),
        "verses": [
            {
                "id": verse.record_id,
                "collection": verse.collection,
                "title": verse.title,
                **({"legacy_path": f"{verse.record_id}.html",
                    "legacy_canonical_path": verse.record_id}
                   if verse.collection in LEGACY_VERSE_COLLECTIONS else {}),
                "public_path": destinations[verse.record_id].public_path,
                "fragment": destinations[verse.record_id].fragment,
                "destination": destinations[verse.record_id].public_fragment,
                "host_path": destinations[verse.record_id].host_path,
                "host_id": destinations[verse.record_id].host_id,
                "method": destinations[verse.record_id].method,
                "anchor_heading": destinations[verse.record_id].anchor_heading,
                "verse_lines": [line for stanza in stanza_groups[verse.record_id] for line in stanza],
                "stanzas": stanza_groups[verse.record_id],
                "stanza_count": stanza_count(verse.normalized_body),
                "witness_stanza_count": len(stanza_groups[verse.record_id]),
                "source_line_count": witness_data[verse.record_id][2],
                "witness_line_count": len([
                    line for stanza in stanza_groups[verse.record_id] for line in stanza
                ]),
                "witness_exceptions": witness_data[verse.record_id][1],
            }
            for verse in sorted(verses, key=lambda item: item.record_id)
        ],
    }
    if map_output is not None:
        map_output.parent.mkdir(parents=True, exist_ok=True)
        map_output.write_text(json.dumps(map_payload, indent=2) + "\n", encoding="utf-8")

    if redirects_output is not None:
        redirects_output.parent.mkdir(parents=True, exist_ok=True)
        redirects_output.write_text(build_redirects(verses, destinations), encoding="utf-8")

    return {
        "verses": len(verses),
        "inline_hosts": len(verses) - len(fallback_records),
        "fallbacks": len(fallback_records),
        "duplicate_copies": duplicate_copies,
        "wiki_links_rewritten": rewritten_links,
        "relations_remapped": relations_remapped,
        "relations_dropped": relations_dropped,
        "generic_headings_softened": generic_headings_softened,
        "owner_methods": dict(sorted(owner_methods.items())),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("content_dir", type=Path, help="Staged Markdown content directory")
    parser.add_argument("--map-output", type=Path, help="Write the explicit verse destination map")
    parser.add_argument("--redirects-output", type=Path, help="Write Cloudflare Pages _redirects")
    parser.add_argument(
        "--clean-html-output",
        type=Path,
        help="Remove stale verse collection directories beneath a previous HTML output tree",
    )
    args = parser.parse_args(argv)

    if not args.content_dir.is_dir():
        print(f"verse_publish_stage: not a directory: {args.content_dir}", file=sys.stderr)
        return 2

    try:
        summary = stage_verse_publication(
            args.content_dir,
            map_output=args.map_output,
            redirects_output=args.redirects_output,
            clean_html_output=args.clean_html_output,
        )
    except (OSError, UnicodeError, ValueError) as error:
        print(f"verse_publish_stage: {error}", file=sys.stderr)
        return 1

    print(
        "Verse publication staging: %(verses)d verses "
        "(%(inline_hosts)d inline, %(fallbacks)d trunk fallback, "
        "%(duplicate_copies)d with duplicate copies); "
        "%(wiki_links_rewritten)d wiki links rewritten; "
        "%(relations_remapped)d staged relations remapped "
        "(%(relations_dropped)d impossible self/duplicate edges dropped)"
        % summary
    )
    print("Verse owner methods: " + json.dumps(summary["owner_methods"], sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
