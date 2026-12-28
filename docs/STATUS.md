# Status and handover

Updated: 2026-12-28.

## Coverage, by roadmap phase
| Area | State | Where |
|---|---|---|
| 0-1: package, engine, tables, manifest | done | findings/2026-12-27-static-analysis.md, 2026-12-28-manifest.md |
| 3: upgrade prices | done; castle and archer checked in game | `tools/costs.py` |
| 3: monster scaling and wave contents | done (static); checked at wave 1 | `tools/waves.py`, `wavecount.py` |
| 3: unit base damage, bonus stacking | partial | findings/2026-12-28-damage-events.md, bonus-stacking.md |
| 3: skills, colonies, drops, dungeons | partial | findings/2026-12-28-*.md |
| 2: passive tree, EXP, season, guild, special maps | overview, unverified | findings/2026-12-28-archers-passive-modes.md |
| 4: persistence and services | overview | findings/2026-12-27-systems.md |
| 5: time model and speed button | overview; no local experiment | findings/2026-12-28-game-speed.md |
| 6: simulator and optimizer | first versions, base values only | `tools/sim.py`, `dps.py`, `plan.py`, `skills.py` |
| 7: custom client | not started | |
| 9: version diffing | not started | |

## Next
1. Skill damage and attack-speed bonuses in `dps.py` and `plan.py`.
2. Arrows per shot, number of town archers, passive wave-point table, EXP parameters.
3. Check boss at wave 5 and `sim.py` gold in game (blocked, see Lab).
4. A small local web page over the tools (first step of phase 7).

## Scope
See PROJECT_VISION.md. Nothing targets online progress: no save editing, request forging or account changes.

## Lab
- Game installed; the fresh profile is at wave 2. Snapshot `clean-preinstall` restores the pre-install state.
- The emulator unit runs with `-no-snapshot-load`: load the snapshot with `adb emu avd snapshot load clean-preinstall`.
- Wave 2 stops after one kill behind a dimmed tutorial overlay; a person watching the screen should clear it.
- The terminal host has 2 GB RAM: run one disassembly job at a time.
- The local model is useful for a second reading, but has been wrong about branches twice: check it.
- Branches named `auto/*` are merged automatically once the `verify` check passes.
