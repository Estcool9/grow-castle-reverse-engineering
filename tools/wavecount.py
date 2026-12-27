#!/usr/bin/env python3
"""Who appears in normal-mode wave W, Grow Castle 1.51.12 (static analysis; monster count checked at wave 1).

usage: wavecount.py WAVE...
"""
import math
import sys
from hashlib import md5

SHAPE_SIZES = (5, 5, 5, 5, 5, 8, 8, 9, 9, 9, 9, 10)  # monsters per formation
BOSSES = ("BadBoy", "SexySlime", "ZombieKing", "SlimeKing")  # indexed by wave % 4
CHAMPIONS = ((500, "Tauren"), (750, "OrcCannon"), (1000, "Zeppelin"))


def _md5(text):
    return md5(text.encode()).hexdigest()


def groups(wave):
    x = wave % 2147483647
    return max(3, min(18, math.ceil(x / 2) + 2)) + max(0, min(19, (x - 26) // 4))


def picks(wave, count):
    """(formation index, monster selector) for the first `count` groups."""
    seq = _md5(str(wave % 2147483647))
    i = 0
    while len(seq) < 3 * count - 1:
        seq += _md5(seq[i])
        i += 1
    return [(ord(seq[3 * k]) % len(SHAPE_SIZES), ord(seq[3 * k + 1])) for k in range(count)]


def monsters(wave):
    """Normal monsters only."""
    return sum(SHAPE_SIZES[f] for f, _ in picks(wave, groups(wave)))


def extra_groups(wave):
    """Groups of extra monsters; 0 while no extra type is eligible."""
    if wave < 61 or (wave < 120 and (61 + wave) % 3):
        return 0
    return 2 if wave < 145 else min((wave - 120) // 25 + 1, 10)


def extras(wave):
    return sum(SHAPE_SIZES[f] for f, _ in picks(wave, extra_groups(wave)))


def boss(wave):
    """Boss name, or None. The game also skips it after skipped waves."""
    return None if wave % 5 else BOSSES[wave % 4]


def champions(wave):
    return [name for first, name in CHAMPIONS if wave >= first]


assert groups(1) == 3 and groups(32) == 19 and groups(102) == groups(10**6) == 37
assert monsters(1) == 15  # 15 slimes x 10 gold = the 150 gold seen in game
assert boss(5) == "SexySlime" and boss(20) == "BadBoy" and boss(7) is None
assert extra_groups(60) == 0 and extra_groups(145) == 2 and extra_groups(170) == 3 and extra_groups(10**5) == 10

if __name__ == "__main__":
    for w in map(int, sys.argv[1:]):
        print(f"wave {w}: {groups(w)} groups, {monsters(w)} normal + {extras(w)} extra monsters, "
              f"boss: {boss(w) or '-'}, champions: {', '.join(champions(w)) or '-'}")
