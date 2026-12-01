#!/usr/bin/env python3
"""verse_publication_check.py — post-render gate for inline verse publication.

This validator is read-only.  It checks the certified HTML tree against the
explicit pre-render map written by ``scripts/verse_publish_stage.py``:

  * no standalone haiku/limerick article HTML survives;
  * search and sitemap contain no standalone verse documents or URLs;
  * every mapped destination file exists, contains exactly one target fragment,
    and exposes the mapped verse heading in the rendered search index;
  * normalized verse lines appear in order in the destination HTML (the
    pre-render owner comparison is responsible for stanza-boundary equality);
  * both collection trunks link every verse to its mapped inline destination;
  * relation edges remapped away from omitted verse entities render as links to
    their mapped public owner records;
  * ``_redirects`` carries exactly one Cloudflare Pages compatibility rule for
    every legacy standalone verse route and stays within the static-rule cap.

Usage:
    python3 scripts/verse_publication_check.py HTML_DIR VERSE_MAP_JSON
"""

from __future__ import annotations

import argparse
import html as html_lib
import json
import posixpath
import re
import sys
from pathlib import Path

VERSE_COLLECTIONS = ("haikus", "limericks")
MAX_STATIC_REDIRECTS = 2000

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


def normalize_rendered_text(text: str) -> list[str]:
    text = text.translate(_TYPOGRAPHY)
    return [line.strip() for line in text.splitlines() if line.strip()]


def html_text_lines(html_text: str) -> list[str]:
    """Best-effort rendered-text lines, preserving paragraph/stanza boundaries."""
    text = re.sub(r"<br\s*/?>", "\n", html_text, flags=re.I)
    text = re.sub(r"</p\s*>", "\n\n", text, flags=re.I)
    text = re.sub(r"</h[1-6]\s*>", "\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)
    return normalize_rendered_text(html_lib.unescape(text))


def normalized_line(line: str) -> str:
    return html_lib.unescape(line).translate(_TYPOGRAPHY).strip()


def lines_in_order(needle_lines: list[str], haystack_lines: list[str]) -> bool:
    """True when every needle line appears in order as a full rendered line."""
    if not needle_lines:
        return True
    position = 0
    for needle in needle_lines:
        needle = normalized_line(needle)
        found = False
        while position < len(haystack_lines):
            if haystack_lines[position] == needle:
                found = True
                position += 1
                break
            position += 1
        if not found:
            return False
    return True


def parse_redirects(path: Path) -> list[tuple[str, str, str]]:
    rules: list[tuple[str, str, str]] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) >= 2:
            rules.append((parts[0], parts[1], parts[2] if len(parts) >= 3 else "302"))
    return rules


def is_dynamic_redirect(source: str) -> bool:
    return "*" in source or re.search(r"/:[A-Za-z]\w*", source) is not None


def fragment_section_html(rendered: str, fragment: str) -> str:
    """HTML following a heading fragment until the next heading of equal or higher rank."""
    start_match = re.search(
        rf'<h([1-6])[^>]*id=["\']{re.escape(fragment)}["\'][^>]*>',
        rendered,
        flags=re.I,
    )
    if start_match is None:
        return ""
    level = int(start_match.group(1))
    start = start_match.end()
    for match in re.finditer(r"<h([1-6])(?:\s|>)", rendered[start:], flags=re.I):
        if int(match.group(1)) <= level:
            return rendered[start : start + match.start()]
    return rendered[start:]


def stanza_paragraph_count(section_html: str, stanzas: list[list[str]]) -> int:
    """Count rendered paragraphs that carry at least one witness verse line."""
    witnesses = {normalized_line(line) for stanza in stanzas for line in stanza}
    if not witnesses:
        return 0
    count = 0
    for paragraph in re.findall(r"<p(?:\s[^>]*)?>(.*?)</p\s*>", section_html, flags=re.I | re.S):
        if any(normalized_line(line) in witnesses for line in html_text_lines(paragraph)):
            count += 1
    return count


def relative_output_href(source_output: str, target_output: str) -> str:
    source_directory = posixpath.dirname(source_output) or "."
    return posixpath.relpath(target_output, source_directory)


def semantic_relation_items(rendered: str) -> list[str]:
    section = re.search(
        r'<section class="semantic-relations".*?</section\s*>',
        rendered,
        flags=re.I | re.S,
    )
    if section is None:
        return []
    return re.findall(r"<li(?:\s[^>]*)?>.*?</li\s*>", section.group(0), flags=re.I | re.S)


def check_publication(html_dir: Path, map_path: Path) -> list[str]:
    findings: list[str] = []
    try:
        payload = json.loads(map_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        return [f"verse publication map unreadable: {error}"]
    if payload.get("format") != "filed-verse-publication-map":
        return [f"unexpected verse map format: {payload.get('format')!r}"]
    verses = payload.get("verses")
    if not isinstance(verses, list) or not verses:
        return ["verse publication map carries no verses"]

    ids = [entry.get("id") for entry in verses]
    if len(ids) != len(set(ids)):
        findings.append("verse publication map contains duplicate verse IDs")

    # No standalone article files survive under either collection directory.
    for collection in VERSE_COLLECTIONS:
        directory = html_dir / collection
        if directory.exists():
            survivors = sorted(directory.rglob("*.html"))
            if survivors:
                findings.append(
                    f"{len(survivors)} standalone {collection} HTML file(s) survive, "
                    f"first: {survivors[0].relative_to(html_dir)}"
                )

    search_path = html_dir / "_boris" / "search" / "search-index.json"
    search_documents: dict[str, dict] = {}
    if not search_path.is_file():
        findings.append("rendered search index missing")
    else:
        try:
            search = json.loads(search_path.read_text(encoding="utf-8"))
            documents = search.get("documents", [])
            for document in documents:
                path = document.get("path", "")
                search_documents[path] = document
                if path.startswith(("haikus/", "limericks/")):
                    findings.append(f"standalone verse search document remains: {path}")
        except (OSError, UnicodeError, json.JSONDecodeError) as error:
            findings.append(f"rendered search index unreadable: {error}")

    sitemap_path = html_dir / "sitemap.xml"
    sitemap_urls: set[str] = set()
    if not sitemap_path.is_file():
        findings.append("sitemap.xml missing")
    else:
        sitemap = sitemap_path.read_text(encoding="utf-8")
        sitemap_urls = set(re.findall(r"<loc>(.*?)</loc>", sitemap))
        for url in sorted(sitemap_urls):
            if re.search(r"https://filed\.fyi/(?:haikus|limericks)/", url):
                findings.append(f"standalone verse sitemap URL remains: {url}")

    redirects_path = html_dir / "_redirects"
    redirect_rules: list[tuple[str, str, str]] = []
    static_redirect_rules: dict[str, tuple[str, str]] = {}
    dynamic_redirect_rules: dict[str, tuple[str, str]] = {}
    if not redirects_path.is_file():
        findings.append("Cloudflare Pages _redirects file missing")
    else:
        redirect_rules = parse_redirects(redirects_path)
        static_sources = [source for source, _, _ in redirect_rules if not is_dynamic_redirect(source)]
        dynamic_sources = [source for source, _, _ in redirect_rules if is_dynamic_redirect(source)]
        if len(static_sources) > MAX_STATIC_REDIRECTS:
            findings.append(
                f"_redirects has {len(static_sources)} static rules; "
                f"Cloudflare Pages cap is {MAX_STATIC_REDIRECTS}"
            )
        if len(dynamic_sources) > 100:
            findings.append(
                f"_redirects has {len(dynamic_sources)} dynamic rules; Cloudflare Pages cap is 100"
            )
        if len(static_sources) != len(set(static_sources)):
            findings.append("_redirects contains duplicate static source paths")
        if dynamic_sources and static_sources:
            first_dynamic = next(
                index for index, (source, _, _) in enumerate(redirect_rules) if is_dynamic_redirect(source)
            )
            if any(not is_dynamic_redirect(source) for source, _, _ in redirect_rules[first_dynamic:]):
                findings.append("static _redirects rules appear after dynamic rules")
        static_redirect_rules = {
            source: (target, status)
            for source, target, status in redirect_rules
            if not is_dynamic_redirect(source)
        }
        dynamic_redirect_rules = {
            source: (target, status)
            for source, target, status in redirect_rules
            if is_dynamic_redirect(source)
        }

    for collection in VERSE_COLLECTIONS:
        source = f"/{collection}/:verse_id/"
        if dynamic_redirect_rules.get(source) != (f"/{collection}/:verse_id", "301"):
            findings.append(f"missing trailing-slash normalizer redirect for {collection}")

    trunk_html: dict[str, str] = {}
    for collection in VERSE_COLLECTIONS:
        trunk_path = html_dir / f"{collection}.html"
        if not trunk_path.is_file():
            findings.append(f"collection trunk missing: {collection}.html")
        else:
            trunk_html[collection] = trunk_path.read_text(encoding="utf-8")

    required_sitemap_paths: set[str] = set()
    for entry in verses:
        record_id = entry.get("id", "")
        destination = entry.get("destination", "")
        public_path = entry.get("public_path", "")
        fragment = entry.get("fragment", "")
        collection = entry.get("collection", "")
        label = f"{record_id} -> {destination}"

        if not record_id or not public_path or not fragment or collection not in VERSE_COLLECTIONS:
            findings.append(f"malformed verse map entry: {entry!r}")
            continue

        target = html_dir / public_path
        if not target.is_file():
            findings.append(f"missing destination HTML for {label}")
            continue
        rendered = target.read_text(encoding="utf-8")
        id_pattern = re.compile(rf'id=["\']{re.escape(fragment)}["\']')
        id_count = len(id_pattern.findall(rendered))
        if id_count != 1:
            findings.append(f"destination fragment occurs {id_count} time(s) for {label}")

        verse_lines = entry.get("verse_lines") or []
        if verse_lines and not lines_in_order(verse_lines, html_text_lines(rendered)):
            findings.append(f"rendered verse lines missing or out of order for {label}")

        stanzas = entry.get("stanzas") or []
        if isinstance(stanzas, list) and stanzas:
            witness_stanzas = len([stanza for stanza in stanzas if stanza])
            declared_stanzas = entry.get("stanza_count") or witness_stanzas
            if witness_stanzas > declared_stanzas:
                findings.append(f"verse map stanza metadata is inconsistent for {label}")
            section_html = fragment_section_html(rendered, fragment)
            rendered_stanza_paragraphs = stanza_paragraph_count(section_html, stanzas)
            if rendered_stanza_paragraphs < witness_stanzas:
                findings.append(
                    f"rendered stanza paragraphs collapsed or missing for {label}: "
                    f"{rendered_stanza_paragraphs}/{witness_stanzas} witness-bearing stanza(s)"
                )
        elif entry.get("stanza_count") and verse_lines:
            findings.append(f"verse map lacks stanza witness groups for {label}")

        document = search_documents.get(public_path)
        if document is None:
            findings.append(f"destination missing from search index for {label}")
        else:
            sections = [
                section
                for section in document.get("sections", [])
                if isinstance(section, dict)
            ]
            section = next((item for item in sections if item.get("fragment") == fragment), None)
            if section is None:
                findings.append(f"destination fragment missing from search index for {label}")
            elif verse_lines and not (section.get("text", "").strip() or section.get("code", "").strip()):
                findings.append(f"mapped search section has empty indexed text for {label}")

        required_sitemap_paths.add(public_path)
        expected_redirect = f"/{destination}"
        legacy_source = f"/{record_id}"
        actual_redirect = static_redirect_rules.get(legacy_source)
        if actual_redirect is None:
            findings.append(f"missing legacy redirect for {record_id}")
        elif actual_redirect[0] != expected_redirect or actual_redirect[1] != "301":
            findings.append(
                f"legacy redirect for {record_id} is {actual_redirect}, "
                f"expected ({expected_redirect!r}, '301')"
            )

        trunk = trunk_html.get(collection, "")
        href = f'href="/{destination}"'
        if trunk and href not in trunk:
            findings.append(f"collection trunk does not link {label}")

    relation_rewrites = payload.get("relation_rewrites", [])
    if not isinstance(relation_rewrites, list):
        findings.append("verse map relation_rewrites is not a list")
    else:
        for rewrite in relation_rewrites:
            if not isinstance(rewrite, dict):
                findings.append(f"malformed relation rewrite entry: {rewrite!r}")
                continue
            source = rewrite.get("source", "")
            kind = rewrite.get("kind", "")
            verse = rewrite.get("verse", "")
            target_path = rewrite.get("target_path", "")
            if not source or not kind or not verse or not target_path:
                findings.append(f"malformed relation rewrite entry: {rewrite!r}")
                continue
            source_path = f"{source}.html"
            source_file = html_dir / source_path
            label = f"{source} -[{kind}]-> {verse}"
            if not source_file.is_file():
                findings.append(f"relation rewrite source HTML missing for {label}")
                continue
            rendered = source_file.read_text(encoding="utf-8")
            expected_href = relative_output_href(source_path, target_path)
            items = semantic_relation_items(rendered)
            if not items:
                findings.append(f"relation rewrite source has no rendered semantic relation slot for {label}")
                continue
            pattern = re.compile(
                rf'data-relation-kind=["\']{re.escape(kind)}["\'].*?'
                rf'<a\s+href=["\']{re.escape(expected_href)}["\']',
                flags=re.I | re.S,
            )
            if not any(pattern.search(item) for item in items):
                findings.append(
                    f"rendered relation slot missing mapped owner link for {label}: {expected_href}"
                )

    expected_dynamic_sources = {f"/{collection}/:verse_id/" for collection in VERSE_COLLECTIONS}
    unexpected_verse_redirects = [
        source
        for source, _, _ in redirect_rules
        if source.startswith(("/haikus/", "/limericks/"))
        and source not in {f"/{entry.get('id')}" for entry in verses}
        and source not in expected_dynamic_sources
    ]
    if unexpected_verse_redirects:
        findings.append(
            "unexpected verse redirect rule(s): " + ", ".join(sorted(unexpected_verse_redirects)[:5])
        )

    for public_path in sorted(required_sitemap_paths):
        expected = f"https://filed.fyi/{public_path}"
        if sitemap_urls and expected not in sitemap_urls:
            findings.append(f"mapped destination missing from sitemap: {public_path}")

    # Preserve order but collapse repeated findings into one line with a count.
    counts: dict[str, int] = {}
    ordered: list[str] = []
    for finding in findings:
        counts[finding] = counts.get(finding, 0) + 1
        if counts[finding] == 1:
            ordered.append(finding)
    return [
        finding if counts[finding] == 1 else f"{finding} ({counts[finding]} occurrences)"
        for finding in ordered
    ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html_dir", type=Path, help="Rendered HTML directory")
    parser.add_argument("verse_map", type=Path, help="verse-publication-map JSON")
    args = parser.parse_args(argv)

    if not args.html_dir.is_dir():
        print(f"verse_publication_check: not a directory: {args.html_dir}", file=sys.stderr)
        return 2
    findings = check_publication(args.html_dir, args.verse_map)
    if findings:
        for finding in findings[:80]:
            print(f"  !! {finding}", file=sys.stderr)
        if len(findings) > 80:
            print(f"  !! … {len(findings) - 80} additional finding(s)", file=sys.stderr)
        print(f"Verse publication check failed: {len(findings)} finding(s).", file=sys.stderr)
        return 1
    print(
        "Verse publication check passed: no standalone verse routes; "
        "mapped fragments, search destinations, sitemap paths, trunk links, "
        "remapped relation links, and legacy redirects are present."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
