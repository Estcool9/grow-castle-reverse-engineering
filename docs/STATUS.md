# Status and handover

Updated: 2026-12-27.

## Coverage
| Area | State | Where |
|---|---|---|
| Package, engine, tables | done | findings/2026-12-27-static-analysis.md |
| Upgrade prices | done; castle and archer checked in game | same, `tools/costs.py` |
| Monster scaling by wave | done (static) | findings/2026-12-27-wave-scaling.md, `tools/waves.py` |
| Normal monsters per wave | done; checked at wave 1 | findings/2026-12-27-wave-count.md, `tools/wavecount.py` |
| Castle and archer base stats | partial | findings/2026-12-27-systems.md |
| Unit damage, skills, crits, resistances | partial | findings/2026-12-27-crit-items.md |
| Bosses, champions, extra monsters | partial | |
| Time model | overview | findings/2026-12-27-time-and-data.md |
| Items, orbs, treasures | overview | findings/2026-12-27-crit-items.md |
| Persistence and services | overview | findings/2026-12-27-systems.md |
| Colonies, dungeons, guild wars, offline rewards | not started | |

## Next
1. Skill damage by level (`Skills` fields) and a hero damage calculator.
2. Boss and champion schedule.
3. Colonies and offline rewards.
4. A wave simulator combining `waves.py`, `wavecount.py` and monster base stats.

## Scope
See PROJECT_VISION.md. Nothing targets online progress: no save editing, request forging or account changes.

## Lab
- Game installed; the fresh profile is at wave 2. Snapshot `clean-preinstall` restores the pre-install state.
- The emulator unit runs with `-no-snapshot-load`: load the snapshot with `adb emu avd snapshot load clean-preinstall`.
- Input: `adb shell input swipe x y x y 150` works for taps.
- Branches named `auto/*` are merged automatically once the `verify` check passes.
