# Speed button, 1.51.12

Read in the disassembly of `GameSpeed`.

## GC-20261228-021 (static)
- `get_MaxValue` = `max(2, server buff speed value)`: ×2 is the floor, a server-side buff can raise it.
- `Next` adds 1 while below the maximum, otherwise returns to 1.
- `TrySetValue` also builds a copy of the request clamped to 1–20 and uses it further down (probably for Unity's time scale, not fully traced).
- `get_UnityTimerMultiplier` = `max(1, current speed)`.

For a local experiment, speed lives in one class and one setter. No experiment was built, and nothing here applies to server-owned timers.

A local model's first reading of the same listing said the setter rejects values above 20 and that `Next` stays at the maximum; both are wrong.
