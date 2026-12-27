
# Status and handover

Updated: 2026-12-27.

## Verified reverse-engineering baseline
- Grow Castle 1.51.12 / code 459 analyzed statically and installed/launched in the isolated CT107 Android lab. See [static findings](findings/2026-12-27-static-analysis.md).
- Upgrade price formulas recovered for castle, town archers, heroes and workers; castle and archer confirmed in game at level 1 only.
- Wave multipliers for monsters and bosses recovered statically: [wave scaling](findings/2026-12-27-wave-scaling.md), simulator tools/waves.py.
- Branches named auto/* are opened as PRs and merged by the owner's n8n automation when the verify check passes.
- Clean pre-install emulator snapshot clean-preinstall saved and restore-tested (GC-20261227-002). The isolated CT107 guest has the game installed with a fresh test profile.

## Agent-controlled Android environment — CT144
- Private homelab notes describe an Android 12 / redroid LXC with ws-scrcpy, mobile-mcp 1.0.24 and MCPHub server android.
- The documented workflow reads mobile_list_elements_on_screen first and uses mobile_take_screenshot only when semantic extraction is insufficient.
- General element-list and screenshot checks are recorded in the private note; **Grow Castle is not installed/tested in CT144 and no real-account session has been run**.
- See [ACCOUNT_AGENT.md](ACCOUNT_AGENT.md) for the proposed read-only-first observer, structured state contract, token-efficient fallback and human-confirmed change model.
- CT144's unauthenticated LAN web display and privileged container setup are security-sensitive. Keep the display private, verify MCPHub ACL/authentication and firewall scope, and never expose ADB or the display publicly.

## Unknown / not yet validated
- Whether Grow Castle installs/launches reliably on redroid Android 12.
- Whether Grow Castle exposes accessibility labels for Unity game screens.
- Which visible stats can be extracted from semantic elements vs. local OCR.
- Compact account-state adapter and cached delta format.
- Save format, storage location and exact cloud-sync behavior.
- Spawn counts per wave and player-unit damage formulas.
- Which values are server-authoritative vs. client-side.
- Crystal upgrade prices (GetUpgradeCrystal).

## Next priorities
1. Secure and verify CT144's agent access boundary before allowing it to control any logged-in account.
2. Install/launch a legitimate game build on CT144; test the home, hero, unit and item screens read-only, preferably with a non-production profile first.
3. Prove the accessibility-first pipeline; when the tree is empty, test local crop/OCR/vision and return compact JSON rather than screenshots to the main model.
4. Build and validate the versioned state adapter and snapshot-diff interface.
5. Use observed roster/equipment to generate objective-specific build advice; no account changes in this stage.
6. Separately approve and test one reversible hero/leader swap, then verify the exact before/after state.
7. Continue the static backlog: spawn counts, save/cloud paths, combat damage and client/server responsibility.

## Operational caveats
- The CT107 emulator unit runs with -no-snapshot-load; load a snapshot manually only in the isolated lab.
- Never restore old VM/container snapshots over an authenticated live profile or allow concurrent devices to write cloud data.
- Do not store user credentials, account tokens, screenshots or raw account snapshots in the public repository.
- No unattended farming, autoclicker loops, CAPTCHA handling, anti-cheat evasion, purchases, crystal spending, cloud-state rewriting or live service request replay.
