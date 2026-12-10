# AGENTS.md

## Project workflow

- This repo is for learning Python through Advent of Code 2026.
- For each day, create:
  - `resources/dayN.md` for a short puzzle summary (not the full puzzle text).
  - `resources/dayN.input.txt` for the user's personal puzzle input (local only, gitignored).
  - `originals/dayN.ipynb` as the pristine starter notebook.
  - `solutions/dayN.ipynb` as the working notebook copied from `originals/dayN.ipynb`.
- `solutions/` is gitignored and meant for personal progress/outputs.
- When prompted to begin a day, use the `aoc-daily` skill:
  1. Run `python3 scripts/fetch_aoc_daily.py --year 2026 --day N`.
  2. Read the private story snapshot and sample input.
  3. Use AI to write a tailored, teaching-focused `originals/dayN.ipynb`.
  4. Run `python3 scripts/sync_notebooks.py` to copy it to `solutions/dayN.ipynb`.
- When prompted to summarize a completed day, use the `aoc-lesson-summary` skill:
  1. Read `solutions/dayN.ipynb` and infer the work completed.
  2. Write a day recap + Python learning points + review/coaching sections tailored to that notebook.
  3. Run `python3 scripts/update_solution_lesson_summary.py --day N --stdin` to append/update the final reflection cell.

## Notebook structure

- Start each `originals/dayN.ipynb` with:
  - A title heading for the day.
  - One short paragraph summarizing the day's story before solution work.
  - A quick markdown link to the puzzle page: `[Read full story](https://adventofcode.com/2026/day/N)`.
  - A `SAMPLE_INPUT` variable containing the story's example input for quick testing.
- Prefer explicit input constants over a global sample/personal toggle:
  - Keep `SAMPLE_INPUT` for examples.
  - Keep a personal-input constant loaded from `resources/dayN.input.txt` (and optional paste-in constant if useful).
  - In result cells, call solver functions directly with the intended input, e.g. `part_one(SAMPLE_INPUT)` vs `part_one(PERSONAL_INPUT)`, to avoid rerun-order confusion.
- Do not add intro text that says to see prompt/input files.
- Do not add intro text explaining that the notebook is for learning.
- Do not store full Advent of Code puzzle text in repository files.

## Teaching style

- Provide progressive clues and Python guidance.
- Typing progression:
  - Days 1-5: keep core notebooks untyped or lightly/optionally typed for readability.
  - Days 1-5 may include a companion typed variant when requested.
  - Day 6 onward: default to explicit Python type annotations for functions/variables in generated code.
- Do not provide full puzzle answers or full end-to-end solutions unless explicitly requested.
