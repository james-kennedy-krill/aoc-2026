# Advent of Code 2026 — Learn Python by Solving Puzzles

Welcome! 🎄🚂  
This is a notebook-first Advent of Code setup for learning Python one puzzle at a time.  
Each day includes the full story, your puzzle input, and a guided notebook so you can code, experiment, and level up as you go.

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

## Optional: create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

> Good news: early Advent of Code puzzles usually need only Python's standard library.

## Repository layout

For each day `N`, you'll see:

- `resources/dayN.md` — full puzzle story/prompt
- `resources/dayN.input.txt` — puzzle input data
- `originals/dayN.ipynb` — pristine starter template notebook
- `solutions/dayN.ipynb` — your personal working copy (gitignored)
- `scripts/sync_notebooks.py` — helper script to copy starter notebooks into `solutions/`
- `setup.ipynb` — one-click notebook setup runner

## How to use this repo

1. Run setup once to copy starter notebooks into `solutions/`:

   ```bash
   python3 scripts/sync_notebooks.py
   ```

   If you prefer notebooks, open `setup.ipynb` and run its setup cell.

2. Open `solutions/dayN.ipynb` for the day you want to solve.
3. Read the short story summary at the top to get into the theme.
4. Click **Read full story** to open `resources/dayN.md` if you want the complete narrative.
5. Work through the notebook cells and write your own code.
6. Use `resources/dayN.input.txt` for the real puzzle input.
7. Leave `originals/dayN.ipynb` unchanged so everyone has a clean starter template.

`solutions/` is intentionally gitignored, so your notebook runs/notes/outputs stay local by default.
If you want to refresh local copies from templates later, rerun:

```bash
python3 scripts/sync_notebooks.py --force
```

## Learning approach

- Prefer incremental hints and guidance over full solutions.
- Focus on understanding parsing, data structures, loops, and debugging.
- Test with small examples first, then run on the full input.
- Celebrate small wins — each star is progress. ⭐

## Contributing

Issues and improvements are welcome!  
If you add a new day, keep the same file structure so learners get a consistent, friendly experience.
