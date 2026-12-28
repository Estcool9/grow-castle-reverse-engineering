# Research backlog

Keep priorities flexible. Add new work when evidence makes another question more valuable. Current state: [STATUS.md](STATUS.md).

## P0: screenshot-free full account import
- [ ] Verify the official in-game Save/Load email + one-time PIN flow on a supported app installation; owner enters the PIN inside the official client.
- [ ] Establish a local read-only bridge that can access the synced app-private save without bypassing installation or device-integrity checks.
- [ ] Validate the private save parser on a non-empty advanced account/profile; compare parsed wave, gold, crystals, unit levels, decks, gear, items, runes, skills and passive-tree fields with the official game.
- [ ] Define a versioned sanitized JSON export and an authenticated local device-to-site transfer.
- [ ] Bind imported snapshots to a separately authenticated website user; do not use an email address alone as proof of ownership.
- [ ] Keep the game PIN, passwords, cloud/session tokens, raw save and private schema out of the website's public tier and GitHub.
- [ ] Remove screenshot reading from the primary onboarding flow; retain it only as an optional fallback.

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
