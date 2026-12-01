# Advent of Code 2026 — Learn Python by Solving Puzzles

This repository is a notebook-first Advent of Code workflow for people learning Python.  
Each day includes the puzzle story, input, and a guided notebook you can work through step by step.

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

> You usually do not need extra packages for early Advent of Code puzzles.

## Repository layout

For each day `N`:

- `dayN.md` — full puzzle story/prompt
- `dayN.input.txt` — puzzle input data
- `originals/dayN.ipynb` — pristine starter template notebook
- `dayN.ipynb` — your personal working copy

## How to use this repo

1. Open `dayN.ipynb` for the day you want to solve.
2. Read the short story summary at the top.
3. Use the **Read full story** link in the notebook to open `dayN.md`.
4. Work through the notebook cells and write your own code.
5. Use `dayN.input.txt` for the real puzzle input.
6. Keep `originals/dayN.ipynb` unchanged so others always have a clean starter.

## Learning approach

- Prefer incremental hints and guidance over full solutions.
- Focus on understanding parsing, data structures, loops, and debugging.
- Validate on small examples first, then run against the full input.

## Contributing

Issues and improvements are welcome. If you add a new day, follow the same file structure so learners get a consistent experience.
