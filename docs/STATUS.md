# Status and handover

Updated: 2026-12-27.

## Verified state
- Lab boots; a controlled emulator service restart reached `sys.boot_completed=1` in 33 s (GC-20261227-002).
- Clean pre-install emulator snapshot `clean-preinstall` saved and restore tested with a marker file (GC-20261227-002).
- `tools/apk_intake.py` works on a system APK of the guest (GC-20261227-003). Not yet run on the game.
- **The game is not installed and no game binary has been analyzed.**

## Blocker
No game artifact. No Google account is signed in to the guest. Needs one of:
1. the owner's own Play-delivered APK set, exported from their phone (preferred);
2. the owner's approval to download 1.51.12 from a public mirror.

## Next, once an artifact exists
1. `python3 -I tools/apk_intake.py FILE --expect-cert-sha1 88:E6:C6:D2:54:2B:2E:F7:07:F5:85:60:31:90:5E:7E:40:A4:C4:74 > report.json` (reference fingerprint: see GC-20261227-001 for how far to trust it).
2. Restore `clean-preinstall`, install, launch. Package install and game launch are separate ABI tests (guest: x86_64 + arm64-v8a translation).
3. Identify engine and persistence layer, then test the cost hypotheses in [findings/community-model.md](findings/community-model.md).

## Caveats
- The emulator unit runs with `-no-snapshot-load`: load the snapshot by hand with `adb emu avd snapshot load clean-preinstall`.
- Hypothesis: a snapshot restore may leave the guest clock behind. Check `date` before any timer or offline-reward experiment.
- Not checked: MCP authentication, firewall rule contents.
