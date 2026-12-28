# Archers, crits, passive tree, season modes, 1.51.12

Static analysis reported by a coding agent, **not re-checked** unless stated.

## GC-20261228-012: archers and crits
- Town archer base attack `3 + 0.1275 × level`.
- Attack interval starts at 0.75 s (`Units` table) and is divided by `1 + attack speed bonuses`.
- Crit chance has no base value and is capped at 100%. No cap was seen on crit damage.
- A squad holds at most 10 units. Arrows per shot: not established.
- So one unbuffed archer does about `(3 + 0.1275 × L) / 0.75` damage per second, assuming one arrow per shot.

## GC-20261228-013: passive tree and EXP
- Points come from unit stars, a wave-based amount and completed world-map areas.
- One activated node appears to cost one point; nodes have no levels. The tree data has 405 nodes and 136 stat names.
- Required EXP is an eased curve up to level 100, then grows by a factor `1 + 0.05 × (level − 99)`. Its base and final values were not found.

## GC-20261228-014: season, hell and guild modes
- Guild score and ranks are read from server replies; the server appears to decide accepted results.
- No client-side entry limit was seen in the inspected paths.
- Infinite season waves advance by a step taken from season difficulty data.

## GC-20261228-015: re-checks of GC-009 and GC-010
- Drop loop, **re-checked**: after a successful roll the item is given and the loop goes on to the next entry, so each entry rolls on its own. A local model reviewing the same listing claimed an early exit; the branch after `Monster$$dropItem` shows otherwise.
- Dungeon difficulty `Defense + kills × IncreaseDefense`: confirmed by a second, independent model reading the `madd` instruction.
