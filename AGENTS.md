# AGENTS.md

## Project workflow

- This repo is for learning Python through Advent of Code 2026.
- For each day, create:
  - `resources/dayN.md` for a short puzzle summary (not the full puzzle text).
  - `resources/dayN.input.txt` for the user's personal puzzle input (local only, gitignored).
  - `originals/dayN.ipynb` as the pristine starter notebook.
  - `solutions/dayN.ipynb` as the working notebook copied from `originals/dayN.ipynb`.
- `solutions/` is gitignored and meant for personal progress/outputs.
- When prompted to begin a day, run `python3 scripts/sync_notebooks.py` to copy notebooks from `originals/` to `solutions/`, then work in `solutions/dayN.ipynb`.
- Optional automation:
  - `python3 scripts/fetch_aoc_daily.py` fetches official day metadata + personal input using AoC session auth.
  - `bash scripts/install_daily_cron.sh` installs a 9:05 PM ET (Dec 1-25) daily fetch/commit/push cron job.

## Notebook structure

- Start each `originals/dayN.ipynb` with:
  - A title heading for the day.
  - One short paragraph summarizing the day's story before solution work.
  - A quick markdown link to the puzzle page: `[Read full story](https://adventofcode.com/2026/day/N)`.
  - A `SAMPLE_INPUT` variable containing the story's example input for quick testing.
- Do not add intro text that says to see prompt/input files.
- Do not add intro text explaining that the notebook is for learning.
- Do not store full Advent of Code puzzle text in repository files.

## Teaching style

- Provide progressive clues and Python guidance.
- Do not provide full puzzle answers or full end-to-end solutions unless explicitly requested.
