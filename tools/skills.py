#!/usr/bin/env python3
"""Skill value, duration and MP cost at a level, from your own extracted Skills table (1.51.12).

usage: skills.py TEXTASSETS_DIR NAME LEVEL
Before passive tree, item and unit modifiers.
"""
import sys

from sim import load


def scale(s, level):
    def f(key):
        return float(s.get(key) or 0)

    value = f("BaseValue") + f("ValuePerLevel") * (level - 1)
    mp = f("BaseMP") + 0.65 * f("MPPerLevel") * (level - 1)
    return {
        "value": min(value, f("MaxValue")) if f("MaxValue") else value,
        "duration": min(f("BaseTime") + f("TimePerLevel") * (level - 1), f("MaxTime")),
        "mp": min(mp, f("MaxMP")) if f("MaxMP") > 0 else mp,
    }


assert scale({"BaseValue": 10, "ValuePerLevel": 2, "MaxValue": 13}, 3)["value"] == 13

if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    rows = {s["Name"]: s for s in load(sys.argv[1], "Skills")}
    if sys.argv[2] not in rows:
        sys.exit("unknown skill; names: " + ", ".join(rows))
    print(scale(rows[sys.argv[2]], int(sys.argv[3])))
