
# Grow Castle — global research vision

**Date:** 2026-12-27  
**Status:** active research objective; coverage is incomplete.

## North-star objective

The account companion is only one part of this project. The primary ambition is to reverse-engineer Grow Castle as completely as evidence and legitimate access permit, then use that understanding to build independent research tools, calculators, simulators, optimizers, offline experiments and potentially a custom local client.

"100%" is a coverage ambition, not a claim that every closed server decision or inaccessible behavior can be recovered. Every subsystem must carry an evidence status and explicit unknowns.

## Research coverage

Build a versioned map of:

1. **Android / Unity client:** package, manifest, components, Unity/IL2CPP architecture, startup, scenes, object models, main loop, rendering, frame pacing, memory and lifecycle.
2. **Data and configuration:** balance tables, assets/resources, serialization schemas, feature flags, save migrations, configuration loading and version differences.
3. **Gameplay:** waves, generation, enemy groups, bosses, difficulty, progression, win/loss conditions, map/world rules and game modes.
4. **Roster and combat:** castle, town archers, heroes, troops, towers, commanders, skills, equipment, items, runes, orbs, treasures, crafting, damage, crits, resistance, cooldowns, buffs and interactions.
5. **Economy:** currencies, sources, rewards, sinks, costs, caps, multipliers, time gates, offline income, autobattle modes, colonies, events and seasonal rewards.
6. **Activities and meta systems:** dragons, dungeons, colonies, guild wars, daily events, achievements, quests, ads, billing and progression unlocks.
7. **Persistence and cloud:** local files, databases, preferences, backup/recovery, cloud sync, conflict resolution, migrations and state ownership.
8. **Network/service boundary:** endpoints and protocols as statically observed, authentication design, request/response purpose, online/offline dependencies, and what the server actually validates. Do not infer server authority from client code alone.
9. **UI and experience:** menus, settings, navigation, accessibility, animation, sound, overlays, ergonomics and information density.
10. **Timing and performance:** simulation clock, render clock, timers, coroutines, fixed-step physics, network time, background/foreground behavior, frame limits and speed controls.

For each topic retain evidence, relevant class/method/table paths, formulas, call/data-flow diagrams, boundary cases, reproducible tests, confidence and unresolved questions.

## Mathematical model, simulator and optimizer

Develop independent tools that can calculate and compare:
- marginal and total upgrade costs and resource requirements;
- hero/team damage, survivability, cooldowns and expected combat output;
- monster/wave difficulty, compositions and boss transitions;
- gold per wave, gold per hour/season, autobattle profitability and investment payback;
- resource bottlenecks, opportunity cost and recommended investment order;
- objective-specific formations (wave push, gold, boss, dragon, colony, damage, survivability, cooldown and low-attention play).

The simulator should be deterministic where inputs permit, versioned by game build, unit-tested against extracted data and checked against observed in-game outcomes. Separate exact recovered formulas from community estimates and hypotheses. An optimizer must state its objective function and constraints; "best" is meaningless without them.

## Game speed ×3 / ×4 and performance research

Study the game's time model before proposing a speed feature. Inspect and, where useful, instrument only an isolated test build/profile:
- Unity scaled time: Time.timeScale, deltaTime and unscaledDeltaTime;
- coroutine waits, WaitForSeconds and realtime timers;
- FixedUpdate, fixedDeltaTime and physics;
- Animator, tweens, particles, audio and animation events;
- frame rate caps, vsync, rendering cost and input latency;
- asynchronous tasks, offline timers, cooldown clocks and progression timers;
- remote/server-owned event time and online synchronization;
- any existing speed-up feature, its configuration, entitlements and code paths.

Keep four concepts separate:
1. **Simulation speed:** game events/waves progress faster.
2. **Presentation speed:** animations/effects play faster.
3. **Client performance:** higher FPS, lower latency, less CPU/GPU/memory use.
4. **Server time:** seasons, rewards, online timers and server-controlled state.

A ×3/×4 proof-of-concept is in scope for an isolated local build, a private sandbox or an independent simulator, provided it does not falsify live progression or affect production services. If the official client gates its speed-up behind a paid entitlement, do not bypass payment, receipt validation, entitlement checks or access controls in the official app. The mechanism may still be studied statically and an analogous local-only feature may be implemented in our own experimental environment.

Do not claim that changing Unity timeScale speeds up server-owned events. A local clock multiplier may produce inconsistent physics, animation, timers or network state; test each subsystem separately.

## Custom client and future tools

Potential deliverables:
- read-only account companion/dashboard;
- roster and equipment explorer;
- build planner and multi-objective optimizer;
- wave/combat/economy simulator;
- formula and balance-table browser;
- local benchmark and version-diff tools;
- experimental local client with denser statistics, better search/filtering, keyboard shortcuts, faster navigation and optional local simulation speed;
- sandbox using synthetic records or an independently implemented game model.

Recommended sequence: start with external read-only tools consuming structured data; then a local simulator; then an experimental client backed by synthetic/local state. Only consider connecting a custom client to official services if an explicitly authorized integration exists and its rules permit it. Do not forge protocol messages, replay production tokens, or edit live account/cloud state.

Do not copy proprietary game source/assets/decompilations into a public client or repository. Publish only original code, generic schemas, sanitized evidence and shareable derived findings.

## Environment roles

- **CT107 / REA:** static reverse engineering, local instrumentation, isolated game profile and repeatable tests.
- **CT144 / redroid:** potential owner-account UI observer and assistant after security, compatibility and cloud-safety checks. Not the general reverse-engineering lab.
- **CT115:** local OCR/vision and extraction pipeline when accessibility data is insufficient.
- **Local scripts:** table parsers, state extraction, formula derivation, test harnesses, simulators and optimizers.
- **GitHub:** original tools, generic schemas, sanitized documentation and reproducible findings.
- **Obsidian:** private environment context, project history, evidence handovers, hypotheses and priorities.
- **Agents:** parallel work on independent questions (static systems, formula reconstruction, UI parser, simulator, performance/time model and audit). Avoid duplicate scans and conflicting edits.

## Coverage scoring

Track each subsystem against these evidence states:
- inventoried;
- data flow/call path traced;
- underlying tables extracted;
- formulas/behavior understood;
- edge cases tested;
- version/build identified;
- runtime result independently checked;
- simulator/tests available;
- server/opaque portion identified and bounded.

A subsystem is not "done" merely because a relevant method name exists. Unknown server behavior remains unknown.

## Boundaries

- Real owner account: read-only by default; any permitted UI action is one-off, explicitly requested and verified.
- Offline sandbox: local data edits, instrumentation, experimental mechanics and speed prototypes are allowed.
- Official live account/services: no currency/receipt/purchase forgery, cloud-state rewriting, ranking/guild manipulation, production request crafting/replay, access to other accounts or bypass of paid entitlements.
- No unattended farming, clicker/macros, CAPTCHA handling, human-like automation or anti-cheat evasion.
- Do not bypass emulator/device-integrity checks; if redroid is refused, use a supported environment.
- Do not redistribute proprietary code, assets, saves, databases or decompiled dumps.

## Immediate high-value tracks

1. Map all extracted TextAssets and core data models by schema and version.
2. Finish the combat and wave model; compare it to controlled local observations.
3. Trace time/speed behavior and identify which clocks are local vs. server-owned.
4. Build a deterministic first-pass simulator and unit-tested cost/economy calculator.
5. Design a custom local client architecture that consumes our own typed state model.
6. Continue CT144 as a separate read-only account companion with semantic-first, low-token observation.
