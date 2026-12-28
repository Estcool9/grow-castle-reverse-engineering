# Base damage, special maps, 1.51.12

## GC-20261228-016: unit base damage (re-checked in the disassembly)
- `Damage.GetOriginalAtk`: `Damage × (1 + HeroDamage × (level − 1))`, with `HeroDamage = 0.1`. `Damage` comes from the `Units` table. No level breakpoints in this method.
- Town archers use their own path, `3 + 0.1275 × level`.

## GC-20261228-017: attack interval (coding agent)
- Base interval is the table's `AttackSpeed`; level does not change it. Bonuses divide it, with a minimum clamp.

## GC-20261228-018: special maps (coding agent)
- Map types besides waves and dungeons: colony (including seasonal), infinite, treasure.
- Colony and treasure difficulty come from the world-map entry's defense. Colonies add resistance monsters as battle time passes.
- No separate hell-mode multiplier was found.

## Still open
Arrows per shot, number of town archers, passive wave-point table (stored encoded), player EXP base values.

`tools/dps.py` uses base values only, so real damage in game is much higher.
