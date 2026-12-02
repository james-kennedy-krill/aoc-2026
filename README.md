# Advent of Code 2026 — Learn Python by Solving Puzzles

Welcome! 🎄🚂  
This is a notebook-first Advent of Code setup for learning Python one puzzle at a time.  
Each day includes a short summary, an official puzzle link, and a guided notebook so you can code, experiment, and level up as you go.

## What you'll need

- Python 3.10+ (Python 3.11+ recommended)
- VS Code
- VS Code extensions:
  - **Python** (ms-python.python)
  - **Jupyter** (ms-toolsai.jupyter)
- A Git client (Git CLI recommended)

## Clone and open

```bash
git clone https://github.com/james-kennedy-krill/aoc-2026.git
cd aoc-2026
code .
```

## Recommended: use `uv` for Python + virtual environment

Install `uv` (one-time):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Create/update this project's virtual environment:

```bash
uv sync
```

Run project scripts in the managed environment:

```bash
uv run python scripts/sync_notebooks.py
```

If you prefer the classic workflow, this still works:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

> Good news: early Advent of Code puzzles usually need only Python's standard library.

## Repository layout

For each day `N`, you'll see:

- `resources/dayN.md` — short local summary + official puzzle link
- `resources/dayN.input.txt` — your personal puzzle input (local, gitignored)
- `originals/dayN.ipynb` — pristine starter template notebook
- `solutions/dayN.ipynb` — your personal working copy (gitignored)
- `.github/skills/aoc-daily/SKILL.md` — chat workflow for preparing a daily AoC lesson
- `.github/skills/aoc-lesson-summary/SKILL.md` — chat workflow for end-of-day lesson recap + Python learning points
- `scripts/sync_notebooks.py` — helper script to copy starter notebooks into `solutions/`
- `scripts/update_solution_lesson_summary.py` — helper script to append/update day recap cells in `solutions/`
- `setup.ipynb` — one-click notebook setup runner

## How to use this repo

1. Ask Copilot to use the `aoc-daily` skill and begin Day N.
2. The skill will fetch the puzzle metadata and personal input with your local session auth.
3. It will read the story privately, build a tailored Python-teaching notebook in `originals/`, and copy it to `solutions/`.

4. Open `solutions/dayN.ipynb` for the day you want to solve.
5. Read the short story summary at the top to get into the theme.
6. Click **Read full story** in the notebook to open the official page: `https://adventofcode.com/2026/day/N`.
7. In the notebook, test with `SAMPLE_INPUT` first (already included in the template).
8. Add your personal puzzle input either by:
   - pasting it into the notebook variable, or
   - saving it to `resources/dayN.input.txt` (local only; gitignored).
9. Work through the notebook cells and write your own code.
10. Leave `originals/dayN.ipynb` unchanged so everyone has a clean starter template.
11. After you finish a day, ask Copilot to use the `aoc-lesson-summary` skill (for example: "summarize day 2's lessons for me") to append a recap, Python learning points, and review/coaching notes to `solutions/dayN.ipynb`.

`solutions/` is intentionally gitignored, so your notebook runs/notes/outputs stay local by default.
`resources/*.input.txt` is also gitignored, so personal puzzle inputs are never committed.
To respect Advent of Code's request, this repo keeps summaries only and does not store full puzzle text.
If you want to refresh local copies from templates later, rerun:

```bash
uv run python scripts/sync_notebooks.py --force
```

## Learning approach

- Prefer incremental hints and guidance over full solutions.
- Focus on understanding parsing, data structures, loops, and debugging.
- Test with small examples first, then run on the full input.
- Celebrate small wins — each star is progress. ⭐

## Contributing

Issues and improvements are welcome!  
If you add a new day, keep the same file structure so learners get a consistent, friendly experience.
