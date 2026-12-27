# Community claims to test (none verified against the game)

Every row is a **hypothesis**. Game version behind each claim is unknown unless stated.

## Upgrade gold (cumulative cost to reach level L)
Source: [miglioDev/grow-castle-progress-tracker](https://github.com/miglioDev/grow-castle-progress-tracker) (MIT), commit `7479a49`, 2026-12-19, `src/upgrading.c` and `include/game_constants.h`.

| Unit | Claimed cumulative cost | Implied next-level price (derived) |
|---|---|---|
| Castle | 1250·L² | 1250·(2L+1) |
| Town archers | 500·L² | 500·(2L+1) |
| Leader, hero | tiered triangular sum | 3000·L up to start level 5000, 4000·L up to 10000, then 5000·L |

The author states the game is cheaper than this hero model below level 1500, so low levels are not explained.

## Workers
[Fandom: Workers](https://grow-castle.fandom.com/wiki/Workers): next-level gold `10000·L − 50000` (regular), `5000·L − 25000` (orc); 1 and 5 boss contracts per level.

## Economy constants (same tracker)
| Constant | Value |
|---|---|
| Gold auto-battle fee | 456 × wave, per wave |
| Infinity Castle colony gold per cycle | 5400 × IC level (+1,400,000 with world 1 complete); XP skill ×1.20 |
| Golden Tree | 47 × wave, every second wave |
| Seasonal colonies (auto) | 260 × wave per tick, 144 ticks/day |
| Season length | 120 h |
| Crystal skip | 30 waves, gold ×3 |

## Service boundary
The tracker calls `GET https://raongames.com/growcastle/restapi/season/now/players/{nickname}` and reads the player's wave and server time. So a season wave is probably held server-side. We have not sent any request to it.

## How to test
1. Static: search DEX, native code and assets for 1250, 500, 3000/4000/5000, 456, 5400, 47, 260, 1400000. A constant alone proves nothing; trace the caller.
2. Runtime, fresh profile: record button prices for castle and town archers at levels 1–30 and fit both `a·(2L+1)` and alternatives. Do the same for one hero, where the claim is already known to fail at low level.
