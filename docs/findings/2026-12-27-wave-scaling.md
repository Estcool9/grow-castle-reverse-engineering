# Wave scaling in 1.51.12

## GC-20261227-008: monster multipliers
- **Status:** static (ARM64 disassembly of `MonsterStat.Calc`, `GetMonsterBonusStat`, `GameData.Increase`). Not checked in game.
- `ramp(w)` sums `slope × (w − threshold)` over a threshold list, stopping at the first threshold ≥ w. The lists are in `tools/waves.py`.

| Stat at wave w | Normal monster | Boss |
|---|---|---|
| HP | base × (1 + ramp_hp) | base × (1 + ramp_boss_hp) |
| Damage | base × (1 + 0.0115·w) | 0.25 × base × (1 + ramp_boss_damage) |
| Gold | base × (1 + 0.0275·w) | same |
| Exp | base × (1 + 0.03·w) | same |

- HP and damage are then multiplied by the map bonuses (`GameMap.MonsterBonusHP`, `MonsterBonusATK`).
- The boss branch is chosen by a `Type` string, presumably `Boss` (literal not resolved).
- **Boss HP list is out of order:** `... 5000, 7500, 1000, 15000`. From wave 7501 the `1000` entry counts too, so the multiplier jumps from about 7476 to 8127. Intent unknown.
- Not analyzed: spawn counts per wave, dragons, treasure bonuses.

## Correction
An earlier working value `MonsterGold = 0.0115` was wrong (it is the boss damage slope); `tools/statics.py` missed vector loads and printed zeros. Fixed: `MonsterGold = 0.0275`.
