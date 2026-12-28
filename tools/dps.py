#!/usr/bin/env python3
"""Damage per second of a team, from your own extracted tables. Static model, Grow Castle 1.51.12.

usage: dps.py TEXTASSETS_DIR UNIT:LEVEL... [--wave W] [--increased X] [--more Y]...
       dps.py TEXTASSETS_DIR TownArcher:3000 Hunter:500 --wave 1000 --increased 2.5 --more 0.4 --more 1

TownArcher is one archer on the wall ("Archer" alone is the hero of that name).
--increased: additive bonuses, summed (2.5 = +250%). --more: each one multiplies on its own.
Both apply to the whole team. No flat item damage, attack speed, skills, crits or multi-target hits.
"""
import argparse
import math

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


def bonus(increased, more):
    return (1 + sum(increased)) * math.prod(1 + m for m in more)


assert base_damage({"Damage": 10}, 11) == 20
assert abs(dps({}, "TownArcher", 100) - 21.0) < 1e-9
assert bonus([1, 1], [0.5, 1]) == 9

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("tables")
    p.add_argument("units", nargs="+", metavar="UNIT:LEVEL")
    p.add_argument("--wave", type=int)
    p.add_argument("--increased", type=float, action="append", default=[])
    p.add_argument("--more", type=float, action="append", default=[])
    args = p.parse_args()
    units = {u["Name"]: u for u in load(args.tables, "Units")}
    factor = bonus(args.increased, args.more)
    team = 0.0
    for spec in args.units:
        name, _, level = spec.partition(":")
        if (name != "TownArcher" and name not in units) or not level.isdigit():
            p.error(f"bad unit {spec!r}; names: TownArcher, {', '.join(units)}")
        one = dps(units, name, int(level)) * factor
        team += one
        print(f"{name:<20} L{level:<7} {one:>14,.0f} dmg/s")
    print(f"{'team':<29} {team:>14,.0f} dmg/s")
    if args.wave and team:
        hp = totals(load(args.tables, "Monsters"), args.wave)["hp"]
        print(f"wave {args.wave}: {hp:,.0f} HP, {hp / team:,.0f} s of single-target fire")
