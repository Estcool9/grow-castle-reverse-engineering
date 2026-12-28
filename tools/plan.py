#!/usr/bin/env python3
"""Where to put gold for the most base DPS. Static model, Grow Castle 1.51.12.

usage: plan.py TEXTASSETS_DIR UNIT:LEVEL... --gold G [--archers N] [--farm WAVE]
       plan.py TEXTASSETS_DIR TownArcher:3000 Hunter:500 --gold 2e8 --archers 10 --farm 1000

Objective: maximise base damage per second (see dps.py for what is left out).
TownArcher:L upgrades all N town archers at once. --farm: waves of that level needed to earn G.
"""
import argparse
import heapq
import math

import costs
from dps import dps
from sim import load, totals


def plan(units, team, gold, archers=1):
    """team: {name: level}. Returns (new levels, gold spent, DPS before, DPS after)."""

    def value(name, level):
        return dps(units, name, level) * (archers if name == "TownArcher" else 1)

    def offer(name, level):
        price = (costs.archer if name == "TownArcher" else costs.hero)(level)
        gain = value(name, level + 1) - value(name, level)
        return (-gain / price, name, price)

    levels = dict(team)
    before = sum(value(n, l) for n, l in levels.items())
    # Best ratio first is right because a level's gain is constant and its price never falls.
    heap = [offer(n, l) for n, l in levels.items()]
    heapq.heapify(heap)
    spent = 0
    while heap and heap[0][0] < 0:
        _, name, price = heapq.heappop(heap)
        if spent + price > gold:
            continue  # prices only rise, so this unit is out for good
        spent += price
        levels[name] += 1
        heapq.heappush(heap, offer(name, levels[name]))
    return levels, spent, before, sum(value(n, l) for n, l in levels.items())


assert plan({}, {"TownArcher": 1}, 75)[:2] == ({"TownArcher": 3}, 75)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("tables")
    p.add_argument("units", nargs="+", metavar="UNIT:LEVEL")
    p.add_argument("--gold", type=float, required=True)
    p.add_argument("--archers", type=int, default=1)
    p.add_argument("--farm", type=int)
    args = p.parse_args()
    if not 0 <= args.gold <= 1e12:
        p.error("--gold must be between 0 and 1e12")
    units = {u["Name"]: u for u in load(args.tables, "Units")}
    team = {}
    for spec in args.units:
        name, _, level = spec.partition(":")
        if (name != "TownArcher" and name not in units) or not level.isdigit() or int(level) < 1:
            p.error(f"bad unit {spec!r}; names: TownArcher, {', '.join(units)}")
        team[name] = int(level)
    levels, spent, before, after = plan(units, team, args.gold, args.archers)
    for name in team:
        print(f"{name:<20} {team[name]:>7} -> {levels[name]}")
    print(f"spent {spent:,} gold; base DPS {before:,.0f} -> {after:,.0f}")
    if args.farm:
        per_wave = totals(load(args.tables, "Monsters"), args.farm)["gold"]
        print(f"at wave {args.farm}: {per_wave:,} gold per wave, {math.ceil(args.gold / per_wave):,} waves to earn the budget")
