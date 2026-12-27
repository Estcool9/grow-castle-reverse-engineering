
# Research backlog

Keep priorities flexible. Add new work when evidence makes another question more valuable. Current state: [STATUS.md](STATUS.md).

## P0: CT144 account-observer safety and proof
- [ ] Verify MCPHub authentication/source ACL and CT144 firewall scope; review the unauthenticated LAN-only ws-scrcpy surface.
- [ ] Confirm ADB is not exposed outside the intended management path.
- [ ] Install a legitimate current game build on CT144 and verify launch on redroid; do not bypass device-integrity or emulator checks.
- [ ] Test semantic element listing on the actual home, hero, unit and item screens (read-only).
- [ ] Check whether Unity screens expose useful accessibility data; record empty/sparse results honestly.
- [ ] Test local screenshot crop + OCR/vision fallback without sending full images to the main model.
- [ ] Define and test compact versioned JSON state + cached changed-field/delta responses.
- [ ] Test first with a separate/low-risk profile; only then ask the owner to sign in interactively if compatibility and cloud risks are acceptable.
- [ ] Keep the real-account observer read-only until the owner explicitly approves a separate one-off reversible-action test.

## P0: trustworthy binary
- [x] Obtain the app (supplied by the owner).
- [x] Record split inventory, SHA-256 and signer certificate.
- [x] Confirm the isolated guest runs it.
- [x] Identify the analyzed build: 1.51.12 / code 459; recheck current official version before a later upgrade.

## P0: isolated lab
- [ ] Confirm MCP authentication and firewall scope; restrict wildcard listener where applicable.
- [x] Inspect QEMU executable and service environment.
- [x] Validate an emulator service restart.
- [x] Clean snapshot and restore.

## P1: static inventory and state model
- [ ] Export manifest, permissions and component inventory into a finding.
- [x] Identify engine, native code and SDKs.
- [x] Index classes and locate balance tables.
- [x] Recover core upgrade price code paths.
- [ ] Finish spawn-count and damage formulas.
- [ ] Trace state load, update, local save and cloud-save code paths.
- [ ] Map client-side network methods statically without sending requests to production.

## P1: account companion and adviser
- [ ] Map actual UI screens to underlying visible stats.
- [ ] Parse hero/leader ownership, levels, promotion and active formation.
- [ ] Parse equipment, skill tree, castle/town archer/worker levels and economy.
- [ ] Add named recommendation objectives: wave push, gold, crystals, boss/dragon/colony, damage/survivability and low-attention play.
- [ ] Require each recommendation to cite observed values and verified formulas; mark unknown inputs.
- [ ] Implement owner-visible proposal and confirmation flow for one-off reversible hero/leader swaps.
- [ ] Verify every action by re-reading the screen; abort on mismatch.

## P2: controlled live behaviour
- [x] Castle and archer price at level 1 in the isolated test profile.
- [ ] Prices at higher levels; heroes and workers.
- [ ] One combat formula.
- [ ] Observe a read-only real-account session only after CT144 security, compatibility and cloud-sync gates pass.
- [ ] Do not add unattended play, farming loops, macro/autoclicker automation, CAPTCHA handling, anti-cheat evasion, paid-currency edits or production cloud writes.
