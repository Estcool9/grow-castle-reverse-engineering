#!/usr/bin/env python3
"""Base damage per second of a team, from your own extracted tables. Static model, Grow Castle 1.51.12.

usage: dps.py TEXTASSETS_DIR UNIT:LEVEL... [--wave W]
       dps.py TEXTASSETS_DIR TownArcher:3000 Hunter:500 --wave 1000

TownArcher is one archer on the wall ("Archer" alone is the hero of that name).
Base values only: no items, tree, treasures, buffs, skills, crits or multi-target hits.
"""
import sys

from sim import load, totals

HERO_DAMAGE = 0.1  # GameData.Increase.HeroDamage
# The 0.75 s interval of the town archer is assumed to match the hero's table row.
TOWN_ARCHER_INTERVAL = 0.75


def base_damage(row, level):
    return float(row["Damage"]) * (1 + HERO_DAMAGE * (level - 1))


def dps(units, name, level):
    if name == "TownArcher":
        return (3 + 0.1275 * level) / TOWN_ARCHER_INTERVAL
    interval = float(units[name].get("AttackSpeed") or 0)
    return base_damage(units[name], level) / interval if interval > 0 else 0.0


assert base_damage({"Damage": 10}, 11) == 20
assert abs(dps({}, "TownArcher", 100) - 21.0) < 1e-9

if __name__ == "__main__":
    args = sys.argv[1:]
    wave = None
    if "--wave" in args:
        i = args.index("--wave")
        wave = int(args[i + 1])
        del args[i:i + 2]
    if len(args) < 2:
        sys.exit(__doc__)
    units = {u["Name"]: u for u in load(args[0], "Units")}
    team = 0.0
    for spec in args[1:]:
        name, _, level = spec.partition(":")
        if (name != "TownArcher" and name not in units) or not level.isdigit():
            sys.exit(f"bad unit {spec!r}; names: TownArcher, {', '.join(units)}")
        one = dps(units, name, int(level))
        team += one
        print(f"{name:<20} L{level:<7} {one:>14,.0f} dmg/s")
    print(f"{'team':<29} {team:>14,.0f} dmg/s")
    if wave and team:
        hp = totals(load(args[0], "Monsters"), wave)["hp"]
        print(f"wave {wave}: {hp:,.0f} HP, {hp / team:,.0f} s of single-target fire")
