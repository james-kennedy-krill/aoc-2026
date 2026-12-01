#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CRON_TAG_BEGIN="# >>> aoc-2026 daily update >>>"
CRON_TAG_END="# <<< aoc-2026 daily update <<<"

ENTRY="$(cat <<EOF
$CRON_TAG_BEGIN
TZ=America/New_York
5 21 1-25 12 * cd $REPO_ROOT && bash scripts/daily_aoc_update.sh >> .aoc-fetch.log 2>&1
$CRON_TAG_END
EOF
)"

existing="$(crontab -l 2>/dev/null || true)"
cleaned="$(printf '%s\n' "$existing" | awk -v b="$CRON_TAG_BEGIN" -v e="$CRON_TAG_END" '
  $0==b {skip=1; next}
  $0==e {skip=0; next}
  !skip {print}
')"

printf '%s\n%s\n' "$cleaned" "$ENTRY" | crontab -
echo "Installed daily AoC cron entry (9:05 PM America/New_York, Dec 1-25)."
