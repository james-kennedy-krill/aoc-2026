#!/usr/bin/env python3
"""Copy starter notebooks from originals/ into solutions/."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Sync notebooks from originals/ to solutions/."
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite notebooks that already exist in solutions/.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo_root = Path(__file__).resolve().parents[1]
    originals_dir = repo_root / "originals"
    solutions_dir = repo_root / "solutions"
    solutions_dir.mkdir(exist_ok=True)

    notebooks = sorted(originals_dir.glob("*.ipynb"))
    if not notebooks:
        print("No notebooks found in originals/.")
        return 0

    copied = 0
    skipped = 0
    for source in notebooks:
        destination = solutions_dir / source.name
        if destination.exists() and not args.force:
            print(f"Skipped (already exists): {destination.relative_to(repo_root)}")
            skipped += 1
            continue

        shutil.copy2(source, destination)
        print(f"Copied: {source.relative_to(repo_root)} -> {destination.relative_to(repo_root)}")
        copied += 1

    print(f"\nDone. Copied: {copied}, Skipped: {skipped}")
    if skipped and not args.force:
        print("Use --force to overwrite existing files in solutions/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
