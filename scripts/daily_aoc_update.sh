#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

python3 scripts/fetch_aoc_daily.py --year 2026

git add resources/day*.md

if git diff --cached --quiet; then
  echo "No tracked summary changes to commit."
  exit 0
fi

day_num="$(TZ=America/New_York date +%-d)"
git commit -m "Update Day ${day_num} AoC summary" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
git push
