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
| Unit base damage and DPS | base values only | findings/2026-12-28-damage-events.md, `tools/dps.py` |
| Skill value, duration, MP | done (static) | findings/2026-12-28-skills-colonies-gear.md, `tools/skills.py` |
| Colonies | gold formula; workers unverified | same |
| Damage bonuses, crits, gear, resistances | partial | findings/2026-12-27-crit-items.md, 2026-12-28-*.md |
| Drops and dungeons | overview; drop loop re-checked | findings/2026-12-28-drops-dungeons-attack.md |
| Passive tree, EXP, season, guild and special maps | overview, unverified | findings/2026-12-28-archers-passive-modes.md, damage-events.md |
| Time model, persistence, services | overview | findings/2026-12-27-*.md |

## Next
1. How items, passive tree and treasures stack into final damage, so `dps.py` can take bonuses.
2. Skill damage in `dps.py`.
3. Arrows per shot, number of town archers, passive wave-point table, EXP parameters.
4. Check boss at wave 5 and `sim.py` gold in game (blocked, see Lab).

## Scope
See PROJECT_VISION.md. Nothing targets online progress: no save editing, request forging or account changes.

## Lab
- Game installed; the fresh profile is at wave 2. Snapshot `clean-preinstall` restores the pre-install state.
- The emulator unit runs with `-no-snapshot-load`: load the snapshot with `adb emu avd snapshot load clean-preinstall`.
- Wave 2 stops after one kill behind a dimmed tutorial overlay; a person watching the screen should clear it.
- The terminal host has 2 GB RAM: run one disassembly job at a time.
- Branches named `auto/*` are merged automatically once the `verify` check passes.
