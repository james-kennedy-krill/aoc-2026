#!/usr/bin/env python3
"""Fetch Advent of Code day metadata and personal input using session auth."""

from __future__ import annotations

import argparse
import datetime as dt
import html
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

        print("Fetch complete.")
        return 0
    except (ValueError, RuntimeError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
