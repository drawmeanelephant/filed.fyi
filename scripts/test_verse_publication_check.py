#!/usr/bin/env python3
"""test_verse_publication_check.py — post-render verse gate regression tests."""

import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from verse_publication_check import check_publication  # noqa: E402

FAILURES = []


def check(label, condition):
    if condition:
        print(f"  ok  {label}")
    else:
        FAILURES.append(label)
        print(f"  !!  {label}")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def fixture(
    tmp,
    *,
    collapsed=False,
    empty_search=False,
    html_redirect=False,
    missing_relation=False,
    outside_fragment=False,
    split_first_stanza=False,
    witness_exception=False,
):
    root = Path(tmp)
    html_dir = root / "html"
    first = "First cold ledger"
    second = "Second line of snow"
    third = "Third line alone"
    if collapsed:
        verse_html = f"<p>{first}<br />\n{second}<br />\n{third}</p>"
    elif split_first_stanza:
        verse_html = f"<p>{first}</p>\n<p>{second}<br />\n{third}</p>"
    elif outside_fragment:
        verse_html = ""
    else:
        verse_html = f"<p>{first}<br />\n{second}</p>\n<p>{third}</p>"
    outside_html = ""
    if outside_fragment:
        outside_html = f"""<h3 id="other-section">Other section</h3>
<p>{first}<br />\n{second}</p>
<p>{third}</p>"""
    write(
        html_dir / "mascots" / "M-0001.html",
        f"""<html><body><article>
<h3 id="test-haiku">Test Haiku</h3>
{verse_html}
{outside_html}
</article></body></html>
""",
    )
    write(html_dir / "aphorisms.html", "<html><body>Aphorisms</body></html>\n")
    write(html_dir / "haikus.html", '<html><body><a href="/mascots/M-0001.html#test-haiku">Test Haiku</a></body></html>\n')
    write(html_dir / "limericks.html", "<html><body>Limericks</body></html>\n")
    write(html_dir / "epitaphs.html", "<html><body>Epitaphs</body></html>\n")
    write(html_dir / "virelais.html", "<html><body>Virelais</body></html>\n")
    relation_html = "" if missing_relation else """<section class="semantic-relations" aria-label="Semantic relations">
<ul>
<li data-relation-kind="relates_to" class="semantic-relation--relates_to"><a href="../mascots/M-0001.html">Test Host</a></li>
</ul>
</section>"""
    write(html_dir / "posts" / "POST-0001.html", f"<html><body>{relation_html}</body></html>\n")
    write(
        html_dir / "_boris" / "search" / "search-index.json",
        json.dumps(
            {
                "format": "boris-search-index",
                "documents": [
                    {
                        "path": "mascots/M-0001.html",
                        "title": "Test Host",
                        "sections": [
                            {
                                "level": 3,
                                "heading": "Test Haiku",
                                "fragment": "test-haiku",
                                "text": "" if empty_search else f"{first} {second} {third}",
                                "code": "",
                            }
                        ],
                    }
                ],
            }
        ),
    )
    write(html_dir / "sitemap.xml", "<urlset><url><loc>https://filed.fyi/mascots/M-0001.html</loc></url></urlset>\n")
    legacy_source = "/haikus/HAI-0001.html" if html_redirect else "/haikus/HAI-0001"
    write(
        html_dir / "_redirects",
        f"""{legacy_source} /mascots/M-0001#test-haiku 301
/aphorisms/:verse_id/ /aphorisms/:verse_id 301
/aphorisms/:verse_id.html /aphorisms/:verse_id 301
/haikus/:verse_id/ /haikus/:verse_id 301
/haikus/:verse_id.html /haikus/:verse_id 301
/limericks/:verse_id/ /limericks/:verse_id 301
/limericks/:verse_id.html /limericks/:verse_id 301
""",
    )
    map_path = root / "map.json"
    write(
        map_path,
        json.dumps(
            {
                "format": "filed-verse-publication-map",
                "schema_version": 1,
                "relation_rewrites": [
                    {
                        "source": "posts/POST-0001",
                        "kind": "relates_to",
                        "verse": "haikus/HAI-0001",
                        "target": "mascots/M-0001",
                        "target_path": "mascots/M-0001.html",
                        "verse_destination": "mascots/M-0001.html#test-haiku",
                    }
                ],
                "verses": [
                    {
                        "id": "haikus/HAI-0001",
                        "collection": "haikus",
                        "title": "Test Haiku",
                        "legacy_path": "haikus/HAI-0001.html",
                        "legacy_canonical_path": "haikus/HAI-0001",
                        "public_path": "mascots/M-0001.html",
                        "fragment": "test-haiku",
                        "destination": "mascots/M-0001.html#test-haiku",
                        "host_path": "mascots/001.test-host.md",
                        "host_id": "mascots/M-0001",
                        "method": "only-copy",
                        "anchor_heading": "Test Haiku",
                        "verse_lines": [first, second, third],
                        "stanzas": [[first, second], [third]],
                        "stanza_count": 2,
                        "witness_stanza_count": 2,
                        "source_line_count": 4 if witness_exception else 3,
                        "witness_line_count": 3,
                        "witness_exceptions": [
                            {
                                "line": 4,
                                "source": "---",
                                "reason": "thematic-break-is-rendered-structure-not-text",
                            }
                        ] if witness_exception else [],
                    }
                ],
            }
        ),
    )
    return html_dir, map_path


def run_case(name, **kwargs):
    tmp = tempfile.mkdtemp(prefix="verse-publication-check-test-")
    try:
        html_dir, map_path = fixture(tmp, **kwargs)
        return check_publication(html_dir, map_path)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def run_output_mutation(mutate):
    tmp = tempfile.mkdtemp(prefix="verse-publication-check-test-")
    try:
        html_dir, map_path = fixture(tmp)
        mutate(html_dir)
        return check_publication(html_dir, map_path)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def run_redirect_mutation(mutate):
    tmp = tempfile.mkdtemp(prefix="verse-publication-check-test-")
    try:
        html_dir, map_path = fixture(tmp)
        redirects = html_dir / "_redirects"
        mutate(redirects)
        return check_publication(html_dir, map_path)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def run_map_mutation(mutate):
    tmp = tempfile.mkdtemp(prefix="verse-publication-check-test-")
    try:
        html_dir, map_path = fixture(tmp)
        payload = json.loads(map_path.read_text(encoding="utf-8"))
        mutate(payload)
        map_path.write_text(json.dumps(payload), encoding="utf-8")
        return check_publication(html_dir, map_path)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    print("== post-render verse publication gate ==")
    check("complete fixture passes", run_case("pass") == [])
    check("precise witness exceptions satisfy source-line accounting",
          run_case("pass-with-exception", witness_exception=True) == [])

    aphorism_html_findings = run_output_mutation(
        lambda html_dir: (
            (html_dir / "aphorisms").mkdir(exist_ok=True),
            (html_dir / "aphorisms" / "APH-0001.html").write_text("stale", encoding="utf-8"),
        )
    )
    check("standalone aphorism HTML detected",
          any("standalone aphorisms HTML file" in finding for finding in aphorism_html_findings))

    for collection in ("epitaphs", "virelais"):
        findings = run_output_mutation(
            lambda html_dir: write(html_dir / collection / "stale.html", "stale")
        )
        check(f"standalone {collection} HTML detected",
              any(f"standalone {collection} HTML file" in finding for finding in findings))
        findings = run_redirect_mutation(
            lambda path: path.write_text(
                f"/{collection}/NEW-1 /mascots/M-0001#test-haiku 301\n"
                + path.read_text(encoding="utf-8"), encoding="utf-8")
        )
        check(f"unnecessary {collection} redirect rejected",
              any("unexpected verse redirect rule" in finding for finding in findings))

    def add_aphorism_search_document(html_dir):
        search_path = html_dir / "_boris" / "search" / "search-index.json"
        payload = json.loads(search_path.read_text(encoding="utf-8"))
        payload["documents"].append({"path": "aphorisms/APH-0001.html", "title": "Stale", "sections": []})
        search_path.write_text(json.dumps(payload), encoding="utf-8")

    aphorism_search_findings = run_output_mutation(add_aphorism_search_document)
    check("standalone aphorism search document detected",
          any("standalone verse search document remains: aphorisms/APH-0001.html" in finding
              for finding in aphorism_search_findings))

    aphorism_sitemap_findings = run_output_mutation(
        lambda html_dir: (html_dir / "sitemap.xml").write_text(
            (html_dir / "sitemap.xml").read_text(encoding="utf-8").replace(
                "</urlset>",
                "<url><loc>https://filed.fyi/aphorisms/APH-0001.html</loc></url></urlset>",
            ),
            encoding="utf-8",
        )
    )
    check("standalone aphorism sitemap URL detected",
          any("standalone verse sitemap URL remains: https://filed.fyi/aphorisms/APH-0001.html" in finding
              for finding in aphorism_sitemap_findings))

    collapsed_findings = run_case("collapsed", collapsed=True)
    check("collapsed stanza paragraphs detected",
          any("rendered stanza separation missing or out of order" in finding for finding in collapsed_findings))

    split_findings = run_case("split-first-stanza", split_first_stanza=True)
    check("a stanza split across paragraphs is not proven distinct",
          any("rendered stanza separation missing or out of order" in finding for finding in split_findings))

    outside_findings = run_case("outside-fragment", outside_fragment=True)
    check("lines outside the mapped fragment do not satisfy coverage",
          any("rendered verse lines missing or out of order" in finding for finding in outside_findings))

    accounting_findings = run_map_mutation(
        lambda payload: payload["verses"][0].__setitem__("source_line_count", 4)
    )
    check("unaccounted source lines are rejected",
          any("source lines are not fully accounted" in finding for finding in accounting_findings))

    stanza_order_findings = run_map_mutation(
        lambda payload: payload["verses"][0].__setitem__(
            "stanzas", [["Second line of snow", "First cold ledger"], ["Third line alone"]]
        )
    )
    check("map line witnesses must remain in stanza order",
          any("line witnesses are not in stanza order" in finding for finding in stanza_order_findings))

    empty_search_findings = run_case("empty-search", empty_search=True)
    check("empty mapped search section detected",
          any("mapped search section has empty indexed text" in finding for finding in empty_search_findings))

    html_redirect_findings = run_case("html-redirect", html_redirect=True)
    check("extensionless canonical redirect required",
          any("missing legacy redirect for haikus/HAI-0001" in finding for finding in html_redirect_findings))
    check("legacy .html rule rejected as coverage",
          any("unexpected verse redirect rule" in finding for finding in html_redirect_findings))

    html_target_findings = run_redirect_mutation(
        lambda path: path.write_text(
            path.read_text(encoding="utf-8").replace(
                "/mascots/M-0001#test-haiku", "/mascots/M-0001.html#test-haiku"
            ),
            encoding="utf-8",
        )
    )
    check(".html redirect target rejected",
          any("legacy redirect for haikus/HAI-0001 is" in finding for finding in html_target_findings))

    missing_relation_findings = run_case("missing-relation", missing_relation=True)
    check("missing rendered relation owner link detected",
          any("relation rewrite source has no rendered semantic relation slot" in finding
              for finding in missing_relation_findings))

    def exceed_static_cap(path):
        lines = path.read_text(encoding="utf-8").splitlines()
        extra = [f"/extra-{index} /target-{index} 301" for index in range(2000)]
        path.write_text("\n".join(lines[:1] + extra + lines[1:]) + "\n", encoding="utf-8")

    cap_findings = run_redirect_mutation(exceed_static_cap)
    check("Cloudflare static redirect cap enforced",
          any("Cloudflare Pages cap is 2000" in finding for finding in cap_findings))

    order_findings = run_redirect_mutation(
        lambda path: path.write_text(
            path.read_text(encoding="utf-8") + "/late-static /target 301\n",
            encoding="utf-8",
        )
    )
    check("static redirect ordering before dynamic rules enforced",
          any("static _redirects rules appear after dynamic rules" in finding for finding in order_findings))

    normalizer_findings = run_redirect_mutation(
        lambda path: path.write_text(
            path.read_text(encoding="utf-8").replace("/haikus/:verse_id/ /haikus/:verse_id 301\n", ""),
            encoding="utf-8",
        )
    )
    check("trailing-slash normalizer required",
          any("missing trailing-slash normalizer redirect for haikus" in finding for finding in normalizer_findings))

    aphorism_normalizer_findings = run_redirect_mutation(
        lambda path: path.write_text(
            path.read_text(encoding="utf-8").replace("/aphorisms/:verse_id/ /aphorisms/:verse_id 301\n", ""),
            encoding="utf-8",
        )
    )
    check("aphorism trailing-slash normalizer required",
          any("missing trailing-slash normalizer redirect for aphorisms" in finding
              for finding in aphorism_normalizer_findings))

    html_normalizer_findings = run_redirect_mutation(
        lambda path: path.write_text(
            path.read_text(encoding="utf-8").replace("/haikus/:verse_id.html /haikus/:verse_id 301\n", ""),
            encoding="utf-8",
        )
    )
    check(".html normalizer required",
          any("missing .html normalizer redirect for haikus" in finding
              for finding in html_normalizer_findings))

    if FAILURES:
        print("FAILED:")
        for failure in FAILURES:
            print(f"  - {failure}")
        sys.exit(1)
    print("PASS — post-render verse publication gate behavior is pinned.")


if __name__ == "__main__":
    main()
