#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Writes a single Yelp-style line (max 199 characters) to entry.txt.

Craft: the one-star rating opens as the verdict, then three escalating
grievances do the comedy -- a precise death count (47, not "many") to
the same spike pit proves the player never adapts, the rage-quit blaming
jump physics shifts fault onto the game itself, and "zero lessons
learned" lands as the character's deadpan summary. "Would not respawn
again" twists Yelp's "would not return" into the character's literal
stakes: every death is theirs, not the player's.
"""
import os
import sys

LINE = (
    "★☆☆☆☆ Would not respawn again: 47 deaths to the same spike pit, "
    "one rage-quit blaming my jump physics, zero lessons learned."
)


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> int:
    if "\n" in LINE or "\r" in LINE or "\t" in LINE:
        print("Error: entry must be a single line without tabs", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or "  " in LINE:
        print("Error: entry has leading/trailing or double spaces", file=sys.stderr)
        return 1
    if not LINE:
        print("Error: entry is empty", file=sys.stderr)
        return 1
    if len(LINE) > 199:
        print(f"Error: entry is {len(LINE)} chars, max 199", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters) -> {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
