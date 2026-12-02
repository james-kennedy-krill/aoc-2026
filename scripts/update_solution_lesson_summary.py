#!/usr/bin/env python3
"""Append or update a lesson summary section in a solutions notebook."""

from __future__ import annotations

import argparse
import json
import sys
import uuid
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Append or update a lesson summary markdown cell in solutions/dayN.ipynb."
        )
    )
    parser.add_argument("--day", type=int, required=True, help="Advent of Code day (1-25).")
    parser.add_argument(
        "--markdown-file",
        type=Path,
        help="Path to a markdown file containing the summary content.",
    )
    parser.add_argument(
        "--stdin",
        action="store_true",
        help="Read summary markdown from standard input.",
    )
    parser.add_argument(
        "--notebook",
        type=Path,
        help="Override notebook path (defaults to solutions/dayN.ipynb).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would change without writing the notebook.",
    )
    args = parser.parse_args()

    if not 1 <= args.day <= 25:
        parser.error("--day must be in range 1..25")

    if bool(args.markdown_file) == bool(args.stdin):
        parser.error("Provide exactly one of --markdown-file or --stdin")

    return args


def read_markdown(args: argparse.Namespace) -> str:
    if args.markdown_file:
        content = args.markdown_file.read_text(encoding="utf-8")
    else:
        content = sys.stdin.read()
    content = content.strip()
    if not content:
        raise ValueError("Summary markdown is empty.")
    return content


def to_source_lines(markdown: str) -> list[str]:
    if not markdown.endswith("\n"):
        markdown += "\n"
    return markdown.splitlines(keepends=True)


def build_summary_cell(day: int, markdown: str) -> dict[str, object]:
    start_marker = f"<!-- AOC_LESSON_SUMMARY_DAY_{day}_START -->"
    end_marker = f"<!-- AOC_LESSON_SUMMARY_DAY_{day}_END -->"
    wrapped = f"{start_marker}\n\n{markdown.strip()}\n\n{end_marker}\n"
    return {
        "cell_type": "markdown",
        "id": uuid.uuid4().hex[:8],
        "metadata": {},
        "source": to_source_lines(wrapped),
    }


def find_existing_summary_indices(cells: list[dict[str, object]], day: int) -> list[int]:
    start_marker = f"<!-- AOC_LESSON_SUMMARY_DAY_{day}_START -->"
    end_marker = f"<!-- AOC_LESSON_SUMMARY_DAY_{day}_END -->"
    matches: list[int] = []
    for index, cell in enumerate(cells):
        if cell.get("cell_type") != "markdown":
            continue
        source = "".join(cell.get("source", []))
        if start_marker in source and end_marker in source:
            matches.append(index)
    return matches


def main() -> int:
    args = parse_args()
    repo_root = Path(__file__).resolve().parents[1]
    notebook_path = args.notebook or (repo_root / "solutions" / f"day{args.day}.ipynb")

    if not notebook_path.exists():
        print(f"Error: Notebook not found: {notebook_path}", file=sys.stderr)
        return 1

    try:
        markdown = read_markdown(args)
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    try:
        notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Error: Failed to read notebook: {exc}", file=sys.stderr)
        return 1

    cells = notebook.get("cells")
    if not isinstance(cells, list):
        print("Error: Notebook is missing a valid cells list.", file=sys.stderr)
        return 1

    summary_cell = build_summary_cell(args.day, markdown)
    existing_indices = find_existing_summary_indices(cells, args.day)
    action: str

    if existing_indices:
        primary_index = existing_indices[-1]
        cells[primary_index] = summary_cell
        for stale_index in reversed(existing_indices[:-1]):
            del cells[stale_index]
        action = "Updated existing lesson summary cell"
    else:
        cells.append(summary_cell)
        action = "Appended new lesson summary cell"

    if args.dry_run:
        print(f"[dry-run] {action}: {notebook_path}")
        return 0

    try:
        notebook_path.write_text(
            json.dumps(notebook, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
    except OSError as exc:
        print(f"Error: Failed to write notebook: {exc}", file=sys.stderr)
        return 1

    print(f"{action}: {notebook_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
