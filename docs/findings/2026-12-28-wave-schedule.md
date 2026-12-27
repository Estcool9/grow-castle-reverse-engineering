# Bosses, champions, extra monsters, 1.51.12

Static, re-checked in the disassembly. Not confirmed in game beyond wave 1.

## GC-20261228-001: bosses
- `GameMapWave.OnDiceBoss` adds one boss when the difficulty is a multiple of 5, unless waves were skipped.
- Type by `wave % 4`: 0 BadBoy, 1 SexySlime, 2 ZombieKing, 3 SlimeKing.
- It appears to be fired by a timer part-way through the wave (inferred).

## GC-20261228-002: champions
- One Tauren from wave 500, one OrcCannon from 750, one Zeppelin from 1000, on every such wave.

## GC-20261228-003: extra monsters
- Eligible: BatteringRam from wave 61 when `(61 + W) % 3 == 0`; Harpy from 120; GrimArcher from 200.
- When any is eligible: 2 groups below wave 145, then `min((W − 120) // 25 + 1, 10)` groups, using the same hex string as normal groups.
- A monster's type is `eligible[char[3k+1] % count]`, its formation `char[3k] % 12`, for group k.

## GC-20261228-004: not covered
- `GameMapWave.IncreaseMonsters`, dragons, champion multipliers, event maps.

`tools/wavecount.py` and `tools/sim.py` implement the above.
