#!/usr/bin/env python3
"""Offline totals of one normal-mode wave from your own extracted tables. Static model, Grow Castle 1.51.12.

usage: sim.py TEXTASSETS_DIR WAVE...
HP, gold and EXP use base stats times the wave multiplier; map, treasure and buff bonuses are not applied.
Applying the normal multipliers to extras and champions is an assumption.
"""
import glob
import json
import os
import sys

from wavecount import SHAPE_SIZES, boss, champions, extra_groups, groups, picks
from waves import multipliers


def load(directory, table):
    paths = glob.glob(os.path.join(directory, table + ".[0-9]*"))
    if not paths:
        sys.exit(f"{table} table not found in {directory}")
    with open(paths[0], encoding="utf-8-sig") as f:
        data = json.load(f)
    return list(data.values()) if isinstance(data, dict) else data


def eligible(rows, kind, wave):
    out = []
    for m in rows:
        first, interval = int(m.get("Wave") or 0), int(m.get("Interval") or 0)
        if m.get("Type") == kind and first <= wave and (interval < 1 or (first + wave) % interval == 0):
            out.append(m)
    return out


def composition(rows, wave):
    """[(monster row, count)] for one wave."""
    out = []
    for kind, n in (("Monster", groups(wave)), ("ExtraMonster", extra_groups(wave))):
        pool = eligible(rows, kind, wave)
        if pool:
            out += [(pool[c % len(pool)], SHAPE_SIZES[f]) for f, c in picks(wave, n)]
    names = champions(wave) + ([boss(wave)] if boss(wave) else [])
    by_name = {m["Name"]: m for m in rows}
    return out + [(by_name[n], 1) for n in names]


def totals(rows, wave):
    mult = multipliers(wave)
    total = {"monsters": 0, "hp": 0.0, "gold": 0, "exp": 0}
    for m, n in composition(rows, wave):
        hp = mult["boss_hp" if m["Type"] == "Boss" else "hp"]
        total["monsters"] += n
        total["hp"] += n * float(m["HP"]) * hp
        total["gold"] += n * int(float(m.get("Gold") or 0) * mult["gold"])
        total["exp"] += n * int(float(m.get("Exp") or 0) * mult["exp"])
    return total


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    table = load(sys.argv[1], "Monsters")
    print(f"{'wave':>7}{'monsters':>10}{'HP':>18}{'gold':>15}{'exp':>15}")
    for w in map(int, sys.argv[2:]):
        t = totals(table, w)
        print(f"{w:>7}{t['monsters']:>10}{t['hp']:>18,.0f}{t['gold']:>15,}{t['exp']:>15,}")
