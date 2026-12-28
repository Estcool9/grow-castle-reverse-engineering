# Research backlog

Keep priorities flexible. Add new work when evidence makes another question more valuable. Current state: [STATUS.md](STATUS.md).

## P0: screenshot-free full account import
- [x] Define a versioned sanitized JSON profile with extraction/game metadata, null-vs-empty semantics and safe large integer handling.
- [x] Implement the local companion CLI: owner-provided save input or read-only ADB cat, private parser path, hidden one-time website token prompt, HTTPS-only remote transfer.
- [x] Implement website-side one-time token issuance/consumption, profile revisions, per-user storage, partial availability, persistence and deletion in the private site copy.
- [x] Add synthetic tests for import/update, user isolation, unauthorized access, token replay, deletion, malformed input, missing data and large values.
- [ ] Verify the official in-game Save/Load email + one-time PIN flow on a supported app installation; owner enters the PIN inside the official client.
- [ ] Establish whether a supported, non-elevated read-only device bridge can access the synchronized app-private save. If denied, stop and request an authorized export/API.
- [ ] Validate the private save parser on a non-empty advanced test profile; compare wave, gold, crystals, levels, decks, gear, items, orbs/runes, skills, passive tree and other fields against the official game.
- [ ] Confirm compatibility with the actual deployment environment, HTTPS origin/reverse proxy and mobile browser; deploy only after the external host is identified and secured.
- [x] Keep game PINs, passwords, cloud/session tokens, raw saves and the private parser/schema out of the public website tier and GitHub.
- [x] Keep screenshot and save-file imports as fallback paths while the official client/device path remains unverified.

## P0: trustworthy binary and lab
- [x] Obtain the app (supplied by the owner).
- [x] Record split inventory, SHA-256 and signer certificate.
- [x] Confirm the isolated guest runs it.
- [x] Identify the analyzed build: 1.51.12 / code 459; recheck current official version before a later upgrade.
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

## P1: simulator, optimizer and advice site
- [ ] Finish skill damage and attack-speed modifiers in the simulator.
- [ ] Validate the cost/upgrade advice against an advanced imported account.
- [ ] Add objective-specific formation and investment recommendations only when their inputs are observed or clearly marked unknown.
- [ ] Keep the website's save parser private and read-only; publish only generic JSON schema and tests.

## P2: speed, client and long-term coverage
- [ ] Run a local-only ×3/×4 experiment after the Unity time model is mapped.
- [ ] Build the local custom client on synthetic/local data before considering official integration.
- [ ] Add version-diff tooling and maintain the subsystem coverage matrix.
- [ ] Do not bypass paid entitlements, Play Integrity, game authentication, or anti-cheat; do not automate unattended farming or mutate online accounts.
