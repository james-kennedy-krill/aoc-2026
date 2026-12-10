---
name: aoc-daily
description: Prepare and teach one Advent of Code 2026 day. Use when the user says to begin, fetch, scrape, or set up a daily AoC puzzle.
---

# Advent of Code Daily Setup

Use this skill when the user asks to begin a new Advent of Code day.

## Workflow

1. Determine the requested day. Default to the current December day when no day is given.
2. Fetch first using the existing authenticated local scraper:

   ```bash
   python3 scripts/fetch_aoc_daily.py --year 2026 --day N
   ```

   This writes:
   - `resources/dayN.md` as a short summary
   - `resources/dayN.input.txt` locally (gitignored)
   - `.private/dayN.story.txt` locally (gitignored)
   - `.private/dayN.sample_input.txt` locally (gitignored)

3. Read the private story snapshot and sample input. Do not copy the full story text into tracked files.
4. Verify the real sample input and correctly distinguish it from diagrams or waypoint visualizations.
5. Create `originals/dayN.ipynb` from scratch. Do not rely on a generic Python-script-generated template.
6. Tailor the notebook to the day's actual puzzle and Python learning goals.
7. Copy `originals/dayN.ipynb` to `solutions/dayN.ipynb` using:

   ```bash
   python3 scripts/sync_notebooks.py
   ```

8. Open or focus `solutions/dayN.ipynb` for the user.

## Notebook intro

Start with:

- `# Advent of Code 2026 - Day N: Title`
- one short story-summary paragraph
- an explicit description of what the learner will calculate or build
- `[Read full story](https://adventofcode.com/2026/day/N)`

Do not say "see prompt/input files" or "this notebook is for learning".

## Teaching notebook

Build progressive, beginner-friendly sections:

- load and parse input
- explain the relevant Python data structure or construct
- isolate a small example or helper
- guide one Part One milestone at a time
- keep answer-producing code incomplete for the user
- provide a checkpoint against `SAMPLE_INPUT`
- include a Part Two placeholder until the user solves Part One
- add a few concise explanatory comments in each generated code section (especially for non-obvious lines like state setup, queue/stack usage, and transition logic), but do not comment every line
- apply typing progression for teaching:
  - days 1-5: keep the main notebook untyped or lightly/optionally typed for readability
  - days 1-5: if helpful/requested, provide a companion typed variant
  - day 6 onward: default to explicit Python type annotations for function params/returns and key variables

Include:

```python
SAMPLE_INPUT = """..."""

PERSONAL_INPUT = """"""  # Optional paste-in; personal input stays local
```

Prefer explicit input variables and direct function calls over a global sample/personal boolean toggle:

- load personal input into a named variable (from `resources/dayN.input.txt`)
- keep sample and personal inputs separately addressable
- in later cells, run solver calls directly against the chosen input (for example `part_one(SAMPLE_INPUT)` and `part_one(PERSONAL_INPUT)`) so learners do not need to rerun the entire notebook after flipping a toggle

Avoid full puzzle answers, complete solutions, or direct end-to-end implementation.

## Part Two

Part Two is gated by the user's Part One success. Initial setup should include only a short placeholder explaining that Part Two content is added after Part One. Once the user asks or solves Part One, fetch/re-read the local Part Two story section and add a new clue-oriented section manually.
