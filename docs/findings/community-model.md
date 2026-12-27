# Community claims to test

Game version behind each claim is unknown unless stated. Upgrade prices were compared with 1.51.12 code on 2026-12-27 (GC-20261227-006); **the economy constants and service claims are still untested**.

## Upgrade gold (cumulative cost to reach level L)
Source: [miglioDev/grow-castle-progress-tracker](https://github.com/miglioDev/grow-castle-progress-tracker) (MIT), commit `7479a49`, 2026-12-19, `src/upgrading.c` and `include/game_constants.h`.

| Unit | Claimed cumulative cost | Against the code |
|---|---|---|
| Castle | 1250·L² | agrees at high level; cheaper ramp below L=216 |
| Town archers | 500·L² | agrees at high level; cheaper ramp below L=585 |
| Leader, hero | 3000·L per level, 4000·L from 5000, 5000·L from 10000 | agrees from L=200; ramp below |

## Workers
[Fandom: Workers](https://grow-castle.fandom.com/wiki/Workers): next-level gold `10000·L − 50000` (regular), `5000·L − 25000` (orc); 1 and 5 boss contracts per level. Consistent with the code formula and table for the sampled values; contracts not checked in code.

## Economy constants (same tracker, untested)
| Constant | Value |
|---|---|
| Gold auto-battle fee | 456 × wave, per wave |
| Infinity Castle colony gold per cycle | 5400 × IC level (+1,400,000 with world 1 complete); XP skill ×1.20 |
| Golden Tree | 47 × wave, every second wave |
| Seasonal colonies (auto) | 260 × wave per tick, 144 ticks/day |
| Season length | 120 h |
| Crystal skip | 30 waves, gold ×3 |

## Service boundary (untested)
The tracker calls `GET https://raongames.com/growcastle/restapi/season/now/players/{nickname}` and reads the player's wave and server time. So a season wave is probably held server-side. We have not sent any request to it.
