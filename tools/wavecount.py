#!/usr/bin/env python3
"""Normal monsters in wave W, Grow Castle 1.51.12 (static analysis, checked in game at wave 1).

usage: wavecount.py WAVE...   Extras, champions and bosses are not counted.
"""
import math
import sys
from hashlib import md5

SHAPE_SIZES = (5, 5, 5, 5, 5, 8, 8, 9, 9, 9, 9, 10)  # monsters per formation


def _md5(text):
    return md5(text.encode()).hexdigest()


def groups(wave):
    x = wave % 2147483647
    return max(3, min(18, math.ceil(x / 2) + 2)) + max(0, min(19, (x - 26) // 4))


def formations(wave):
    """Formation index of each group, in spawn order."""
    n = groups(wave)
    seq = _md5(str(wave % 2147483647))
    i = 0
    while len(seq) < 3 * n - 1:
        seq += _md5(seq[i])
        i += 1
    return [ord(seq[3 * k]) % len(SHAPE_SIZES) for k in range(n)]


def monsters(wave):
    return sum(SHAPE_SIZES[f] for f in formations(wave))


assert groups(1) == 3 and groups(32) == 19 and groups(102) == groups(10**6) == 37
assert monsters(1) == 15  # 15 slimes x 10 gold = the 150 gold seen in game

if __name__ == "__main__":
    for w in map(int, sys.argv[1:]):
        print(f"wave {w}: {groups(w)} groups, {monsters(w)} monsters")
