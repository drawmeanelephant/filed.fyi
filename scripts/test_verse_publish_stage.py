#!/usr/bin/env python3
"""test_verse_publish_stage.py — Regression tests for staged verse publication.

The transform under test is pre-render-only: canonical Markdown remains in the
input tree, while the staged tree loses standalone verse inputs, gains mapped
public links, carries fallback verse text on collection trunks, and emits the
redirect/map evidence consumed by the post-render gate.

Usage:
    python3 scripts/test_verse_publish_stage.py
"""

import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from verse_publish_stage import (  # noqa: E402
    boris_slug,
    normalize_verse_text,
    stage_verse_publication,
    stable_fallback_anchor,
    verse_stanzas,
    verse_witnesses,
)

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


def fixture_root(tmp):
    root = Path(tmp) / "content"
    for collection in ("epitaphs", "virelais"):
        write(root / f"{collection}.md", f"# {collection.title()}\n\nCount: 0 records.\n")
    write(root / "haikus.md", """---
title: "Haikus"
id: haikus
status: published
---

# Haikus

Count: 1 records.
""")
    write(root / "limericks.md", """---
title: "Limericks"
id: limericks
status: published
---

# Limericks

Count: 1 records.
""")
    write(root / "aphorisms.md", """---
title: "Aphorisms"
id: aphorisms
status: published
---

# Aphorisms

Count: 2 records.
""")
    write(root / "haikus" / "hai-test.md", """---
title: "Test Haiku"
id: haikus/HAI-0001
parent: haikus
status: archived
---

# Test Haiku

## Haikus


First cold ledger  
Second line of snow  

Third line alone  
""")
    write(root / "limericks" / "lim-fallback.md", """---
title: "Fallback Limerick"
id: limericks/LIM-0002
parent: limericks
status: archived
---

# Fallback Limerick


A fallback verse must remain,  
Its stanza breaks not drift or wane.  
The second beat,  
Is also complete,  
And closes the test refrain.  
""")
    write(root / "aphorisms" / "aph-compilation.md", """---
title: "Compilation Frame"
id: aphorisms/APH-0001
parent: aphorisms
status: archived
---

# Compilation Frame

## Contextual Records

First compilation paragraph with *emphasis*.

Second compilation paragraph.
""")
    write(root / "aphorisms" / "aph-independent.md", """---
title: "Independent Aphorism"
id: aphorisms/APH-0002
parent: aphorisms
status: archived
---

# Independent Aphorism

Independent paragraph one.

Independent paragraph two.
""")
    write(root / "mascots" / "001.test-host.md", """---
title: "Test Host"
id: mascots/M-0001
parent: mascots
status: published
relations: [relates_to=haikus/HAI-0001]
---

# Test Host

## Related Haikus

### Test Haiku {#test-haiku-inline}

## Haikus


First cold ledger  
Second line of snow  

Third line alone  

## Aphorisms

### Compilation Frame {#compilation-frame-2}

## Contextual Records {#contextual-records-2}

First compilation paragraph with emphasis.

Second compilation paragraph.

### Contextual Records {#contextual-records-3}

A same-named later verse heading at a different level must remain a heading.
""")
    write(root / "posts" / "linker.md", """---
title: "Linker"
id: posts/POST-0001
parent: posts
status: published
relations: [relates_to=haikus/HAI-0001]
---

# Linker

See [[haikus/HAI-0001|Test Haiku]], [[limericks/LIM-0002|Fallback Limerick]], [[aphorisms/APH-0001|Compilation Frame]], and [[aphorisms/APH-0002|Independent Aphorism]].
""")
    return root


def test_inline_owner_and_fallback():
    print("== inline owner, link rewrite, fallback, redirects ==")
    tmp = tempfile.mkdtemp(prefix="verse-publication-test-")
    try:
        root = fixture_root(tmp)
        map_path = Path(tmp) / "map.json"
        redirects_path = Path(tmp) / "_redirects"
        html_output = Path(tmp) / "html"
        (html_output / "haikus").mkdir(parents=True)
        (html_output / "haikus" / "stale.html").write_text("stale", encoding="utf-8")

        summary = stage_verse_publication(
            root,
            map_output=map_path,
            redirects_output=redirects_path,
            clean_html_output=html_output,
        )
        check("two inline owners", summary["inline_hosts"] == 2)
        check("two trunk fallbacks", summary["fallbacks"] == 2)
        check("four wiki links rewritten", summary["wiki_links_rewritten"] == 4)
        check("verse relation remapped", summary["relations_remapped"] == 1)
        check("impossible self relation dropped", summary["relations_dropped"] == 1)
        check("standalone verse inputs removed",
              not (root / "haikus" / "hai-test.md").exists()
              and not (root / "limericks" / "lim-fallback.md").exists()
              and not (root / "aphorisms" / "aph-compilation.md").exists()
              and not (root / "aphorisms" / "aph-independent.md").exists())
        check("stale legacy output directory removed",
              not (html_output / "haikus").exists())

        linker = (root / "posts" / "linker.md").read_text(encoding="utf-8")
        check("inline wiki link rewritten to owner fragment",
              "[Test Haiku](/mascots/M-0001.html#test-haiku-inline)" in linker)
        fallback_anchor = stable_fallback_anchor("limericks/LIM-0002")
        aphorism_fallback_anchor = stable_fallback_anchor("aphorisms/APH-0002")
        check("fallback wiki link rewritten to trunk fragment",
              f"[Fallback Limerick](/limericks.html#{fallback_anchor})" in linker)
        check("inline aphorism wiki link rewritten to owner fragment",
              "[Compilation Frame](/mascots/M-0001.html#compilation-frame-2)" in linker)
        check("independent aphorism wiki link rewritten to trunk fragment",
              f"[Independent Aphorism](/aphorisms.html#{aphorism_fallback_anchor})" in linker)
        check("no verse wiki target remains",
              "[[haikus/" not in linker
              and "[[limericks/" not in linker
              and "[[aphorisms/" not in linker)

        host = (root / "mascots" / "001.test-host.md").read_text(encoding="utf-8")
        check("impossible self relation line removed", "relations:" not in host)
        check("external verse relation remapped to owner",
              "relations: [relates_to=mascots/M-0001]" in linker)

        haiku_trunk = (root / "haikus.md").read_text(encoding="utf-8")
        limerick_trunk = (root / "limericks.md").read_text(encoding="utf-8")
        aphorism_trunk = (root / "aphorisms.md").read_text(encoding="utf-8")
        check("haiku trunk index uses inline destination",
              'href="/mascots/M-0001.html#test-haiku-inline"' in haiku_trunk)
        check("limerick trunk index uses fallback destination",
              f'href="/limericks.html#{fallback_anchor}"' in limerick_trunk)
        check("aphorism trunk uses singular index label", "## Aphorism index" in aphorism_trunk)
        check("aphorism trunk index uses inline destination",
              'href="/mascots/M-0001.html#compilation-frame-2"' in aphorism_trunk)
        check("independent aphorism staged on trunk fallback",
              "Independent paragraph one." in aphorism_trunk
              and f"{{#{aphorism_fallback_anchor}}}" in aphorism_trunk)
        check("fallback body staged on trunk",
              "A fallback verse must remain," in limerick_trunk
              and "Its stanza breaks not drift or wane." in limerick_trunk)
        check("fallback stanza blank line preserved",
              "wane.  \nThe second beat" in limerick_trunk)
        check("fallback anchor explicit",
              f"{{#{fallback_anchor}}}" in limerick_trunk)

        payload = json.loads(map_path.read_text(encoding="utf-8"))
        entries = {entry["id"]: entry for entry in payload["verses"]}
        check("map uses explicit format", payload["format"] == "filed-verse-publication-map")
        check("map records relation rewrite",
              payload["relation_rewrites"] == [{
                  "source": "posts/POST-0001",
                  "kind": "relates_to",
                  "verse": "haikus/HAI-0001",
                  "target": "mascots/M-0001",
                  "target_path": "mascots/M-0001.html",
                  "verse_destination": "mascots/M-0001.html#test-haiku-inline",
              }])
        check("map inline destination explicit",
              entries["haikus/HAI-0001"]["destination"]
              == "mascots/M-0001.html#test-haiku-inline")
        check("map fallback destination explicit",
              entries["limericks/LIM-0002"]["destination"]
              == f"limericks.html#{fallback_anchor}")
        check("map carries stanza count", entries["haikus/HAI-0001"]["stanza_count"] == 2)
        check("map carries stanza witness groups",
              entries["haikus/HAI-0001"]["stanzas"]
              == [["First cold ledger", "Second line of snow"], ["Third line alone"]])
        check("map inline aphorism destination explicit",
              entries["aphorisms/APH-0001"]["destination"]
              == "mascots/M-0001.html#compilation-frame-2")
        check("map independent aphorism destination explicit",
              entries["aphorisms/APH-0002"]["destination"]
              == f"aphorisms.html#{aphorism_fallback_anchor}")
        check("aphorism paragraphs are stanza witnesses",
              entries["aphorisms/APH-0001"]["stanzas"]
              == [["First compilation paragraph with emphasis."], ["Second compilation paragraph."]]
              and entries["aphorisms/APH-0001"]["stanza_count"] == 2)

        check("nested generic verse label softened in staged host",
              '<p class="verse-copy__label">Haikus</p>' in host and "## Haikus" not in host)
        check("compilation internal label softened without losing visible text",
              '<p class="verse-copy__label" id="contextual-records-2">Contextual Records</p>' in host
              and "## Contextual Records {#contextual-records-2}" not in host)
        check("same-named heading at non-compilation level remains a heading",
              "### Contextual Records {#contextual-records-3}" in host)
        check("generic heading softening counted", summary["generic_headings_softened"] == 2)

        redirects = redirects_path.read_text(encoding="utf-8")
        check("inline canonical legacy redirect present",
              "/haikus/HAI-0001 /mascots/M-0001#test-haiku-inline 301" in redirects)
        check("fallback canonical legacy redirect present",
              f"/limericks/LIM-0002 /limericks#{fallback_anchor} 301" in redirects)
        check("inline aphorism canonical legacy redirect present",
              "/aphorisms/APH-0001 /mascots/M-0001#compilation-frame-2 301" in redirects)
        check("independent aphorism canonical legacy redirect present",
              f"/aphorisms/APH-0002 /aphorisms#{aphorism_fallback_anchor} 301" in redirects)
        check("no per-record static .html redirects",
              "/haikus/HAI-0001.html " not in redirects
              and "/limericks/LIM-0002.html " not in redirects
              and "/aphorisms/APH-0001.html " not in redirects)
        check("trailing-slash normalizers present",
              "/aphorisms/:verse_id/ /aphorisms/:verse_id 301" in redirects
              and "/haikus/:verse_id/ /haikus/:verse_id 301" in redirects
              and "/limericks/:verse_id/ /limericks/:verse_id 301" in redirects)
        check(".html normalizers present",
              "/aphorisms/:verse_id.html /aphorisms/:verse_id 301" in redirects
              and "/haikus/:verse_id.html /haikus/:verse_id 301" in redirects
              and "/limericks/:verse_id.html /limericks/:verse_id 301" in redirects)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def write_ownership_fixture(root):
    for collection in ("epitaphs", "virelais"):
        write(root / f"{collection}.md", f"# {collection.title()}\n")
    write(root / "haikus.md", """---
title: "Haikus"
id: haikus
status: published
---

# Haikus
""")
    write(root / "limericks.md", """---
title: "Limericks"
id: limericks
status: published
---

# Limericks
""")
    write(root / "aphorisms.md", """---
title: "Aphorisms"
id: aphorisms
status: published
---

# Aphorisms
""")
    write(root / "limericks" / "LIM-LLG-08xx-EPS.md", """---
title: "Empathegy Productization Spur"
id: limericks/LIM-0002
parent: limericks
status: archived
---

# Empathegy Productization Spur

Lorelog ownership evidence appears here
with every copied line intact

A second stanza keeps the record honest
and makes the comparison specific
""")
    write(root / "haikus" / "hai-llg-ia-8c-annex.md", """---
title: "Bin 8C Reindexing Annex"
id: haikus/HAI-0090
parent: haikus
status: archived
---

# Bin 8C Reindexing Annex

Annex copies index themselves in silence
the drawer approves the evidence
""")
    lorelog_limerick = """---
title: "Empathegy Productization Spur"
id: lorelog/LLG-0002
parent: lorelog
status: published
---

# Empathegy Productization Spur

### Empathegy Productization Spur

Lorelog ownership evidence appears here
with every copied line intact

A second stanza keeps the record honest
and makes the comparison specific
"""
    mascot_limerick = lorelog_limerick.replace(
        'id: lorelog/LLG-0002', 'id: mascots/M-0229'
    ).replace(
        'title: "Empathegy Productization Spur"', 'title: "Soft Green Sealie"', 1
    ).replace(
        '# Empathegy Productization Spur', '# Soft Green Sealie', 1
    )
    write(root / "lorelog" / "LLG-08xx-EPS.md", lorelog_limerick)
    write(root / "mascots" / "229.soft-green-sealie.md", mascot_limerick)

    lorelog_haiku = """---
title: "Bin 8C Reindexing Annex: Self-Indexing and Containment Practices"
id: lorelog/LLG-0008
parent: lorelog
status: published
---

# Bin 8C Reindexing Annex: Self-Indexing and Containment Practices

### Bin 8C Reindexing Annex

Annex copies index themselves in silence
the drawer approves the evidence
"""
    mascot_haiku = lorelog_haiku.replace(
        'id: lorelog/LLG-0008', 'id: mascots/M-0325'
    ).replace(
        'title: "Bin 8C Reindexing Annex: Self-Indexing and Containment Practices"',
        'title: "Peppy Clerk"',
        1,
    ).replace(
        '# Bin 8C Reindexing Annex: Self-Indexing and Containment Practices',
        '# Peppy Clerk',
        1,
    )
    write(root / "lorelog" / "LLG-IA-8C-ANNEX.md", lorelog_haiku)
    write(root / "mascots" / "325.peppy-clerk.md", mascot_haiku)


def test_untitled_host_copy_uses_trunk_fallback():
    print("== untitled host copy fallback ==")
    tmp = tempfile.mkdtemp(prefix="verse-unanchored-test-")
    try:
        root = fixture_root(tmp)
        host_path = root / "mascots" / "001.test-host.md"
        host_path.write_text(
            host_path.read_text(encoding="utf-8").replace(
                "### Compilation Frame {#compilation-frame-2}\n\n", ""
            ),
            encoding="utf-8",
        )
        map_path = Path(tmp) / "map.json"
        summary = stage_verse_publication(root, map_output=map_path)
        entries = {entry["id"]: entry for entry in json.loads(map_path.read_text())["verses"]}
        fallback_anchor = stable_fallback_anchor("aphorisms/APH-0001")
        check("collection-section heading is not a verse owner anchor",
              entries["aphorisms/APH-0001"]["destination"]
              == f"aphorisms.html#{fallback_anchor}")
        check("unanchored complete copy increases fallback count", summary["fallbacks"] == 3)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_lorelog_derived_duplicate_copy_ownership():
    print("== Lorelog-derived duplicate ownership ==")
    tmp = tempfile.mkdtemp(prefix="verse-owner-test-")
    try:
        root = Path(tmp) / "content"
        write_ownership_fixture(root)
        map_path = Path(tmp) / "map.json"
        summary = stage_verse_publication(root, map_output=map_path)
        entries = {entry["id"]: entry for entry in json.loads(map_path.read_text())["verses"]}
        check("numeric Lorelog host beats mascot duplicate",
              entries["limericks/LIM-0002"]["host_id"] == "lorelog/LLG-0002"
              and entries["limericks/LIM-0002"]["method"] == "lorelog-number")
        check("LLG source naming beats mascot duplicate",
              entries["haikus/HAI-0090"]["host_id"] == "lorelog/LLG-0008"
              and entries["haikus/HAI-0090"]["method"] == "preferred-lorelog")
        check("duplicate ownership fixture has no fallbacks", summary["fallbacks"] == 0)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_trunk_navigation_uses_title_order():
    print("== trunk navigation uses title order ==")
    tmp = tempfile.mkdtemp(prefix="verse-navigation-order-test-")
    try:
        root = Path(tmp) / "content"
        for collection in ("aphorisms", "haikus", "limericks", "epitaphs", "virelais"):
            write(root / f"{collection}.md", f"""---
title: "{collection.title()}"
id: {collection}
status: published
---

# {collection.title()}
""")
        write(root / "limericks" / "lim-zulu.md", """---
title: "Zulu Residue"
id: limericks/LIM-0001
parent: limericks
status: archived
---

# Zulu Residue

Zulu verse line one
Zulu verse line two
""")
        write(root / "limericks" / "lim-alpha.md", """---
title: "Alpha Residue"
id: limericks/LIM-0002
parent: limericks
status: archived
---

# Alpha Residue

Alpha verse line one
Alpha verse line two
""")

        summary = stage_verse_publication(root)
        trunk = (root / "limericks.md").read_text(encoding="utf-8")
        alpha_index = trunk.index('href="/limericks.html#verse-limericks-lim-0002"')
        zulu_index = trunk.index('href="/limericks.html#verse-limericks-lim-0001"')
        alpha_fallback = trunk.index("### Alpha Residue")
        zulu_fallback = trunk.index("### Zulu Residue")
        check("two inverse-ID fixtures fall back", summary["fallbacks"] == 2)
        check("trunk index sorts by title before record ID", alpha_index < zulu_index)
        check("fallback body and TOC order sort by title before record ID", alpha_fallback < zulu_fallback)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_normalization_preserves_stanza_boundaries():
    print("== normalization and slug behavior ==")
    left = normalize_verse_text("One  \nTwo\n\n\nThree’\n")
    right = normalize_verse_text("One\nTwo\n\nThree'\n")
    check("typography and blank-run normalization match", left == right)
    anchored_heading = normalize_verse_text("## Contextual Records {#contextual-records-2}\n\nOne\n")
    plain_heading = normalize_verse_text("## Contextual Records\n\nOne\n")
    check("explicit heading anchors are markup, not comparison text", anchored_heading == plain_heading)
    different = normalize_verse_text("One\nTwo\nThree'\n")
    check("missing stanza break does not match", left != different)
    multiline_markup = normalize_verse_text('She misfiled a harvest as "*tropical  \nContract*"—a filing quite topical')
    multiline_plain = normalize_verse_text('She misfiled a harvest as "tropical  \nContract"—a filing quite topical')
    check("multiline emphasis markup normalizes to its visible text", multiline_markup == multiline_plain)
    unbalanced = normalize_verse_text('"*A file too quiet is a memo*  \nUndelivered,*" he squeaked')
    missing_literal = normalize_verse_text('"*A file too quiet is a memo*  \nUndelivered," he squeaked')
    check("unbalanced visible delimiters are ownership-significant", unbalanced != missing_literal)
    check("Boris drops en dashes in slugs",
          boris_slug("SOMA–COMA Cross-Audit Simulation") == "somacoma-cross-audit-simulation")
    check("Boris keeps underscores in slugs",
          boris_slug("Foo & Bar_Baz Quux’s") == "foo-bar_baz-quuxs")


def test_markup_witness_lines_keep_their_stanzas():
    print("== markup-bearing witness lines ==")
    stanzas = verse_stanzas(
        "<u>Old **404Sy**</u> got **lost** in a *loop*  \n"
        "And blamed it on *mushroom soup*.  \n"
        "A plain line shares the stanza.  \n"
        "\n"
        "**404Sy** once **wandered so deep**  \n"
        "Through **archives** no *crawler would keep*.  \n"
    )
    check("emphasis and inline HTML lines remain witnesses", stanzas == [
        [
            "Old 404Sy got lost in a loop",
            "And blamed it on mushroom soup.",
            "A plain line shares the stanza.",
        ],
        ["404Sy once wandered so deep", "Through archives no crawler would keep."],
    ])

    stanzas = verse_stanzas(
        "Lanternlight audit  \n"
        "mod_access is the only  \n"
        "truth that survives dark  \n"
    )
    check("intraword underscores remain literal witness text",
          stanzas == [["Lanternlight audit", "mod_access is the only", "truth that survives dark"]])

    stanzas = verse_stanzas(
        "**Core counterpart:** [[mascots/M-0086|Curial Archivist]]\n"
        "\n"
        "Blank card receives stamp  \n"
        "Nothing obstructs the silence  \n"
    )
    check("wiki link labels witness the correct separate stanza", stanzas == [
        ["Core counterpart: Curial Archivist"],
        ["Blank card receives stamp", "Nothing obstructs the silence"],
    ])

    stanzas = verse_stanzas("He formatted C:" + "\\\\" + "\n")
    check("escaped backslashes render as one literal backslash",
          stanzas == [["He formatted C:\\"]])

    stanzas = verse_stanzas('She misfiled a harvest as "*tropical  \nContract*"—a filing quite topical  \n')
    check("emphasis may span adjacent rendered verse lines", stanzas == [[
        'She misfiled a harvest as "tropical',
        'Contract"-a filing quite topical',
    ]])

    stanzas = verse_stanzas('2 * 3 * 4 and *valid* and mod_access\n')
    check("plainly literal delimiter characters remain witness text",
          stanzas == [["2 * 3 * 4 and valid and mod_access"]])


def test_witness_exceptions_are_explicit_and_accounted():
    print("== explicit witness exceptions ==")
    groups, exceptions, source_count = verse_witnesses("""First visible line

---

Second visible line
""")
    check("thematic break does not become a text witness", groups == [["First visible line"], ["Second visible line"]])
    check("thematic break exception is precise",
          exceptions == [{
              "line": 3,
              "source": "---",
              "reason": "thematic-break-is-rendered-structure-not-text",
          }])
    check("witnesses plus exceptions account for every source line",
          sum(len(group) for group in groups) + len(exceptions) == source_count == 3)

    groups, exceptions, source_count = verse_witnesses("Before <img src=\"x.png\" alt=\"fallback\"> after\n")
    check("embedded raw HTML is a precise line-witness exception",
          not groups and len(exceptions) == 1
          and exceptions[0]["reason"] == "raw-html-img-not-a-single-line-text-witness"
          and source_count == 1)

    groups, exceptions, source_count = verse_witnesses("<!-- completely invisible -->\n")
    check("markup-only lines are explicit no-visible-text exceptions",
          not groups and len(exceptions) == 1
          and exceptions[0]["reason"] == "no-visible-rendered-text"
          and source_count == 1)


def main():
    test_inline_owner_and_fallback()
    print()
    test_untitled_host_copy_uses_trunk_fallback()
    print()
    test_lorelog_derived_duplicate_copy_ownership()
    print()
    test_trunk_navigation_uses_title_order()
    print()
    test_normalization_preserves_stanza_boundaries()
    print()
    test_markup_witness_lines_keep_their_stanzas()
    print()
    test_witness_exceptions_are_explicit_and_accounted()
    print()
    if FAILURES:
        print("FAILED:")
        for failure in FAILURES:
            print(f"  - {failure}")
        sys.exit(1)
    print("PASS — staged verse publication behavior is pinned.")


if __name__ == "__main__":
    main()
