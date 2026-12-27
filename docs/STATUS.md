# Status and handover

Updated: 2026-12-27.

## Coverage
| Area | State | Where |
|---|---|---|
| Package, engine, tables | done | findings/2026-12-27-static-analysis.md |
| Upgrade prices | done (static); castle and archer checked at level 1 | same |
| Monster scaling by wave | done (static) | findings/2026-12-27-wave-scaling.md |
| Castle and archer base stats, gold basis | partial | findings/2026-12-27-systems.md |
| Unit damage, skills, crits, resistances | partial | same |
| Wave composition and bosses | partial | same |
| Persistence and services | overview only | same |
| Items, orbs, runes, treasures, colonies, dungeons, guild wars, offline rewards | not started | |

## Verified state
- Game installed in the lab with a fresh profile; clean pre-install snapshot `clean-preinstall` (GC-20261227-002).
- Branches named `auto/*` are opened as PRs and merged by the owner's n8n once the `verify` check passes.

## Next
1. Monster count and boss schedule (`MonsterGenerator`, group shapes).
2. Skill damage by level and the critical hit roll.
3. Items, orbs, runes, treasures.
4. In-game checks of wave multipliers.

## Scope
Documentation only. No save editing, request forging, or changes to online progress.

## Caveats
- The emulator unit runs with `-no-snapshot-load`: load the snapshot by hand with `adb emu avd snapshot load clean-preinstall`.
- Check `date` in the guest after a snapshot restore before any timer experiment.
