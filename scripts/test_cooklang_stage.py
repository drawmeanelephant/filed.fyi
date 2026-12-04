#!/usr/bin/env python3
"""test_cooklang_stage.py — Regression tests for inline Cooklang staging.

The transform under test is deliberately narrow: an explicitly marked inline
fence remains the canonical recipe source; pinned Boris is the only Cooklang
parser; the staged host page carries one search section with visible group
labels rather than ingredient/equipment/method headings.

Usage:
    python3 scripts/test_cooklang_stage.py
"""

import os
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import cooklang_stage  # noqa: E402

FAILURES = []

COOKLANG_BODY = """Place @unsigned application{1} in @available room{1}.

Fold in @proposed fellowship name{1}. Avoid adding purpose.

Have the last person to leave sign using a #pen.

File the application in the #filing tray{} and leave it with an #unattended calendar{} for ~{90%days}.

Check for @objections{0}. Remove the certificate. Do not convene.

> Keeps indefinitely under ordinary administrative conditions. No refrigeration or membership activity required."""

SOURCE = f"""Before.

<!-- filed-cooklang
title: Traditional Fellowship
id: traditional-fellowship
preparation: 11 minutes
yield: 1 fellowship
-->
```cooklang
{COOKLANG_BODY}
```

After.
"""

ADAPTED = """## Ingredients

- unsigned application — 1
- available room — 1
- proposed fellowship name — 1
- objections — 0

## Cookware

- pen
- filing tray
- unattended calendar

## Method

1. Place unsigned application in available room.

2. Fold in proposed fellowship name. Avoid adding purpose.

3. Have the last person to leave sign using a pen.

4. File the application in the filing tray and leave it with an unattended calendar for 90 days.

5. Check for objections. Remove the certificate. Do not convene.

> Keeps indefinitely under ordinary administrative conditions. No refrigeration or membership activity required.
"""

RECIPE = {
    "ingredients": [
        {"name": "unsigned application", "quantity": {"amount": "1", "unit": ""}},
        {"name": "available room", "quantity": {"amount": "1", "unit": ""}},
        {"name": "proposed fellowship name", "quantity": {"amount": "1", "unit": ""}},
        {"name": "objections", "quantity": {"amount": "0", "unit": ""}},
    ],
    "cookware": [
        {"name": "pen", "quantity": {"amount": "", "unit": ""}},
        {"name": "filing tray", "quantity": {"amount": "", "unit": ""}},
        {"name": "unattended calendar", "quantity": {"amount": "", "unit": ""}},
    ],
    "timers": [{"name": "", "quantity": {"amount": "90", "unit": "days"}}],
}


def check(label, condition):
    if condition:
        print(f"  ok  {label}")
    else:
        FAILURES.append(label)
        print(f"  !!  {label}")


def fake_compile(body, recipe_id, boris_bin, work_root):
    check("canonical body reaches compiler adapter verbatim", body == COOKLANG_BODY)
    check("recipe id reaches compiler adapter", recipe_id == "traditional-fellowship")
    return RECIPE, ADAPTED


def test_extract_blocks():
    print("== directive extraction ==")
    blocks = cooklang_stage.extract_blocks(SOURCE)
    check("one marked block found", len(blocks) == 1)
    check(
        "metadata parsed",
        blocks[0]["metadata"] == {
            "title": "Traditional Fellowship",
            "id": "traditional-fellowship",
            "preparation": "11 minutes",
            "yield": "1 fellowship",
        },
    )
    check("Cooklang body preserved exactly", blocks[0]["body"] == COOKLANG_BODY)
    check("unmarked text has no blocks", cooklang_stage.extract_blocks("plain\n") == [])

    try:
        cooklang_stage.extract_blocks("<!-- filed-cooklang\nTITLE: broken\n-->\n")
        check("malformed directive rejected", False)
    except cooklang_stage.CooklangStageError:
        check("malformed directive rejected", True)

    try:
        cooklang_stage.extract_blocks(SOURCE.replace("preparation:", "scaling:"))
        check("interactive scaling metadata rejected", False)
    except cooklang_stage.CooklangStageError:
        check("interactive scaling metadata rejected", True)
    print()


def test_render_panel():
    print("== panel rendering ==")
    metadata = cooklang_stage.extract_blocks(SOURCE)[0]["metadata"]
    panel = cooklang_stage.render_panel(metadata, "90 days", RECIPE, ADAPTED)
    check("stable heading and explicit id", '<h2 id="traditional-fellowship">Traditional Fellowship</h2>' in panel)
    check("preparation metadata shown", "<dt>Preparation:</dt><dd>11 minutes</dd>" in panel)
    check("resting timer metadata shown", "<dt>Resting time:</dt><dd><span class=\"recipe-panel__timer\" data-duration=\"90 days\">90 days</span>" in panel)
    check("yield shown", "<dt>Yield:</dt><dd>1 fellowship</dd>" in panel)
    check("ingredients list carried from Boris IR", "- 1 unsigned application" in panel)
    check("zero objections displayed exactly", "- 0 objections" in panel)
    check("all equipment present", all(item in panel for item in ("- pen", "- filing tray", "- unattended calendar")))
    check("ordered method present", "1. Place unsigned application" in panel and "5. Check for objections" in panel)
    check("exact storage note present", "> Keeps indefinitely under ordinary administrative conditions. No refrigeration or membership activity required." in panel)
    check("group labels are not headings", "<h3>Ingredients</h3>" not in panel and "<h3>Method</h3>" not in panel)
    check("accessible group labels present", panel.count('role="group" aria-label=') == 3)
    print()


def test_transform_markdown():
    print("== staged host transform ==")
    original_compile = cooklang_stage.compile_recipe
    cooklang_stage.compile_recipe = fake_compile
    try:
        transformed, stats = cooklang_stage.transform_markdown(
            SOURCE,
            boris_bin="unused",
            work_root=Path("unused"),
        )
    finally:
        cooklang_stage.compile_recipe = original_compile

    check("one recipe transformed", stats["recipes"] == 1 and stats["changed"] is True)
    check("source directive removed", "filed-cooklang" not in transformed)
    check("canonical fence removed from staged copy", "```cooklang" not in transformed)
    check("panel inserted", '<section class="recipe-panel"' in transformed)
    check("surrounding host text preserved", transformed.startswith("Before.\n\n") and transformed.endswith("\n\nAfter.\n"))
    check("single recipe heading", transformed.count("<h2 id=\"traditional-fellowship\">") == 1)
    print()


def test_process_directory_count():
    print("== directory pilot bounds ==")
    original_compile = cooklang_stage.compile_recipe
    cooklang_stage.compile_recipe = fake_compile
    tmpdir = Path(tempfile.mkdtemp(prefix="cooklang-stage-test-"))
    try:
        (tmpdir / "reference").mkdir(parents=True)
        target = tmpdir / "reference" / "fref-0945-44fel.md"
        extra = tmpdir / "reference" / "extra.md"
        target.write_text(SOURCE, encoding="utf-8")
        extra.write_text(SOURCE, encoding="utf-8")

        summary = cooklang_stage.process_directory(
            tmpdir, boris_bin="unused", work_root=tmpdir / "work"
        )
        check("multiple host pages staged", summary["changed"] == 2 and summary["recipes"] == 2)
        check("second host contains panel", '<section class="recipe-panel"' in extra.read_text(encoding="utf-8"))
        staged = target.read_text(encoding="utf-8")
        check("directory processor rewrites both files", summary["changed"] == 2 and summary["recipes"] == 2)
        check("directory output contains panel", '<section class="recipe-panel"' in staged)
    finally:
        cooklang_stage.compile_recipe = original_compile
        shutil.rmtree(tmpdir, ignore_errors=True)
    print()


def test_real_boris_adapter_when_available():
    print("== pinned Boris adapter smoke ==")
    boris = Path(ROOT) / "bin" / "boris"
    if not boris.is_file() or not os.access(boris, os.X_OK):
        print("  skip  bin/boris is not provisioned")
        print()
        return
    work = Path(ROOT) / ".freebuff" / "cooklang-stage-test"
    recipe, adapted = cooklang_stage.compile_recipe(
        COOKLANG_BODY,
        "traditional-fellowship",
        str(boris),
        work,
    )
    check("Boris IR extracts four ingredients", len(recipe.get("ingredients", [])) == 4)
    check("Boris IR extracts zero objections", recipe["ingredients"][3]["quantity"]["amount"] == "0")
    check("Boris IR extracts three equipment items", len(recipe.get("cookware", [])) == 3)
    check("Boris IR extracts ninety-day timer", recipe["timers"][0]["quantity"] == {"amount": "90", "unit": "days"})
    check("Boris adapted method keeps Do not convene", "Do not convene." in adapted)
    apostrophe, adapted_apostrophe = cooklang_stage.compile_recipe(
        "Add @caterer's unpaid invoice{1}.", "apostrophe", str(boris), work
    )
    check("apostrophe ingredient retains its name and quantity",
          apostrophe["ingredients"][0]["name"] == "caterer's unpaid invoice"
          and apostrophe["ingredients"][0]["quantity"]["amount"] == "1")
    check("apostrophe method omits raw quantity syntax", "invoice{1}" not in adapted_apostrophe
          and "invoice\\{1\\}" not in adapted_apostrophe)
    print()


def main():
    test_extract_blocks()
    test_render_panel()
    test_transform_markdown()
    test_process_directory_count()
    test_real_boris_adapter_when_available()

    if FAILURES:
        print("FAILED:")
        for failure in FAILURES:
            print(f"  - {failure}")
        sys.exit(1)
    print("PASS — inline Cooklang staging uses Boris adaptation and supports multiple host panels.")


if __name__ == "__main__":
    main()
