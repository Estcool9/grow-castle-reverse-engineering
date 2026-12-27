# Hits, wave groups and equipment in 1.51.12

Static analysis reported by a coding agent, **not re-checked by the reviewer**.

## GC-20261227-013: hit resolution
- `UnitObject.CalculateDamageTo`: critical roll with the unit's crit chance; a critical hit multiplies damage by `1 + CritDamage`.
- Target resistance r for the damage type: r > 0 divides damage by `1 + r`, r < 0 multiplies it by `1 + |r|`. Debuffs and map adjustments apply before this.

## GC-20261227-014: wave groups
- `MonsterGenerator.GenerateGroups` reads the seed-derived string three characters at a time: monster, group shape, delay `1 + (c % 10) × 0.2` s (first group: none).
- Monsters per wave = sum of the selected shapes' sizes. String length per wave not established (inferred MD5).
- Boss and dragon schedule not established.

## GC-20261227-015: equipment
- Item grades: B, A, S, L, E, U, R. Upgrade gold and dark crystal are looked up per level and grade in the `ItemUpgrades` table.
- Socket and infusion costs are records in `EnchantRequirements`.
- Orb stats roll between a minimum and maximum; treasures scale by a per-level value (arithmetic not read).
- Upgrade odds, drop odds and colony formulas: not established.
