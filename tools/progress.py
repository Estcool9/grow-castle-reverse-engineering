#!/usr/bin/env python3
"""Project progress gauge, computed from docs/coverage.json and the findings.

usage: progress.py [GAME_METHODS_TSV]
With the private list of game methods (rva, class, method per line), also shows how many of them
the findings actually name.
"""
import json
import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"


def bar(ratio, width=20):
    full = round(ratio * width)
    return "#" * full + "." * (width - full)


def scores(coverage):
    n = len(coverage["states"])
    out = {}
    for name, row in coverage["subsystems"].items():
        if len(row) != n or any(v not in (0, 0.5, 1) for v in row):
            raise ValueError(f"bad row: {name}")
        out[name] = sum(row) / n
    return out


def named(text, rows):
    """Game methods written as Class.Method or Class$$Method in the findings."""
    found = set(re.findall(r"([A-Za-z_]\w*)(?:\.|\$\$)([A-Za-z_]\w*)", text))
    return sum(1 for r in rows if (r[1].split("<")[0].split(".")[-1], r[2]) in found)


assert bar(0.5, 4) == "##.."
assert scores({"states": ["a", "b"], "subsystems": {"x": [1, 0.5]}}) == {"x": 0.75}

if __name__ == "__main__":
    result = scores(json.loads((DOCS / "coverage.json").read_text()))
    for name, ratio in result.items():
        print(f"{name:<28} [{bar(ratio)}] {ratio:>4.0%}")
    total = sum(result.values()) / len(result)
    print(f"{'TOTAL (understanding)':<28} [{bar(total)}] {total:>4.0%}")
    if len(sys.argv) > 1:
        rows = [l.split("\t") for l in Path(sys.argv[1]).read_text().splitlines()]
        text = "".join(p.read_text() for p in (DOCS / "findings").glob("*.md"))
        n = named(text, rows)
        print(f"{'Game methods documented':<28} [{bar(n / len(rows))}] {n / len(rows):>4.1%} ({n} of {len(rows)})")
