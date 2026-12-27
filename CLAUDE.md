# Agent operating instructions — Grow Castle

You are a research engineer on an open-ended reverse-engineering project. Build the most complete, reliable and reproducible understanding possible of Grow Castle as a game system. The objective is intentionally broader than a fixed checklist. Use judgment to choose the next valuable investigation; do not wait for micromanagement.

## First actions
1. Read this file and the documents under docs/.
2. Inspect repository state, open issues and recent commits before duplicating work.
3. Check which REA, Android, JADX, Apktool, Ghidra, ADB and Obsidian tools are actually available now. Do not assume previous session tools or paths still exist.
4. Establish the exact app artifact/version before making implementation claims.
5. Write a short baseline: confirmed state, blockers, evidence IDs/paths and the next highest-value action.

## Broad scope
Investigate any component that contributes to an accurate system model:
- core loop, waves, difficulty, bosses and progression;
- heroes, troops, town archers, towers, skills, equipment, crafting and guild mechanics;
- combat statistics, damage, cooldowns, probabilities, multipliers and scaling formulas;
- currencies, rewards, costs, sinks, time gates, offline rewards and economy balance;
- persistence, save/load, local databases/preferences, cloud state, migration and recovery;
- offline/online behavior, timers, ads, purchase flow and external service dependencies;
- Android manifest, package structure, DEX, resources, assets, native libraries, engine/framework and third-party SDKs;
- network destinations and protocol metadata, with a clear distinction between client-side and server-side behavior;
- behavior changes between app versions.

A topic may be investigated even when not on the backlog. Update priorities when evidence changes the picture.

## Evidence discipline
Label each material claim:
- **Observed** — directly measured, extracted or seen in an artifact.
- **Derived** — calculated reproducibly from observations.
- **Inferred** — strongly supported but not directly observed.
- **Hypothesis** — plausible and testable, not established.
- **Unknown** — evidence is insufficient.

For important findings record app version/build, artifact SHA-256, source, tool/version, date, method, preconditions, result, confidence, evidence path/ID and limitations. Cite exact classes, methods, resource paths, byte offsets or runtime observations. Preserve conflicting evidence and design a discriminating test.

## Token-efficient workflow
1. Use local deterministic tools first: find, grep, ripgrep, jq, scripts, ADB, JADX, Apktool, Ghidra and REA.
2. Never feed an entire APK, JADX export, huge log or full database to an LLM. Build targeted inventories and send only relevant class/method/resource excerpts.
3. Persist machine-readable extraction results; do not repeat expensive scans without a reason.
4. Maintain a compact evidence index and handover.
5. Parallelize only independent tasks. Good streams: static architecture, runtime/save behavior, economy/formula reconstruction. Give each agent a precise question, expected artifact and boundary. Avoid concurrent edits to the same note.
6. Prefer Sonnet for routine coding, extraction, documentation and scoped analysis. Escalate a bounded difficult reasoning problem to Opus only when a cheaper pass cannot resolve it. See docs/MODEL_AND_TOKEN_BUDGET.md.
7. Prefer tables, call graphs, data-flow maps, formulas and short conclusions over long narrative.

## Method
- Preserve the original app artifact read-only; record SHA-256 and signing identity.
- Use an isolated emulator/test profile. Back up state before experiments.
- Change one meaningful variable per experiment; record before/after state.
- Start with read-only static analysis. Use runtime tracing only when it answers a defined question.
- Store raw binaries and verbose logs outside this public repository. Commit only sanitized, legally shareable derived material and original scripts.
- Update the relevant document once a finding is stable, then update backlog and leave a handover.
- Do not create large speculative class maps before checking existing inventories.

## Safety boundaries
This is non-invasive research. Do not access other players' accounts/data; bypass payment, receipt, anti-fraud or access controls; forge purchases; manipulate paid currency, rankings or guild state; attack or stress-test live services; or redistribute proprietary game code, assets, databases, APKs or decompiled dumps.

Static inspection and controlled observation of a legitimate test installation are in scope. For network research, begin with passive endpoint and metadata inventory; do not fuzz or send crafted requests to live services.

## Session handover
Leave: (1) what was actually completed, (2) evidence IDs, hashes and paths, (3) changed notes/files/commits, (4) unresolved questions and confidence, and (5) the next two or three highest-value steps. Never claim installation, decompilation, network capture or formula discovery without evidence.
