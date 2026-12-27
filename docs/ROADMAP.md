# Research roadmap

This is a set of stages and decision gates, not a rigid task list. Follow new evidence wherever it leads, while preserving a coherent record.

## Stage 0 — reproducible baseline
Record package/version/code, signing certificate, APK/split inventory and SHA-256. Record Android image/API, ABI, density, emulator configuration, REA/ADB/tool versions. Confirm restart and ADB reconnect. Create a clean test profile and verify backup/restore.
**Exit:** traceable original artifact and reproducible device baseline.

## Stage 1 — artifact inventory
Map manifest, permissions, activities, services, receivers, providers, DEX count, packages/classes/methods, obfuscation, assets/resources/configuration, native libraries, engine/framework, third-party SDKs and signing identity.
**Exit:** concise architecture inventory with evidence and unknowns.

## Stage 2 — static code/data flow
Trace startup, initialization, save/load and main loop. Identify models for waves, heroes, troops, towers, items, skills and resources. Map upgrade/cost/reward/stat paths, serialization, migrations, balance tables, network clients and feature flags.
**Exit:** core state/data-flow map and prioritized formula questions.

## Stage 3 — controlled runtime observation
Record screen/state transitions and event timing. Observe files, preferences, databases and logs before/after controlled actions. Compare offline/online only when needed. Use snapshots/copies of a disposable profile.
**Exit:** reproducible named experiments linked to artifacts.

## Stage 4 — mechanics and economy
Reconstruct reward, cost, damage, cooldown, probability and scaling formulas. Identify currencies, sinks, sources, caps and progression gates. Test boundaries and competing formula models.
**Exit:** formulas have test cases, inputs, outputs, confidence and exceptions.

## Stage 5 — persistence and service boundaries
Map save ownership, synchronization, conflict handling and migrations. Observe passive request metadata where necessary. Identify offline degradation, ads and billing integrations without attempting purchases or receipt manipulation.
**Exit:** evidence-backed client/server responsibility map.

## Stage 6 — versions and synthesis
Compare package/signature/version metadata. Diff resources, DEX signatures and native libraries before repeating broad analysis. Maintain topic maps and publish only sanitized shareable results.
**Exit:** another investigator can reproduce key findings.

## Initial priority
1. Confirm the current official artifact and signer.
2. Protect the MCP/ADB control plane and validate emulator restart.
3. Build the static package inventory.
4. Identify engine/framework and persistence layer.
5. Trace the core wave/reward/upgrade state flow.
6. Validate one economy or combat formula end-to-end.
