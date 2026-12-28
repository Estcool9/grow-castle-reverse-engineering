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
| 7: advice website | public production site verified; currently the legacy single-user build | [public site](https://growcastle.est1.dev/), [deployment record](WEBSITE_DEPLOYMENT.md), [site findings](findings/2026-12-28-advice-site.md) |
| 8: local companion + profile import | companion CLI and synthetic transport tests in GitHub; **not deployed to production**; official client/device bridge unverified | [account import assessment](findings/2026-12-28-account-import.md), [companion guide](account-import-companion.md), [deployment record](WEBSITE_DEPLOYMENT.md) |
| 9: version diffing | not started | |

## Public website and account-import status

- Public website: [https://growcastle.est1.dev/](https://growcastle.est1.dev/). It is the project website for viewing/entering player statistics, receiving upgrade advice, and using the production import options that are actually deployed.
- Production was checked on 2026-12-28: GET / returns HTTP 200; HEAD / returns HTTP 404; TLS validates with the current Let's Encrypt wildcard certificate. GET /api/me reports that a site password is configured and the requester is unauthenticated. Unauthenticated GET /api/state and POST requests to the legacy save-file, screenshot and live routes return HTTP 401.
- Production is the legacy single-user website build: site password login, manually entered values, screenshot reader, local data.dat upload and season-wave lookup by nickname. It does not expose /api/profile, /api/companion-token or /api/companion-import (404), and its deployed server has no per-user profile/session model from the companion branch. Do not tell visitors that automatic companion import is available on the public site yet.
- Production hosting is confirmed as a systemd-managed Node.js application on a Proxmox LXC behind a separate Nginx Proxy Manager/OpenResty reverse-proxy LXC. DNS is managed in Cloudflare; a DNS-only wildcard CNAME routes homelab subdomains to the shared entry point. NPM terminates HTTPS with a Let's Encrypt wildcard certificate and forwards HTTP to the application. Public-safe architecture and operational checks are documented in [WEBSITE_DEPLOYMENT.md](WEBSITE_DEPLOYMENT.md). No private network topology or internal endpoints are published.
- The production application directory is not a Git checkout; no app-specific automated deployment pipeline or Coolify resource was found. The exact original file-sync/update procedure is not evidenced. The service is systemd-enabled and configured to restart on failure/boot.
- The deployed production files differ from the private working website copy used to test the profile-import implementation. Hashes and internal paths remain in private operations evidence, not this public repository. The import UI/API change has **not** been deployed to production.
- Production visual/mobile browser testing, site-login testing with an authorized account, a production profile import, and persistence through a real profile import were not performed. No site credentials or player data were used. A browser tab was not available in the test harness; public HTTP/TLS checks were performed with curl.
- Synthetic website/companion tests from the development copy cover user isolation, short-lived one-use tokens, complete/partial imports, repeat sync, large integers, deletion and restart persistence. The public GitHub branch contains 14 companion tests. The prior private development copy's server suite contains 10 synthetic HTTP tests, but that server code and test file are not in the public repository and are not the code currently running in production.
- No RAON-published or explicitly authorized account-data API was identified. Community descriptions of an in-game email PIN are not an API specification. The owner must use any verification only inside the official game. The companion must only read an already-authorized local save; no root or integrity bypass is part of the design.

## Phase 8 remaining proof
1. Deploy the companion-aware site server/UI to a secured staging environment and pass its tests before scheduling a production release.
2. On a supported official Grow Castle installation, the owner performs Save/Load and any email PIN inside the game; verify that the intended cloud profile is locally loaded.
3. On the owner-controlled target device, establish whether ordinary authorized ADB read-only access to the relevant save is permitted. If denied, stop and request a supported export/interface; do not elevate or bypass.
4. With a non-empty test/owner-approved profile, compare each parsed field with the official game UI. In particular validate wave, gold, crystals, decks, equipment, orbs/runes, passive tree, workers, statue and colonies.
5. Before production rollout, verify per-user isolation, account deletion, HTTPS origin settings, backup/retention, restart recovery, desktop and mobile layout, and the complete local companion workflow against staging. Keep the synthetic result and the device/client result reported separately.

## Scope
See PROJECT_VISION.md. Nothing targets online progress: no save editing, request forging or account changes.

## Lab
- Game installed in the isolated lab environment; the fresh profile is at wave 2. Snapshot `clean-preinstall` restores the pre-install state.
- The emulator unit runs with `-no-snapshot-load`: load the snapshot with `adb emu avd snapshot load clean-preinstall`.
- Wave 2 stops after one kill behind a dimmed tutorial overlay; a person watching the screen should clear it.
- The terminal host has 2 GB RAM: run one disassembly job at a time.
- The local model is useful for a second reading, but has been wrong about branches twice: check it.
- Branches named `auto/*` are merged automatically once the `verify` check passes.
