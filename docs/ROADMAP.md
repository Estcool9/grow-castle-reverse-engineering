# Research roadmap — full reverse engineering and experimental tooling

This roadmap is intentionally broad. Follow evidence; update priorities as understanding improves. The ambition is near-complete coverage of observable game behavior, not an unsupported claim that inaccessible server internals can be reconstructed.

## Phase 0 — reproducible artifacts and safe lab
Identify exact package/build/signer/hash, split layout, Android image, ABI and toolchain. Preserve original artifacts and a disposable test profile. Keep CT107 (analysis) separate from CT144 (account UI observation).
**Exit:** reproducible artifact inventory and isolated test baseline.

## Phase 1 — client and data architecture
Inventory manifest/components, Unity/IL2CPP, native libraries, classes/methods, scenes, assets, TextAssets, configuration, save models, local storage and third-party SDKs. Map startup and main execution paths.
**Exit:** architecture map, typed data dictionary and evidence index.

## Phase 2 — game systems and state flows
Trace waves, enemies, bosses, castle, archers, heroes, troops, towers, commanders, skills, items, crafting, treasures, orbs, runes, colonies, dungeons, guilds, events, rewards, ads, billing and progression. Map inputs, state transitions, outputs and dependencies.
**Exit:** subsystem coverage matrix and state/data-flow diagrams, with unknown areas marked.

## Phase 3 — formulas, combat and economy
Recover costs, reward sources, caps, wave scaling, monster generation, damage, defense, crits, cooldowns, probabilities, buffs, enemy resistances and income. Extract relevant balance tables. Test boundary levels/waves and exception paths.
**Exit:** versioned formulas, table schemas, unit tests and confidence ratings; compare selected values with controlled in-game observations.

## Phase 4 — persistence and online boundary
Map local save/load/backup/migrations, cloud save/sync/conflict behavior and server-dependent features. Start with static inspection and passive metadata. Determine which values are local, synchronized, server-validated or unknown without crafting requests or altering production state.
**Exit:** evidence-backed client/server responsibility map.

## Phase 5 — time model, speed and performance
Trace simulation time, scaled/unscaled time, coroutine waits, timers, fixed-step physics, animation, rendering, frame limits, async work and server time. Benchmark before/after in an isolated profile.
**Exit:** clock/dependency map and reproducible performance report. Optional ×3/×4 experiment must be local-only and must not change official online progression.

## Phase 6 — simulator and optimizer
Implement independent wave/combat/economy simulation, cost calculators, investment planner and multi-objective roster optimizer. Version models and tables; include tests and compare predictions to observed results.
**Exit:** deterministic, testable research tools with known limitations.

## Phase 7 — custom client and sandbox
Build a local UI or client prototype on our own data model: compact stats, search/filter, build compare, formula inspection, faster navigation and optional local speed control. Start with synthetic/offline state. Connect to official services only where expressly authorized.
**Exit:** useful independent client/sandbox without copying proprietary assets or changing live accounts.

## Phase 8 — owner account companion and full-profile import
Keep the account companion read-only by default. The preferred no-screenshot path is:
1. Owner completes cloud Save/Load and any email one-time PIN **inside the legitimate Grow Castle client** on a supported device.
2. A trusted local device bridge reads the resulting app-private save using a strictly read-only parser; it never sends credentials, PINs or cloud tokens to the website.
3. The bridge sends a versioned, sanitized JSON profile to the authenticated website.
4. The website shows progression, economy, roster, decks, equipment, items, runes, skills and passive-tree data, plus a timestamp and import source.
5. The user confirms the preview before the profile is stored or analysed.

Do not treat an email address alone as authentication. Do not build a web-side email/PIN relay, impersonate the production client, bypass installation/device-integrity checks or call undocumented private cloud endpoints. A supported official account-data API from RAON would be the only basis for a direct server-side connector.

Exit: non-empty advanced profile parsed without screenshots and checked against the official client, with isolated user sessions and no write-back to game/cloud state. The private reader/schema and real account data remain out of the public repo.

## Phase 9 — versions and long-term coverage
Diff new versions at metadata, schema, class-signature, resource and native-library levels. Re-run only affected tests. Maintain a matrix for all systems: inventoried, traced, tables extracted, behavior/formula understood, edge cases tested, runtime checked, simulator available and server-side unknowns bounded.
**Exit:** new agents can reproduce the findings and quickly identify changes between releases.
