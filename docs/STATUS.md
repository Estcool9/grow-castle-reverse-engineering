# Status and handover

Updated: 2026-12-27.

## Verified state
- Game 1.51.12 analyzed statically, installed and launched in the lab. See [findings/2026-12-27-static-analysis.md](findings/2026-12-27-static-analysis.md).
- Upgrade price formulas recovered for castle, town archers, heroes and workers; castle and archer confirmed in game at level 1 only.
- Clean pre-install emulator snapshot `clean-preinstall` saved and restore tested (GC-20261227-002). The guest currently has the game installed with a fresh profile.

## Unknown
- Save format, storage location and cloud sync.
- Damage formulas, monster HP and gold scaling by wave.
- What the server decides versus the client.
- Crystal upgrade prices (`GetUpgradeCrystal`).

## Next
1. Wave scaling: trace users of `GameData.Increase` and the monster table.
2. Save format: trace `SerializeExtensions` and `SaveData`.
3. Confirm prices at higher levels after some play on the fresh profile.

## Caveats
- The emulator unit runs with `-no-snapshot-load`: load the snapshot by hand with `adb emu avd snapshot load clean-preinstall`.
- Hypothesis: a snapshot restore may leave the guest clock behind. Check `date` before any timer experiment.
- Not checked: MCP authentication, firewall rule contents.
