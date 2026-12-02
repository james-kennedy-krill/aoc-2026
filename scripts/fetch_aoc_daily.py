#!/usr/bin/env python3
"""Fetch Advent of Code day metadata and personal input using session auth."""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo


NY_TZ = ZoneInfo("America/New_York")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Fetch Advent of Code day page and personal input, write summary markdown, "
            "private story snapshot, and local input file."
        )
    )
    parser.add_argument("--year", type=int, default=2026, help="Advent of Code year.")
    parser.add_argument("--day", type=int, help="Specific day to fetch (1-25).")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Fetch and parse, but do not write files.",
    )
    parser.add_argument(
        "--refresh-notebook",
        action="store_true",
        help="Overwrite originals/dayN.ipynb if it already exists.",
    )
    return parser.parse_args()


def resolve_day(day_arg: int | None, year: int) -> int:
    if day_arg is not None:
        if not 1 <= day_arg <= 25:
            raise ValueError("--day must be in range 1..25")
        return day_arg

    now = dt.datetime.now(NY_TZ)
    if now.year != year or now.month != 12 or not 1 <= now.day <= 25:
        raise ValueError(
            f"Outside Advent of Code window for {year}; pass --day explicitly."
        )
    return now.day


def load_session_token(repo_root: Path) -> str:
    token = os.environ.get("AOC_SESSION", "").strip()
    if not token:
        session_file = repo_root / ".aoc_session"
        if session_file.exists():
            token = session_file.read_text(encoding="utf-8").strip()
    if not token:
        raise RuntimeError(
            "Missing AoC session token. Set AOC_SESSION or create .aoc_session from .aoc_session.example."
        )

    if token.startswith("session="):
        token = token.split("=", 1)[1].strip()
    if not token:
        raise RuntimeError("AoC session token is empty.")
    return token


def fetch_url(url: str, token: str) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "Cookie": f"session={token}",
            "User-Agent": "github.com/james-kennedy-krill/aoc-2026 setup script",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(
            f"HTTP {exc.code} while fetching {url}. "
            "Your session may be missing/expired."
        ) from RuntimeError(body)
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Network error while fetching {url}: {exc}") from exc


def parse_title(page_html: str, day: int) -> str:
    match = re.search(r"<h2>--- Day \d+: (.*?) ---</h2>", page_html, flags=re.S)
    if not match:
        return f"Day {day}"
    return html.unescape(strip_tags(match.group(1))).strip()


def strip_tags(raw_html: str) -> str:
    text = re.sub(r"<[^>]+>", "", raw_html)
    return html.unescape(text)


def parse_articles(page_html: str) -> list[str]:
    matches = re.findall(r'<article class="day-desc">(.*?)</article>', page_html, flags=re.S)
    return [m.strip() for m in matches]


def extract_paragraphs(article_html: str) -> list[str]:
    paras = re.findall(r"<p>(.*?)</p>", article_html, flags=re.S)
    return [normalize_whitespace(strip_tags(p)) for p in paras if strip_tags(p).strip()]


def extract_first_code_block(article_html: str) -> str:
    match = re.search(r"<pre><code>(.*?)</code></pre>", article_html, flags=re.S)
    if not match:
        return ""
    block = html.unescape(match.group(1))
    return block.replace("\r\n", "\n").replace("\r", "\n").strip("\n")


def extract_program_of_inline_code(article_html: str) -> str:
    match = re.search(
        r"program of\s*<code>([^<\n]+)</code>",
        article_html,
        flags=re.I,
    )
    if not match:
        return ""
    token = html.unescape(match.group(1)).strip()
    if token and all(not ch.isspace() for ch in token):
        return token
    return ""


def extract_sample_input(article_html: str) -> str:
    inline_program = extract_program_of_inline_code(article_html)
    if inline_program:
        return inline_program
    return extract_first_code_block(article_html)


def normalize_whitespace(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def parse_first_summary(article_html: str) -> str:
    paragraphs = extract_paragraphs(article_html)
    if not paragraphs:
        return "Solve today's puzzle with incremental Python steps."
    return paragraphs[0]


def extract_goal_question(article_html: str) -> str:
    paragraphs = extract_paragraphs(article_html)
    for paragraph in reversed(paragraphs):
        if "?" in paragraph:
            sentences = re.findall(r"[^.?!]*[.?!]", paragraph)
            questions = [normalize_whitespace(s) for s in sentences if s.strip().endswith("?")]
            if questions:
                return questions[-1]
            return normalize_whitespace(paragraph)
    return ""


def question_to_goal_sentence(question: str) -> str:
    q = question.strip()
    if not q:
        return "solve Part One."

    q_lower = q.lower()
    if q_lower.startswith("what do you get if "):
        tail = q[len("What do you get if ") :].rstrip("?").strip()
        if tail.lower().startswith("you "):
            tail = tail[4:]
        return f"determine {tail}."
    if q_lower.startswith("what is "):
        tail = q[len("What is ") :].rstrip("?").strip()
        return f"find {tail}."
    if q.endswith("?"):
        return f"answer this question: {q}"
    return "solve Part One."


def build_intro_summary(article_html: str) -> str:
    story_summary = parse_first_summary(article_html)
    goal_sentence = question_to_goal_sentence(extract_goal_question(article_html))
    return f"{story_summary} Your task is to {goal_sentence}"


def build_notebook(day: int, title: str, intro_summary: str, sample_input: str, year: int) -> dict:
    story_url = f"https://adventofcode.com/{year}/day/{day}"
    sample_value = sample_input.strip("\n")
    if not sample_value:
        sample_value = "1\n2\n3"

    return {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    f"# Advent of Code {year} - Day {day}: {title}\n",
                    "\n",
                    f"{intro_summary}\n",
                    "\n",
                    f"[Read full story]({story_url})",
                ],
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## Step 1: Load the input\n",
                    "\n",
                    "Use the built-in sample first, then switch to your personal input.\n",
                    "\n",
                    "- `SAMPLE_INPUT` is included below for quick testing.\n",
                    "- `PERSONAL_INPUT` lets you paste your own input directly into the notebook.\n",
                    "- If `PERSONAL_INPUT` is empty, the notebook can read `../resources/day"
                    f"{day}.input.txt` (local and gitignored).\n",
                    "\n",
                    "Parse `raw` into the structure that matches today's puzzle.",
                ],
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    f'SAMPLE_INPUT = """{sample_value}"""\n',
                    "\n",
                    'PERSONAL_INPUT = """"""  # Optional: paste your private puzzle input here.\n',
                    "USE_SAMPLE = False\n",
                    "\n",
                    "if USE_SAMPLE:\n",
                    "    raw = SAMPLE_INPUT\n",
                    "elif PERSONAL_INPUT.strip():\n",
                    "    raw = PERSONAL_INPUT\n",
                    "else:\n",
                    f'    with open("../resources/day{day}.input.txt", "r") as file:\n',
                    "        raw = file.read()\n",
                    "\n",
                    "# TODO: Parse raw text for today's puzzle format.\n",
                    "# Hint: start with splitlines(), then transform each line as needed.\n",
                    "\n",
                    "data = []\n",
                    "\n",
                    "# Write your code here.\n",
                    "\n",
                    'print(f"Loaded {len(data)} entries")',
                ],
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## Step 2: Explore the core pattern\n",
                    "\n",
                    "Start with a small helper computation that matches Part One's core task.",
                ],
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# TODO: Build intermediate values from data.\n",
                    "# Example: counts, windows, groups, paths, etc.\n",
                    "\n",
                    "# print(...)",
                ],
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## Step 3: Part One target\n",
                    "\n",
                    "Implement Part One logic using your parsed data.",
                ],
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# TODO: Solve Part One.\n",
                    "\n",
                    "part_one_intermediate = None\n",
                    "part_one_answer = None\n",
                    "\n",
                    "# Write your code here.\n",
                    "\n",
                    "print(part_one_intermediate)\n",
                    "print(part_one_answer)",
                ],
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## Part Two\n",
                    "\n",
                    "Part Two unlocks after Part One is solved. Add/update this section when available.\n",
                    "\n",
                    f"Prompt reference: [Part Two in story]({story_url}).",
                ],
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# TODO: Solve Part Two (when unlocked).\n",
                    "\n",
                    "part_two_intermediate = None\n",
                    "part_two_answer = None\n",
                    "\n",
                    "# Write your code here.\n",
                    "\n",
                    "print(part_two_intermediate)\n",
                    "print(part_two_answer)",
                ],
            },
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python", "version": "3"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def ensure_day_notebook(
    repo_root: Path,
    day: int,
    title: str,
    intro_summary: str,
    sample_input: str,
    year: int,
    dry_run: bool,
    refresh_notebook: bool,
) -> None:
    originals_notebook = repo_root / "originals" / f"day{day}.ipynb"
    solutions_notebook = repo_root / "solutions" / f"day{day}.ipynb"

    existed_before = originals_notebook.exists()
    if existed_before and not refresh_notebook:
        print(f"Notebook already exists, leaving unchanged: {originals_notebook.relative_to(repo_root)}")
    else:
        notebook = build_notebook(
            day=day,
            title=title,
            intro_summary=intro_summary,
            sample_input=sample_input,
            year=year,
        )
        if dry_run:
            action = "overwrite" if originals_notebook.exists() else "write"
            print(f"[dry-run] Would {action}: {originals_notebook}")
        else:
            originals_notebook.parent.mkdir(parents=True, exist_ok=True)
            originals_notebook.write_text(json.dumps(notebook, indent=2) + "\n", encoding="utf-8")
            verb = "Updated" if existed_before else "Wrote"
            print(f"{verb} {originals_notebook.relative_to(repo_root)}")

    if dry_run:
        print(f"[dry-run] Would sync notebook to: {solutions_notebook}")
        return

    solutions_notebook.parent.mkdir(parents=True, exist_ok=True)
    if solutions_notebook.exists():
        print(f"Notebook already exists, leaving unchanged: {solutions_notebook.relative_to(repo_root)}")
    else:
        source = originals_notebook
        if not source.exists():
            raise RuntimeError(f"Cannot sync notebook; source missing: {source}")
        solutions_notebook.write_bytes(source.read_bytes())
        print(f"Copied {source.relative_to(repo_root)} -> {solutions_notebook.relative_to(repo_root)}")


def write_files(
    repo_root: Path,
    year: int,
    day: int,
    title: str,
    parts_count: int,
    story_text: str,
    input_text: str,
    dry_run: bool,
) -> None:
    day_md = repo_root / "resources" / f"day{day}.md"
    input_txt = repo_root / "resources" / f"day{day}.input.txt"
    private_story = repo_root / ".private" / f"day{day}.story.txt"
    story_url = f"https://adventofcode.com/{year}/day/{day}"

    summary_md = (
        f"# Day {day} Summary: {title}\n\n"
        f"Today's puzzle is **{title}**.\n\n"
        f"- Parts available when fetched: {parts_count}\n"
        "\n"
        f"Official puzzle page: <{story_url}>\n\n"
        f"Local full-story snapshot (untracked): `../.private/day{day}.story.txt`\n"
    )

    if dry_run:
        print("[dry-run] Would write:")
        print(f"  - {day_md}")
        print(f"  - {input_txt}")
        print(f"  - {private_story}")
        return

    day_md.parent.mkdir(parents=True, exist_ok=True)
    input_txt.parent.mkdir(parents=True, exist_ok=True)
    private_story.parent.mkdir(parents=True, exist_ok=True)

    day_md.write_text(summary_md, encoding="utf-8")
    private_story.write_text(story_text, encoding="utf-8")
    input_txt.write_text(input_text.rstrip("\n") + "\n", encoding="utf-8")

    print(f"Wrote {day_md.relative_to(repo_root)}")
    print(f"Wrote {private_story.relative_to(repo_root)}")
    print(f"Wrote {input_txt.relative_to(repo_root)}")


def build_story_snapshot(day: int, title: str, articles: list[str]) -> str:
    lines: list[str] = [f"Day {day}: {title}", ""]
    for index, article in enumerate(articles, start=1):
        lines.append(f"--- Part {index} ---")
        for paragraph in extract_paragraphs(article):
            lines.append(paragraph)
            lines.append("")
    return "\n".join(lines).strip() + "\n"


def main() -> int:
    args = parse_args()
    repo_root = Path(__file__).resolve().parents[1]

    try:
        day = resolve_day(args.day, args.year)
        token = load_session_token(repo_root)
        story_url = f"https://adventofcode.com/{args.year}/day/{day}"
        input_url = f"https://adventofcode.com/{args.year}/day/{day}/input"

        page_html = fetch_url(story_url, token)
        input_text = fetch_url(input_url, token)
        if "Please log in to get your puzzle input." in input_text:
            raise RuntimeError("Session auth failed while fetching puzzle input.")

        title = parse_title(page_html, day)
        articles = parse_articles(page_html)
        if not articles:
            raise RuntimeError("Could not parse puzzle content from day page.")

        sample_block = extract_sample_input(articles[0])
        intro_summary = build_intro_summary(articles[0])
        story_snapshot = build_story_snapshot(day, title, articles)
        write_files(
            repo_root=repo_root,
            year=args.year,
            day=day,
            title=title,
            parts_count=len(articles),
            story_text=story_snapshot,
            input_text=input_text,
            dry_run=args.dry_run,
        )

        if sample_block:
            sample_file = repo_root / ".private" / f"day{day}.sample_input.txt"
            if not args.dry_run:
                sample_file.parent.mkdir(parents=True, exist_ok=True)
                sample_file.write_text(sample_block + "\n", encoding="utf-8")
                print(f"Wrote {sample_file.relative_to(repo_root)}")
            else:
                print(f"[dry-run] Would write: {sample_file}")

        ensure_day_notebook(
            repo_root=repo_root,
            day=day,
            title=title,
            intro_summary=intro_summary,
            sample_input=sample_block,
            year=args.year,
            dry_run=args.dry_run,
            refresh_notebook=args.refresh_notebook,
        )

        print("Fetch complete.")
        return 0
    except (ValueError, RuntimeError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
