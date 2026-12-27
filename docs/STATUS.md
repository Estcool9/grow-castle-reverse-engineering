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
| Unit damage, crits, resistances, gear, attack timing | partial | findings/2026-12-27-crit-items.md, 2026-12-28-*.md |
| Drops and dungeons | overview, unverified | findings/2026-12-28-drops-dungeons-attack.md |
| Time model | overview | findings/2026-12-27-time-and-data.md |
| Persistence and services | overview | findings/2026-12-27-systems.md |
| Guild wars, season and event maps, passive tree | not started | |

## Next
1. Check boss at wave 5 and `sim.py` gold in game (blocked, see Lab).
2. Archer damage, arrows per attack, crit cap, then a damage-per-second model.
3. Re-check drop and dungeon findings in the disassembly.
4. Passive tree, guild wars, event maps.

## Scope
See PROJECT_VISION.md. Nothing targets online progress: no save editing, request forging or account changes.

## Lab
- Game installed; the fresh profile is at wave 2. Snapshot `clean-preinstall` restores the pre-install state.
- The emulator unit runs with `-no-snapshot-load`: load the snapshot with `adb emu avd snapshot load clean-preinstall`.
- Input: `adb shell input swipe x y x y 150` works for taps.
- Wave 2 stops after one kill behind a dimmed tutorial overlay (tried in airplane mode). No instruction text is shown; a person watching the screen should clear it.
- Branches named `auto/*` are merged automatically once the `verify` check passes.
