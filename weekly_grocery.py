#!/usr/bin/env python3
"""Weekly grocery picks — 3 from Veggie 1, 2 from Veggie 2, 1 from Fruits.

Reads the lists from grocery-list.md (same folder) and prints one line:

    本周买菜：冬瓜、蘑菇、玉米、芹菜、油菜、韩国梨。

Rules, matching the Tuesday-night routine:
- Random sample each week (3 + 2 + 1); an item never appears twice in one pick,
  even though 菠菜 is listed under both Veggie 1 and Veggie 2.
- Pass last week's final picks with --exclude to avoid repeating them.

Usage:
    python3 weekly_grocery.py
    python3 weekly_grocery.py --exclude 菠菜,黄瓜,莴苣,韭菜,丝瓜,柿子
    python3 weekly_grocery.py --seed 42   # reproducible draw
"""

import argparse
import random
import re
import sys
from pathlib import Path

LIST_FILE = Path(__file__).with_name("grocery-list.md")

COUNTS = {"Veggie 1": 3, "Veggie 2": 2, "Fruits": 1}


def load_groups(path: Path) -> dict[str, list[str]]:
    groups: dict[str, list[str]] = {}
    current: str | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if m := re.match(r"##\s+(.+?)\s*$", line):
            current = m.group(1)
            groups[current] = []
        elif current and (m := re.match(r"-\s+(.+?)\s*$", line)):
            groups[current].append(m.group(1))
    missing = [g for g in COUNTS if g not in groups]
    if missing:
        raise ValueError(f"missing groups in {path}: {', '.join(missing)}")
    return groups


def pick(groups: dict[str, list[str]], exclude: set[str], rng: random.Random) -> list[str]:
    picks: list[str] = []
    for group, count in COUNTS.items():
        pool = [item for item in groups[group] if item not in exclude and item not in picks]
        if len(pool) < count:
            raise ValueError(f"not enough items left in {group} after exclusions")
        picks.extend(rng.sample(pool, count))
    return picks


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Weekly grocery picks (3 + 2 + 1).")
    parser.add_argument("--exclude", default="",
                        help="comma-separated items to skip (e.g. last week's picks)")
    parser.add_argument("--seed", type=int, default=None,
                        help="random seed for a reproducible draw")
    args = parser.parse_args(argv)

    try:
        groups = load_groups(LIST_FILE)
        exclude = {item.strip() for item in args.exclude.split(",") if item.strip()}
        picks = pick(groups, exclude, random.Random(args.seed))
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print("本周买菜：" + "、".join(picks) + "。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
