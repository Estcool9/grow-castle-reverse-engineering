# Initial research backlog

Keep priorities flexible. Add new work when evidence makes another question more valuable. Current state: [STATUS.md](STATUS.md).

## P0 — trustworthy binary
- [ ] Recheck current Google Play version/code.
- [ ] Obtain the app from an authorized distribution route.
- [ ] Record source, complete APK/split inventory, SHA-256 and signer certificate (tool ready: `tools/apk_intake.py`).
- [ ] Do not use a modified/repacked APK.
- [ ] Confirm ABI coverage and whether the x86_64 guest can execute it.

## P0 — harden and validate the lab
- [ ] Confirm MCP authentication and firewall scope; restrict wildcard listener.
- [x] Inspect actual headless QEMU executable and service environment.
- [x] Validate an emulator service restart in a safe window.
- [ ] Establish disposable test profile and restore procedure (clean pre-install snapshot and restore verified; game profile pending).

## P1 — static inventory after install
- [ ] Export manifest, permissions and component inventory.
- [ ] Count DEX files, packages, classes and methods.
- [ ] Inventory assets, resources, configuration and databases.
- [ ] Identify native libraries, engine/framework and third-party SDKs.
- [ ] Build indexes for strings and method signatures.

## P1 — trace core state
- [ ] Find application entry and game initialization.
- [ ] Trace state load, update and save operations.
- [ ] Locate wave progression and reward code paths.
- [ ] Locate upgrade/cost/stat calculation paths.
- [ ] Identify balance tables and formula constants.

## P2 — validate live behavior
- [ ] Capture clean baseline state.
- [ ] Make controlled, reversible changes in a disposable profile.
- [ ] Compare UI values and local state changes.
- [ ] Validate one cost/reward and one combat formula (claims to test: [findings/community-model.md](findings/community-model.md)).
- [ ] Record offline/online differences only for a defined question.

## P2 — broaden
- [ ] Reconstruct major systems and dependencies.
- [ ] Map save/cloud boundaries, ads and billing integration.
- [ ] Compare future releases with targeted diffs.
