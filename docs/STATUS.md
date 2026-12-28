# Status and handover

Updated: 2026-12-28.

## Coverage
| Area | State | Where |
|---|---|---|
| Package, engine, tables | done | findings/2026-12-27-static-analysis.md |
| Upgrade prices | done; castle and archer checked in game | same, `tools/costs.py` |
| Monster scaling by wave | done (static) | findings/2026-12-27-wave-scaling.md, `tools/waves.py` |
| Wave contents (normal, extra, champion, boss) | done (static); checked at wave 1 | findings/2026-12-27-wave-count.md, 2026-12-28-wave-schedule.md |
| Offline wave totals (HP, gold, EXP) | first version, no bonuses | `tools/sim.py` |
| Skill value, duration, MP | done (static) | findings/2026-12-28-skills-colonies-gear.md, `tools/skills.py` |
| Colonies | gold formula; workers unverified | same |
| Archers, crits, gear, resistances | partial | findings/2026-12-27-crit-items.md, 2026-12-28-archers-passive-modes.md |
| Drops and dungeons | overview; drop loop re-checked | findings/2026-12-28-drops-dungeons-attack.md |
| Passive tree, EXP, season and guild modes | overview, unverified | findings/2026-12-28-archers-passive-modes.md |
| Time model | overview | findings/2026-12-27-time-and-data.md |
| Persistence and services | overview | findings/2026-12-27-systems.md |
| Hero and tower damage, event maps | not started or partial | |

## Next
1. Hero and tower damage and attack speed, then a damage-per-second model.
2. Arrows per shot, number of town archers, passive wave-point table, EXP parameters.
3. Check boss at wave 5 and `sim.py` gold in game (blocked, see Lab).

## Scope
See PROJECT_VISION.md. Nothing targets online progress: no save editing, request forging or account changes.

## Lab
- Game installed; the fresh profile is at wave 2. Snapshot `clean-preinstall` restores the pre-install state.
- The emulator unit runs with `-no-snapshot-load`: load the snapshot with `adb emu avd snapshot load clean-preinstall`.
- Wave 2 stops after one kill behind a dimmed tutorial overlay; a person watching the screen should clear it.
- The terminal host has 2 GB RAM: run one disassembly job at a time.
- Branches named `auto/*` are merged automatically once the `verify` check passes.
