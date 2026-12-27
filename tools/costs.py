#!/usr/bin/env python3
"""Gold to upgrade from one level to another, Grow Castle 1.51.12 (static analysis).

usage: costs.py castle|archer|hero FROM TO
"""
import sys


def castle(level):
    return 100 * level * min(25, level // 9 + 1)


def archer(level):
    return level * min(1000, 25 * (level // 15 + 1))


def hero(level):
    if level <= 199:
        return 250 * level * (level // 20 + 1)
    if level <= 5000:
        return 3000 * level
    if level < 10000:
        return 4000 * level
    return 5000 * level


PRICE = {"castle": castle, "archer": archer, "hero": hero}


def total(kind, start, end):
    return sum(PRICE[kind](level) for level in range(start, end))


assert castle(1) == 100 and archer(1) == 25 and archer(2) == 50  # seen in game
assert hero(199) == 250 * 199 * 10 and hero(200) == 600_000

if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in PRICE or not 1 <= int(sys.argv[2]) <= int(sys.argv[3]):
        sys.exit(__doc__)
    print(f"{total(sys.argv[1], int(sys.argv[2]), int(sys.argv[3])):,}")
