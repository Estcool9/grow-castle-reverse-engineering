# Drops, dungeons, attack timing, 1.51.12

Static analysis reported by a coding agent, **not re-checked** by the reviewer.

## GC-20261228-009: drops
- Normal monsters roll each of their possible drops separately on death, with Unity's client-side random generator (`Monster.onDie`).
- Dungeon runes roll per entry; chance is the configured value plus the `DungeonItemDropRate` treasure bonus.
- Boss chests and item boxes are opened through a service request; the result appears to be decided by the server.
- The upgrade and enchant methods that were read contain no success roll. Where success is decided is unknown.
- The use of `Items.DropRate` was not found.

## GC-20261228-010: dungeons
- Difficulty = `Defense + kills of that dungeon × IncreaseDefense`; the boss uses it as its level.
- Some dungeons require contract items; no daily attempt limit was found in the entry path.
- Chest gold derives from `CalcGoldPerWave(difficulty)`, the chest's gold factor and a 0.95 to 1.05 random factor.
- Dragons have no `Wave` field in the monster table, so they do not appear in normal waves (inferred).

## GC-20261228-011: attack timing
- Attack interval `base / (1 + increased speed + buff)`, limited by the unit's attack speed stat.
- Skill cooldown is clamped between 1 and 9999 seconds.
- `IncreaseMonsters` adds a percentage of the waiting monsters; it does not change their stats.
- Not established: crit chance cap, arrows per attack, full cooldown stacking.
