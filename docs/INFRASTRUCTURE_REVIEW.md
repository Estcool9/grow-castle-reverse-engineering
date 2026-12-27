# Infrastructure review — sanitized summary

Reviewed: 2026-12-27. Hostnames, private addresses, account identifiers and secret configuration are intentionally omitted.

## Verified baseline
- A Debian-based REA environment hosts Android Emulator and REA CLI.
- REA CLI 6.10.1; Android Emulator 37.3.10; ADB Platform Tools 37.0.3; Android 16 / API 36; Google Play x86_64 system image.
- A headless Pixel-profile AVD is configured with 4 vCPU and 4 GiB guest RAM.
- The emulator service is active; Android boot reports complete; ADB sees one online emulator.
- REA's local ADB inventory also sees the emulator and produced an evidence record.
- At the last resource check, the container had approximately 6.8 GiB available memory and 55 GiB free root storage.
- Play Store and Play Services are installed. No Google account is signed in; Grow Castle is not installed.

## Risks and recommendations

### 1. MCP listener scope — high priority
The REA MCP service was observed listening on 0.0.0.0:8765 (all IPv4 interfaces). This is broader than necessary for an internal research control plane.

**Recommendation:** verify authentication and firewall policy; bind to loopback or a dedicated management interface where compatible with the MCP gateway; otherwise allow only the gateway's source. Do not publish the MCP endpoint or expose it to the Internet. Retest authorized connectivity after any change.

ADB's server was observed on loopback only, and the emulator console/ADB ports were also loopback-bound. Preserve this property; never expose ADB publicly.

### 2. Emulator diagnostics — medium priority
The headless QEMU process was running and Android was booted. A separate direct emulator version check emitted a missing libpulse.so.0 loader error. A generic QEMU dependency scan also showed unresolved emulator-bundled libraries when invoked outside its service environment.

This does **not** prove the active headless emulator is broken. Verify the systemd unit's non-secret environment and actual qemu-system headless binary dependencies before relying on manual launches or restarts.

**Recommendation:** test a controlled service stop/start during a maintenance window, then confirm ADB reconnects and Android boot completes. Do not interrupt an active experiment.

### 3. Resource headroom — acceptable for phase one
Current memory and disk headroom are adequate for one emulator and static analysis. Multiple emulators, full Ghidra projects or parallel decompilation may cause contention.

**Recommendation:** start with one AVD, keep large outputs on disk, monitor memory and I/O, and add workers only after measuring the workload. Do not create a second VM/LXC pre-emptively.

### 4. ABI compatibility — unverified
The AVD is x86_64. The candidate release previously identified by third-party trackers was listed as ARM64. The guest has an ARM translation library, but compatibility with the actual game binary has not been tested.

**Recommendation:** inspect the verified APK's ABI split/native libraries first. Treat successful package installation and successful gameplay launch as separate tests.

### 5. REA integration
REA CLI can enumerate the emulator. Some direct tool-bridge calls have returned internal errors although the local REA service/CLI is operational.

**Recommendation:** use the verified local CLI/SSH route as fallback, preserve REA evidence IDs, and troubleshoot the remote tool bridge separately.

## Overall assessment
The environment is ready for **artifact acquisition and initial static analysis**, not yet for game reverse engineering itself. Emulator and REA-to-ADB work. The project is blocked on obtaining and verifying the app artifact. Resolve the broad MCP bind and validate the headless-emulator restart path before long-running work.
