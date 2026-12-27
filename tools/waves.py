#!/usr/bin/env python3
"""Per-wave monster multipliers of Grow Castle 1.51.12, from static analysis. usage: waves.py WAVE...

Multipliers apply to a monster's base stats. Map bonuses, treasures and spawn counts are not modelled.
"""
import sys

# (wave threshold, slope) pairs, in the order the game iterates them.
HP = [(0, .1), (20, .01), (50, .02), (80, .025), (150, .03), (200, .03), (300, .03), (400, .03), (500, .03),
      (600, .03), (700, .03), (800, .031), (900, .033), (1000, .042), (1250, .04), (1500, .04), (2000, .04),
      (4000, .04), (8000, .04), (20000, .04), (40000, .04), (60000, .04), (100000, .04), (200000, .04)]
# The 1000 after 7500 is what the code contains: it adds a jump above wave 7500.
BOSS_HP = [(0, .115), (50, .05), (80, .1), (120, .1), (200, .1), (300, .1), (400, .1), (500, .1), (1000, .1),
           (2000, .1), (3000, .1), (5000, .1), (7500, .1), (1000, .1), (15000, .1)]
BOSS_DAMAGE = [(0, .0115), (80, .0115), (150, .0115), (300, .0115)]


def ramp(table, wave):
    total = 0.0
    for start, slope in table:
        if start >= wave:
            break  # the game stops at the first threshold not yet passed
        total += slope * (wave - start)
    return total


def multipliers(wave):
    return {
        "hp": 1 + ramp(HP, wave),
        "damage": 1 + .0115 * wave,
        "gold": 1 + .0275 * wave,
        "exp": 1 + .03 * wave,
        "boss_hp": 1 + ramp(BOSS_HP, wave),
        "boss_damage": .25 * (1 + ramp(BOSS_DAMAGE, wave)),
    }


assert abs(multipliers(10)["hp"] - 2) < 1e-9
assert abs(multipliers(30)["hp"] - 4.1) < 1e-9
assert multipliers(7501)["boss_hp"] - multipliers(7500)["boss_hp"] > 600

if __name__ == "__main__":
    print("wave " + " ".join(f"{k:>11}" for k in multipliers(1)))
    for w in map(int, sys.argv[1:]):
        print(f"{w:<5}" + " ".join(f"{v:>11,.0f}" for v in multipliers(w).values()))
