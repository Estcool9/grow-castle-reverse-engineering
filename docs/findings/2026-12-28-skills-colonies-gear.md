# Skills, colonies, equipment, 1.51.12

## Re-checked in the disassembly
- **GC-20261228-005** skill value `BaseValue + ValuePerLevel × (L−1)`, capped by `MaxValue` when non-zero.
- **GC-20261228-006** duration `min(BaseTime + TimePerLevel × (L−1), MaxTime)`.
- **GC-20261228-007** MP `BaseMP + 0.65 × MPPerLevel × (L−1)`, capped by `MaxMP` when positive.
- **GC-20261228-008** regular colony gold `BaseValue × (1 + ValuePerLevel × (L−1) + treasure + stored colony bonus)`. Infinite colonies use another path.

## Reported by a coding agent, not re-checked
- A hero's skill uses the unit's level, limited by the unit's level cap, then passive tree and item modifiers.
- Attack (non-archer): `(base + flat item attack) × (1 + increased) × (1 + more)`; "more" bonuses multiply each other.
- Treasure stat: `Value + LevelPerValue × (L−1)`, level clamped to the maximum.
- Orbs roll between `MinValue` and `MaxValue`, plus one fixed stat.
- Porters collect colony gold every `60 / (1 + treasure bonus)` seconds of game time.
- Town worker gold uses 3 points per level to 333, 5 to 667, 7 above, scaled by `1 + Bonus` and treasure/aura bonuses.
- No client-side time-away payout was found in the colony code. World-map rewards are requested from the server.

## Unknown
Drop odds, upgrade success rules, cooldown modifiers, dungeons, guild wars.
