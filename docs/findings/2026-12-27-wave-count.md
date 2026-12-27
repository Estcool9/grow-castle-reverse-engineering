# Wave contents and first runtime checks, 1.51.12

## GC-20261227-016: normal monsters per wave
- **Status:** static (`MonsterGenerator.SeedToMD5`, `GenerateGroups`, `Monsters.Select`), confirmed at wave 1.
- Groups: `clamp(ceil(W/2) + 2, 3, 18) + clamp((W − 26) // 4, 0, 19)`; 37 from wave 102.
- A hex string derived from MD5 of the wave picks each group's formation (12 formations, 5 to 10 monsters). `tools/wavecount.py` reproduces it.
- Eligible monster: its `Wave` ≤ current difficulty, and `Interval < 1` or `(Wave + difficulty) % Interval == 0`.
- Assumed: difficulty equals the wave number in normal mode.
- Not covered: extras, champions, bosses.

## GC-20261227-017: runtime checks (fresh profile)
- Wave 1 paid 150 gold = 15 slimes × 10 (the 0.0275 multiplier truncates to 0). This matches the count and the gold formula; no extra per-wave bonus was added.
- Archer upgrade from level 2 costs 50 G, as predicted.
