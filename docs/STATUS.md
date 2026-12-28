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
| 7: advice website | first local version | private deployment; design findings in docs |
| 8: local companion + profile import | synthetic website/companion path implemented and tested; official client/device path unverified | [account import assessment](findings/2026-12-28-account-import.md), [companion guide](account-import-companion.md) |
| 9: version diffing | not started | |

## Website and account-import status
- The private website copy now has a per-user site login, per-user state/profile files, a single-use five-minute import token, a versioned JSON import endpoint, sync revisions, availability status, polling refresh and per-user profile deletion. The screenshot and save-file imports remain fallback paths.
- A public local companion CLI reads only an owner-supplied local save file or uses an already-authorized ADB cat read, invokes the private parser outside Git, and sends only sanitized JSON over HTTPS. It does not authenticate to Grow Castle or handle the game email, password, PIN or cloud tokens.
- The website profile and companion path have been validated with synthetic data, including two-user isolation, repeat sync, large integer strings, empty/partial data, errors, persistence and deletion. This does **not** validate a real Grow Castle account or the official client/device bridge.
- Missing fields are represented as null; the website marks their categories unavailable/partial instead of inventing zeros. The private parser now keeps missing inventory, equipment, rune, orb, worker, tree and related data distinct from valid empty collections, and preserves additional schema-backed counters/raw fields without claiming semantic validation.
- The public season endpoint provides current-season wave/time samples, not the complete account profile. The community tracker keeps player levels in its own local history; that endpoint is not an account-export API.
- No RAON-published or explicitly authorized account-data API was identified in the reviewed material. Community reports of an in-game email PIN are not an API specification. The owner must use any verification only inside the official game.
- The rooted sideloaded lab emulator was rejected with a store-installation warning. Do not bypass it. ADB and CT144 are unavailable in this run; access to app-private data from a supported official installation is unverified.
- The private parser/schema, raw save samples, account snapshots, device-specific files and secrets remain outside the public GitHub repository.

## Phase 8 remaining proof
1. On a supported official installation, the owner performs Save/Load and any email PIN inside the game; verify that the intended cloud profile is locally loaded.
2. On the owner-controlled target device, establish whether ordinary authorized ADB read-only access to the relevant save is permitted. If denied, stop and request a supported export/interface; do not elevate or bypass.
3. With a non-empty test/owner-approved profile, compare each parsed field with the official game UI. In particular validate wave, gold, crystals, decks, equipment, orbs/runes, passive tree, workers, statue and colonies.
4. Only after those checks can the flow be labelled validated for real accounts. Keep the synthetic result and the device/client result reported separately.

## Scope
See PROJECT_VISION.md. Nothing targets online progress: no save editing, request forging or account changes.

## Lab
- Game installed in CT107 lab; the fresh profile is at wave 2. Snapshot `clean-preinstall` restores the pre-install state.
- The emulator unit runs with `-no-snapshot-load`: load the snapshot with `adb emu avd snapshot load clean-preinstall`.
- Wave 2 stops after one kill behind a dimmed tutorial overlay; a person watching the screen should clear it.
- The terminal host has 2 GB RAM: run one disassembly job at a time.
- The local model is useful for a second reading, but has been wrong about branches twice: check it.
- Branches named `auto/*` are merged automatically once the `verify` check passes.
