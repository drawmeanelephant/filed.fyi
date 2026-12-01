#!/usr/bin/env python3
"""verse_publish_stage.py — retire standalone verse routes before Boris renders.

Filed keeps haiku and limerick Markdown records in ``content/`` as canonical
graph/source records.  Public HTML is compiled from a staged copy.  This script
rewrites that staged copy before Boris runs:

  * finds complete inline verse copies in mascot, lorelog, reference, and post
    records using a typography/markup-insensitive comparison that still
    preserves verse lines and stanza boundaries;
  * chooses one explicit owner when a verse is copied into more than one host;
  * stages unmatched, ambiguous, partial, or stub-titled verse records onto the
    appropriate collection trunk beneath stable explicit anchors;
  * adds a verse index to each collection trunk whose links use the selected
    public ``path#fragment`` destinations;
  * rewrites wiki links to verse IDs as ordinary root-relative Markdown links;
  * removes staged relation edges that target omitted verse entities;
  * removes the standalone verse Markdown files from the staged input only;
  * writes the explicit verse-ID-to-destination map used by the post-render
    gate, plus Cloudflare Pages ``_redirects`` compatibility rules; and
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
VERSE_COLLECTIONS = {"haikus", "limericks"}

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
    trailing hard-break spaces, repeated blank lines, and Markdown emphasis
    markers.  It does not collapse nonblank lines or remove blank-line stanza
    boundaries: every retained line and every stanza break must still appear
    in order for a host to count as carrying the full verse.
    """
    text = text.replace("\r\n", "\n").replace("\r", "\n").translate(_TYPOGRAPHY)
    lines: list[str] = []
    for raw in text.split("\n"):
        line = raw.rstrip().replace("*", "").replace("`", "")
        lines.append(line)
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


def rendered_text_line(line: str) -> str:
    """Approximate the visible rendered text of one Markdown verse line."""
    line = line.strip()
    line = re.sub(r"\[\[([^\]|#\n]+)(?:#[^\]|\n]+)?\|([^\]\n]+)\]\]", r"\2", line)
    line = re.sub(r"\[\[([^\]|#\n]+)(?:#[^\]|\n]+)?\]\]", r"\1", line)
    line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)
    # Raw inline HTML tags disappear as markup; entity-escaped tag text must
    # survive until html.unescape makes it visible text.
    line = re.sub(r"<[^>]+>", "", line)
    line = re.sub(r"^\s*(?:[-+*]|\d+[.)])\s+", "", line)
    line = re.sub(r"^\s*>\s?", "", line)
    line = html.unescape(line).strip()
    if re.fullmatch(r"[-*_\s]+", line):
        return ""
    return line


def verse_text_lines(raw_body: str) -> list[str]:
    """Rendered-text witness lines for post-render destination checks.

    Owner selection still compares the complete normalized body.  For the
    post-render spot check, prefer lines whose source spelling survives the
    Markdown renderer directly; lines using inline code, raw HTML, escaped
    punctuation, or emphasis are deliberately not used as witnesses.
    """
    witnesses: list[str] = []
    for raw_line in raw_body.splitlines():
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        if any(marker in raw_line for marker in ("<", ">", "\\", "*", "_", "`")):
            continue
        normalized = normalize_verse_text(raw_line)
        rendered = rendered_text_line(normalized)
        if rendered:
            witnesses.append(rendered)
    if witnesses:
        return witnesses

    # Some records emphasize every poetic line. In that case the markup-free
    # normalized rendering is still a useful witness: owner selection has
    # already required the complete normalized body, and the renderer's own
    # output shows whether the destination kept those lines.
    for line in normalize_verse_text(raw_body).splitlines():
        if line.strip() and not line.lstrip().startswith("#"):
            rendered = rendered_text_line(line)
            if rendered:
                witnesses.append(rendered)
    return witnesses


def stanza_count(normalized_body: str) -> int:
    """Count blank-line-separated verse blocks, ignoring heading lines."""
    count = 0
    in_text = False
    for line in normalized_body.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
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


def preferred_collection(record_id: str) -> str | None:
    stem = record_id.split("/", 1)[-1]
    if re.fullmatch(r"(?:HAI|LIM)-\d+", stem):
        return "mascots"
    if "-LLG-" in stem:
        return "lorelog"
    if "-FREF-" in stem:
        return "reference"
    if "-FFP-" in stem or re.fullmatch(r"(?:HAI|LIM)-FFP-\d+", stem):
        return "posts"
    if "-DS-" in stem:
        return "lorelog"
    return None


def choose_owner(
    verse: VerseRecord, hits: list[tuple[HostRecord, str, str | None, int]]
) -> tuple[HostRecord, str, str | None, int, str] | None:
    """Choose one explicit owner, or return None for trunk fallback."""
    if len(hits) == 1:
        host, label, explicit, position = hits[0]
        return host, label, explicit, position, "only-copy"

    relation_matches = [hit for hit in hits if hit[0].record_id in verse.relations]
    if len(relation_matches) == 1:
        host, label, explicit, position = relation_matches[0]
        return host, label, explicit, position, "declared-relation"

    preferred = preferred_collection(verse.record_id)
    pool = hits
    if preferred:
        preferred_hits = [hit for hit in hits if hit[0].collection == preferred]
        if len(preferred_hits) == 1:
            host, label, explicit, position = preferred_hits[0]
            return host, label, explicit, position, f"preferred-{preferred}"
        if preferred_hits:
            pool = preferred_hits

    title_key = plain_key(verse.title)
    title_hits = [hit for hit in pool if plain_key(hit[0].title) == title_key]
    if len(title_hits) == 1:
        host, label, explicit, position = title_hits[0]
        return host, label, explicit, position, "host-title"

    numeric = re.fullmatch(r"(?:HAI|LIM)-(\d+)", verse.record_id.split("/", 1)[-1])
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


def relevel_fallback_body(body: str) -> str:
    """Re-level headings inside a fallback verse beneath its h3 title."""
    output: list[str] = []
    for line in body.splitlines():
        match = HEADING_RE.match(line)
        if not match:
            output.append(line)
            continue
        label, _ = heading_parts(match.group(2))
        if label in {"Haikus", "Limericks"}:
            # The fallback entry title already supplies the public anchor.
            # Repeating the generic collection heading in every recovered
            # record would emit duplicate id="haikus"/"limericks" elements.
            continue
        level = len(match.group(1))
        new_level = 4 if level in (1, 2, 3) else min(6, level + 1)
        output.append("#" * new_level + " " + match.group(2))
    return "\n".join(output).strip("\n")


def append_trunk_publication(
    root: Path,
    collection: str,
    entries: list[tuple[VerseRecord, Destination]],
    fallbacks: list[tuple[VerseRecord, Destination]],
) -> None:
    trunk = root / f"{collection}.md"
    text = trunk.read_text(encoding="utf-8")
    title = "Haiku" if collection == "haikus" else "Limerick"

    lines = ["", f"## {title} index", ""]
    lines.append(
        f'<nav class="verse-index" data-boris-search-exclude aria-label="{title} index">'
    )
    lines.append("<ul>")
    for verse, destination in sorted(entries, key=lambda item: item[0].record_id):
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
        for verse, destination in sorted(fallbacks, key=lambda item: item[0].record_id):
            lines.append(f"### {verse.title} {{#{destination.fragment}}}")
            lines.append("")
            lines.append(f"**Canonical record:** `{verse.record_id}`")
            lines.append("")
            body = relevel_fallback_body(verse.body)
            if body:
                lines.append(body)
                lines.append("")
        lines.extend(["</details>", "", "</section>"])

    trunk.write_text(text.rstrip("\n") + "\n" + "\n".join(lines).rstrip("\n") + "\n", encoding="utf-8")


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


def strip_verse_relations(root: Path, verse_ids: set[str]) -> int:
    stripped = 0
    relation_line = re.compile(r"^relations:[ \t]*\[(.*?)\][ \t]*$", re.M)
    for path in sorted(root.rglob("*.md")):
        if _collection_of(path, root) in VERSE_COLLECTIONS and path.parent != root:
            continue
        text = path.read_text(encoding="utf-8")

        def rewrite(match: re.Match[str]) -> str:
            nonlocal stripped
            kept = []
            removed = False
            for item in match.group(1).split(","):
                target = item.split("=", 1)[1].strip() if "=" in item else ""
                if target in verse_ids:
                    removed = True
                    stripped += 1
                elif item.strip():
                    kept.append(item.strip())
            if not kept:
                return ""
            return "relations: [" + ", ".join(kept) + "]" if removed else match.group(0)

        updated = relation_line.sub(rewrite, text)
        # Removing a whole line can leave its newline behind; collapse only the
        # exact double-newline frontmatter artifact produced by that removal.
        updated = updated.replace("\n\nparent:", "\nparent:", 1)
        if updated != text:
            path.write_text(updated, encoding="utf-8")
    return stripped


def remove_staged_verse_files(records: list[VerseRecord]) -> None:
    for record in records:
        record.staged_path.unlink(missing_ok=True)


def build_redirects(records: list[VerseRecord], destinations: dict[str, Destination]) -> str:
    lines = [
        "# Legacy standalone verse article routes retired by inline publication.",
        "# Source fragments are client-side and cannot be evaluated by Pages; each",
        "# legacy article path redirects to the canonical inline verse destination.",
    ]
    for record in sorted(records, key=lambda item: item.record_id):
        destination = destinations[record.record_id]
        lines.append(f"/{record.record_id}.html /{destination.public_fragment} 301")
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
        )

    titles = {verse.record_id: verse.title for verse in verses}
    rewritten_links = rewrite_wiki_links(root, destinations, titles)
    stripped_relations = strip_verse_relations(root, set(destinations))

    remaining = []
    for path in sorted(root.rglob("*.md")):
        if _collection_of(path, root) in VERSE_COLLECTIONS and path.parent != root:
            text = path.read_text(encoding="utf-8")
            if re.search(r"\[\[(?:haikus|limericks)/", text):
                remaining.append(str(path.relative_to(root)))
    if remaining:
        raise ValueError(
            "unrewritten verse wiki links remain in staged input: " + ", ".join(remaining[:8])
        )

    remove_staged_verse_files(verses)

    if clean_html_output is not None:
        clean_legacy_output(clean_html_output)

    map_payload = {
        "format": "filed-verse-publication-map",
        "schema_version": 1,
        "verses": [
            {
                "id": verse.record_id,
                "collection": verse.collection,
                "title": verse.title,
                "legacy_path": f"{verse.record_id}.html",
                "public_path": destinations[verse.record_id].public_path,
                "fragment": destinations[verse.record_id].fragment,
                "destination": destinations[verse.record_id].public_fragment,
                "host_path": destinations[verse.record_id].host_path,
                "host_id": destinations[verse.record_id].host_id,
                "method": destinations[verse.record_id].method,
                "anchor_heading": destinations[verse.record_id].anchor_heading,
                "verse_lines": verse_text_lines(verse.body),
                "stanza_count": stanza_count(verse.normalized_body),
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
        "relations_stripped": stripped_relations,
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
        help="Remove stale haikus/ and limericks/ directories beneath a previous HTML output tree",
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
        "%(relations_stripped)d staged relations stripped"
        % summary
    )
    print("Verse owner methods: " + json.dumps(summary["owner_methods"], sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
