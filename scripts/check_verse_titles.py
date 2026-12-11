#!/usr/bin/env python3
"""check_verse_titles.py — reject redundant collection labels in verse titles.

Verse record titles feed the collection indexes, fallback headings, search
index, and default wiki-link labels. A leading ``Limericks:`` or trailing
``Aphorisms`` therefore repeats information the collection already carries
and hides the useful subject text in navigation.

Policy:

  * verse record titles must not begin with their
    singular or plural collection label followed by a colon;
  * those titles must not end with their plural collection label;
  * first H1s must not begin with the same colonated collection label; and
  * non-aphorism H1s must not end with
    their plural collection label either.

The aphorism collection's long-standing ``… Aphorisms`` H1 convention is
intentional record furniture and is not flagged. Only titles are navigation
metadata there.

Usage:
    python3 scripts/check_verse_titles.py content
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

VERSE_COLLECTIONS = {
    "aphorisms": ("aphorism", "aphorisms"),
    "haikus": ("haiku", "haikus"),
    "limericks": ("limerick", "limericks"),
    "epitaphs": ("epitaph", "epitaphs"),
    "virelais": ("virelai", "virelais"),
}

TITLE_RE = re.compile(r"^title:[ \t]*([^\n]+?)[ \t]*$", re.M)
H1_RE = re.compile(r"^#[ \t]+(.+?)[ \t]*$", re.M)


def split_frontmatter(text: str) -> tuple[str, str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end >= 0:
            return text[4:end], text[end + 5 :]
    return "", text


def leading_label(value: str, singular: str, plural: str) -> str | None:
    match = re.match(rf"^(?P<label>{re.escape(singular)}|{re.escape(plural)}):(?:\s+|$)", value, re.I)
    return match.group("label") if match else None


def trailing_plural_label(value: str, plural: str) -> str | None:
    match = re.search(rf"(?:^|\s+)(?P<label>{re.escape(plural)})$", value, re.I)
    return match.group("label") if match else None


def inspect_file(path: Path, root: Path) -> list[str]:
    relative = path.relative_to(root)
    collection = relative.parts[0]
    singular, plural = VERSE_COLLECTIONS[collection]
    text = path.read_text(encoding="utf-8")
    frontmatter, body = split_frontmatter(text)
    title_match = TITLE_RE.search(frontmatter)
    title = title_match.group(1).strip() if title_match else ""
    if len(title) >= 2 and title[0] in {"\"", "'"} and title[-1] == title[0]:
        title = title[1:-1]
    h1_match = H1_RE.search(body)
    h1 = h1_match.group(1).strip() if h1_match else ""

    findings = []
    title_leading = leading_label(title, singular, plural)
    if title_leading:
        findings.append(
            f"{relative}: title begins with redundant collection label '{title_leading}:'"
        )
    title_trailing = trailing_plural_label(title, plural)
    if title_trailing:
        findings.append(
            f"{relative}: title ends with redundant collection label '{title_trailing}'"
        )
    h1_leading = leading_label(h1, singular, plural)
    if h1_leading:
        findings.append(
            f"{relative}: first H1 begins with redundant collection label '{h1_leading}:'"
        )
    if collection != "aphorisms":
        h1_trailing = trailing_plural_label(h1, plural)
        if h1_trailing:
            findings.append(
                f"{relative}: first H1 ends with redundant collection label '{h1_trailing}'"
            )
    return findings


def check_directory(root: Path) -> list[str]:
    findings = []
    for collection in sorted(VERSE_COLLECTIONS):
        directory = root / collection
        if not directory.is_dir():
            continue
        for path in sorted(directory.glob("*.md")):
            findings.extend(inspect_file(path, root))
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("content_dir", type=Path, help="Markdown content directory")
    args = parser.parse_args(argv)

    root = args.content_dir
    if not root.is_dir():
        print(f"check_verse_titles: not a directory: {root}", file=sys.stderr)
        return 2
    try:
        findings = check_directory(root)
    except (OSError, UnicodeError) as error:
        print(f"check_verse_titles: {error}", file=sys.stderr)
        return 2

    for finding in findings:
        print(f"FAIL: {finding}")
    if findings:
        print(f"check_verse_titles: {len(findings)} collection-label violation(s)")
        return 1
    print("PASS: verse titles do not repeat their collection labels.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
