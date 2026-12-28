# Damage bonus stacking, 1.51.12

Coding agent reading of `Damage.GetIncreasedDamage` and `GetMoreDamage`, not re-checked.

## GC-20261228-019
Attack = `(base + flat item damage) × (1 + sum of increased) × product(1 + each more)`.

| Source | Bucket |
|---|---|
| Item stat, guild, element mastery | increased (additive) |
| Orb, treasure | more (its own factor) |
| Passive tree, aura | both, depending on the stat |
| Skill buffs, promotion, costume | not established |

The number of town archers is still unknown: a squad holds at most 10, the creation loop was not found.
