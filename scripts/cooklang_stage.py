#!/usr/bin/env python3
"""cooklang_stage.py — Stage inline Cooklang panels before Boris renders.

The pinned Boris compiler exposes Cooklang as a whole-tree input mode, not as
an inline Markdown construct. This script is the bounded pre-render seam for
Filed's pilot: it rewrites a *staged copy* of the host Markdown so Boris's
ordinary HTML, rendered-search, and publication-proof pipeline certifies the
panel readers receive.

The canonical recipe remains the inline ```cooklang fence in the source page.
For each explicitly marked block this script writes that fence verbatim to a
one-file scratch tree, invokes the pinned Boris binary with ``--cooklang`` to
obtain (a) the Oliver-backed adapted Markdown and (b) the structured recipe IR
facet, and replaces only the marked source block with presentation Markdown.
It does not parse Cooklang itself and it is not a parallel site build.

Inline authoring form:

    <!-- filed-cooklang
    title: Traditional Fellowship
    id: traditional-fellowship
    preparation: 11 minutes
    yield: 1 fellowship
    -->
    ```cooklang
    Place @unsigned application{1} in @available room{1}.
    ...
    ```

During the pilot exactly one inline recipe is permitted in the staged corpus.
"""

import argparse
import html
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PILOT_RECIPE_COUNT = 1

BLOCK_RE = re.compile(
    r"<!--\s*filed-cooklang\s*\n"
    r"(?P<meta>(?:[ \t]*[A-Za-z][A-Za-z0-9_-]*[ \t]*:[^\n]*\n)+)"
    r"[ \t]*-->[ \t]*\n"
    r"```cooklang[ \t]*\n"
    r"(?P<body>.*?)"
    r"\n```[ \t]*(?=\n|\Z)",
    re.DOTALL,
)

METADATA_KEYS = {"title", "id", "preparation", "yield"}
REQUIRED_METADATA = {"title", "id", "preparation", "yield"}
ID_RE = re.compile(r"\A[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\Z")
ADAPTED_RE = re.compile(
    r"\A## Ingredients\n\n"
    r"(?P<ingredients>.*?)"
    r"\n## Cookware\n\n"
    r"(?P<cookware>.*?)"
    r"\n## Method\n\n"
    r"(?P<method>.*)\Z",
    re.DOTALL,
)
RAG_MARKER_RE = re.compile(r"^<!-- boris-rag-doc: [^\n]*-->\n", re.MULTILINE)


class CooklangStageError(RuntimeError):
    """Raised when an inline recipe cannot be staged safely."""


def parse_metadata(text: str) -> dict:
    """Parse the deliberately tiny key/value metadata grammar in a directive."""
    metadata = {}
    for line_number, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if not stripped:
            continue
        if ":" not in stripped:
            raise CooklangStageError(
                f"filed-cooklang metadata line {line_number} lacks ':'"
            )
        key, value = stripped.split(":", 1)
        key = key.strip()
        value = value.strip()
        if key not in METADATA_KEYS:
            raise CooklangStageError(f"unsupported filed-cooklang metadata key: {key}")
        if key in metadata:
            raise CooklangStageError(f"duplicate filed-cooklang metadata key: {key}")
        if not value:
            raise CooklangStageError(f"empty filed-cooklang metadata value: {key}")
        metadata[key] = value

    missing = sorted(REQUIRED_METADATA - metadata.keys())
    if missing:
        raise CooklangStageError(
            "missing filed-cooklang metadata: " + ", ".join(missing)
        )
    if not ID_RE.match(metadata["id"]):
        raise CooklangStageError(
            "filed-cooklang id must be lowercase ASCII letters, digits, and hyphens"
        )
    return metadata


def extract_blocks(markdown: str) -> list:
    """Return explicitly marked inline Cooklang blocks in one Markdown document."""
    blocks = []
    for match in BLOCK_RE.finditer(markdown):
        blocks.append(
            {
                "start": match.start(),
                "end": match.end(),
                "metadata": parse_metadata(match.group("meta")),
                "body": match.group("body"),
            }
        )
    if not blocks and "<!-- filed-cooklang" in markdown:
        raise CooklangStageError(
            "malformed filed-cooklang block; expected metadata comment followed "
            "by a fenced ```cooklang block"
        )
    return blocks


def workspace_relative(path: Path) -> str:
    """Return path relative to the repository, refusing workspace escapes."""
    resolved = path.resolve()
    try:
        return str(resolved.relative_to(ROOT))
    except ValueError as exc:
        raise CooklangStageError(
            f"Boris scratch path escapes the workspace: {resolved}"
        ) from exc


def run_boris_adapter(boris_bin: str, arguments: list, what: str) -> None:
    command = [boris_bin, *arguments, "--quiet"]
    result = subprocess.run(
        command,
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise CooklangStageError(
            f"Boris Cooklang {what} failed with exit {result.returncode}: {detail}"
        )
    if result.stderr.strip():
        raise CooklangStageError(
            f"Boris Cooklang {what} reported diagnostics: {result.stderr.strip()}"
        )


def extract_rag_markdown(rag_dir: Path) -> str:
    """Extract the single adapted document from Boris's pinned RAG pack shape."""
    packs = sorted(rag_dir.glob("working-*.md"))
    if len(packs) != 1:
        raise CooklangStageError(
            f"expected one Boris RAG working pack, found {len(packs)}"
        )
    text = packs[0].read_text(encoding="utf-8")
    markers = list(RAG_MARKER_RE.finditer(text))
    if len(markers) != 1:
        raise CooklangStageError(
            f"expected one Boris RAG document marker, found {len(markers)}"
        )
    adapted = text[markers[0].end():].strip()
    if not adapted:
        raise CooklangStageError("Boris RAG document marker had no adapted Markdown")
    return adapted + "\n"


def compile_recipe(body: str, recipe_id: str, boris_bin: str, work_root: Path) -> tuple:
    """Compile one canonical fence with Boris and return (recipe IR, Markdown)."""
    work_root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="inline-", dir=work_root) as temp_name:
        temp = Path(temp_name)
        content_dir = temp / "content"
        content_dir.mkdir()
        source = content_dir / f"{recipe_id}.cook"
        source.write_text(body + "\n", encoding="utf-8")

        ir_dir = temp / "ir"
        rag_dir = temp / "rag"
        input_arg = workspace_relative(content_dir)
        ir_arg = workspace_relative(ir_dir)
        rag_arg = workspace_relative(rag_dir)

        run_boris_adapter(
            boris_bin,
            ["--cooklang", "--input", input_arg, "--out", ir_arg],
            "IR extraction",
        )
        run_boris_adapter(
            boris_bin,
            ["--cooklang", "--input", input_arg, "--rag-dir", rag_arg],
            "Markdown adaptation",
        )

        graph_path = ir_dir / "graph.json"
        if not graph_path.is_file():
            raise CooklangStageError("Boris Cooklang IR extraction did not emit graph.json")
        graph = json.loads(graph_path.read_text(encoding="utf-8"))
        nodes = graph.get("nodes")
        if not isinstance(nodes, list) or len(nodes) != 1:
            raise CooklangStageError("Boris Cooklang scratch graph did not contain one node")
        recipe = nodes[0].get("recipe")
        if not isinstance(recipe, dict):
            raise CooklangStageError("Boris Cooklang scratch node lacks a recipe facet")
        return recipe, extract_rag_markdown(rag_dir)


def split_adapted_markdown(markdown: str) -> dict:
    """Split Boris's fixed adapted document shape without parsing Cooklang."""
    match = ADAPTED_RE.match(markdown)
    if not match:
        raise CooklangStageError(
            "Boris adapted Markdown did not have the fixed Ingredients/Cookware/Method shape"
        )
    groups = {name: match.group(name).strip() for name in ("ingredients", "cookware", "method")}
    if not all(groups.values()):
        raise CooklangStageError("Boris adapted Markdown had an empty required group")
    for name in ("ingredients", "cookware"):
        if not any(line.startswith("- ") for line in groups[name].splitlines()):
            raise CooklangStageError(f"Boris adapted {name} group is not a list")
    if not re.search(r"^\d+\. ", groups["method"], re.MULTILINE):
        raise CooklangStageError("Boris adapted Method group is not an ordered list")
    return groups


def resting_time_from_recipe(recipe: dict) -> str:
    """Derive the display resting time from the single structured Boris timer."""
    ingredients = recipe.get("ingredients")
    cookware = recipe.get("cookware")
    timers = recipe.get("timers")
    if not isinstance(ingredients, list) or not ingredients:
        raise CooklangStageError("recipe IR has no ingredients")
    if not isinstance(cookware, list) or not cookware:
        raise CooklangStageError("recipe IR has no cookware")
    if not isinstance(timers, list) or len(timers) != 1:
        raise CooklangStageError(
            "the inline pilot requires exactly one structured recipe timer"
        )
    quantity = timers[0].get("quantity", {})
    amount = quantity.get("amount", "")
    unit = quantity.get("unit", "")
    if not amount or not unit:
        raise CooklangStageError("recipe IR timer lacks an amount or unit")
    return f"{amount} {unit}"


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def render_quantity_list(items: list, kind: str) -> str:
    """Render Boris's structured recipe quantities as one Markdown list."""
    lines = []
    for index, item in enumerate(items, start=1):
        if not isinstance(item, dict) or not isinstance(item.get("name"), str) or not item["name"]:
            raise CooklangStageError(f"recipe IR {kind} item {index} lacks a name")
        quantity = item.get("quantity", {})
        if not isinstance(quantity, dict):
            raise CooklangStageError(f"recipe IR {kind} item {index} has invalid quantity")
        amount = str(quantity.get("amount", "")).strip()
        unit = str(quantity.get("unit", "")).strip()
        prefix = " ".join(part for part in (amount, unit) if part)
        lines.append(f"- {prefix + ' ' if prefix else ''}{item['name']}")
    return "\n".join(lines)


def render_panel(metadata: dict, resting_time: str, recipe: dict, adapted_markdown: str) -> str:
    """Render presentation Markdown/HTML around Boris's recipe outputs."""
    groups = split_adapted_markdown(adapted_markdown)
    ingredients = render_quantity_list(recipe.get("ingredients", []), "ingredient")
    equipment = render_quantity_list(recipe.get("cookware", []), "equipment")
    recipe_id = esc(metadata["id"])
    title = esc(metadata["title"])
    preparation = esc(metadata["preparation"])
    yield_value = esc(metadata["yield"])
    resting = esc(resting_time)

    return f'''<section class="recipe-panel" aria-labelledby="{recipe_id}">

<h2 id="{recipe_id}">{title}</h2>

<dl class="recipe-panel__meta">
  <div><dt>Preparation:</dt><dd>{preparation}</dd></div>
  <div><dt>Resting time:</dt><dd><span class="recipe-panel__timer" data-duration="{resting}">{resting}</span></dd></div>
  <div><dt>Yield:</dt><dd>{yield_value}</dd></div>
</dl>

<div class="recipe-panel__group" role="group" aria-label="Ingredients">

<p class="recipe-panel__label">Ingredients</p>

{ingredients}

</div>

<div class="recipe-panel__group" role="group" aria-label="Equipment">

<p class="recipe-panel__label">Equipment</p>

{equipment}

</div>

<div class="recipe-panel__group" role="group" aria-label="Method">

<p class="recipe-panel__label">Method</p>

{groups["method"]}

</div>

</section>
'''


def transform_markdown(markdown: str, *, boris_bin: str, work_root: Path) -> tuple:
    """Replace marked inline recipe blocks in one staged Markdown document."""
    blocks = extract_blocks(markdown)
    if not blocks:
        return markdown, {"changed": False, "recipes": 0}
    if len(blocks) > 1:
        raise CooklangStageError("only one filed-cooklang block is permitted per page")

    block = blocks[0]
    metadata = block["metadata"]
    recipe, adapted = compile_recipe(
        block["body"], metadata["id"], boris_bin, work_root
    )
    panel = render_panel(metadata, resting_time_from_recipe(recipe), recipe, adapted)
    transformed = markdown[: block["start"]] + panel + markdown[block["end"]:]
    return transformed, {"changed": transformed != markdown, "recipes": 1}


def transform_file(path: Path, *, boris_bin: str, work_root: Path) -> dict:
    original = path.read_text(encoding="utf-8")
    transformed, stats = transform_markdown(
        original, boris_bin=boris_bin, work_root=work_root
    )
    if stats["changed"] and transformed != original:
        path.write_text(transformed, encoding="utf-8")
    return stats


def find_blocks(root: Path) -> list:
    """Inventory marked blocks before rewriting anything."""
    found = []
    for path in sorted(root.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        blocks = extract_blocks(text)
        for block in blocks:
            found.append((path, block))
    return found


def process_directory(
    root: Path,
    *,
    boris_bin: str,
    work_root: Path | None = None,
    expected_count: int = PILOT_RECIPE_COUNT,
) -> dict:
    """Stage the bounded pilot in a copied content tree."""
    root = root.resolve()
    if work_root is None:
        work_root = root.parent / ".cooklang-work"
    else:
        work_root = work_root.resolve()

    found = find_blocks(root)
    if len(found) != expected_count:
        raise CooklangStageError(
            f"inline Cooklang pilot expects exactly {expected_count} marked "
            f"recipe block(s), found {len(found)}"
        )

    summary = {"files": 0, "changed": 0, "recipes": 0}
    for path, _block in found:
        summary["files"] += 1
        stats = transform_file(path, boris_bin=boris_bin, work_root=work_root)
        if stats["changed"]:
            summary["changed"] += 1
        summary["recipes"] += stats["recipes"]
    return summary


def main(argv: list | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Stage explicitly marked inline Cooklang recipes into a copied Markdown tree."
    )
    parser.add_argument("root", type=Path, help="staged content tree to rewrite in place")
    parser.add_argument(
        "--boris-bin",
        default=os.environ.get("BORIS_BIN", "./bin/boris"),
        help="Boris binary used only as the pinned Cooklang adapter",
    )
    parser.add_argument(
        "--work-root",
        type=Path,
        default=None,
        help="workspace-local scratch parent (default: beside the staged tree)",
    )
    args = parser.parse_args(argv)

    boris = Path(args.boris_bin)
    if not boris.is_absolute():
        boris = ROOT / boris
    if not boris.is_file() or not os.access(boris, os.X_OK):
        print(f"cooklang_stage: Boris binary is not executable: {boris}", file=sys.stderr)
        return 2

    try:
        summary = process_directory(
            args.root,
            boris_bin=str(boris),
            work_root=args.work_root,
        )
    except (CooklangStageError, OSError, json.JSONDecodeError) as error:
        print(f"cooklang_stage: {error}", file=sys.stderr)
        return 1

    print(
        "cooklang_stage: staged "
        f"{summary['recipes']} inline recipe(s) across {summary['changed']} file(s)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
