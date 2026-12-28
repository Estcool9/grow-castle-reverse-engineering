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
| 7: advice website | deployed public, password-protected | [website deployment overview](WEBSITE_DEPLOYMENT.md); private runtime |
| 8: screenshot-free account import | parser/companion prototype; official-client/device bridge and advanced-profile validation still outstanding | [account import assessment](findings/2026-12-28-account-import.md) |
| 9: version diffing | not started | |

## Website and account-import status
- Public website: [https://growcastle.est1.dev/](https://growcastle.est1.dev/). It is deployed on a maintainer-operated homelab, fronted by Cloudflare DNS and Nginx Proxy Manager/OpenResty; see [WEBSITE_DEPLOYMENT.md](WEBSITE_DEPLOYMENT.md) for a sanitized architecture and validation notes.
- The deployed site has its own password, separate from a Grow Castle account. The application runtime, private parser and account samples are not published in this repository.
- The site currently supports manual state, optional screenshot reading, local save-file reading and a nickname lookup for current-season wave. Do not describe the nickname API as a full account export.
- The nickname-based public API returns season wave/time samples, not the complete account profile. Unit levels used by the tracker are stored locally by the tracker.
- A private, read-only local-save parser has been tested on a fresh lab profile. It can produce more than screenshot parsing (progression, units/decks, gear, items, runes, skills, passive tree, workers and colonies). A complete advanced account has not yet been validated; some fresh-profile values were empty.
- No direct email-based game account connector exists. Player reports describe a one-time email PIN in the game's own Save/Load flow, but this is not a public developer API.
- Email alone must never authorize access to private player data. The intended path is official in-game cloud load, followed by a local read-only device bridge and structured JSON transfer; no screenshots or OCR needed.
- The rooted sideloaded lab emulator was rejected by the game with a store-installation warning. Do not bypass it. A supported official-client device path is still required.
- The private parser/schema and account samples stay out of public GitHub.

## Next
1. Confirm official email/OTP cloud LOAD on a supported installation, with the owner entering the PIN inside the official game.
2. Prove a safe local device bridge can read the loaded app-private save without bypassing installation/integrity checks.
3. Validate the private reader against a non-empty advanced profile and compare parsed values with the game UI.
4. Validate the local companion/import path against the deployed site and enforce user/session isolation.
5. Keep screenshots optional only as a fallback for unsupported devices.
6. Continue combat model and simulator validation: skill damage, attack speed, arrows per shot, wave points and in-game boss/gold tests.

## Scope
See PROJECT_VISION.md. Nothing targets online progress: no save editing, request forging or account changes.

## Lab
- Game installed in CT107 lab; the fresh profile is at wave 2. Snapshot `clean-preinstall` restores the pre-install state.
- The emulator unit runs with `-no-snapshot-load`: load the snapshot with `adb emu avd snapshot load clean-preinstall`.
- Wave 2 stops after one kill behind a dimmed tutorial overlay; a person watching the screen should clear it.
- The terminal host has 2 GB RAM: run one disassembly job at a time.
- The local model is useful for a second reading, but has been wrong about branches twice: check it.
- Branches named `auto/*` are merged automatically once the `verify` check passes.
