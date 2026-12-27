# Grow Castle — Reverse Engineering Research

An unofficial, evidence-driven study of Grow Castle as a complete system: gameplay, combat, progression, economy, persistence, runtime behavior and client/server boundaries.

**Not affiliated with or endorsed by RAON GAMES.** This project does not distribute the game, APKs, assets, decompiled source, credentials, save files or other proprietary materials.

## Principles
- Analyze an identified app build and record its package, version, signing identity and SHA-256.
- Separate direct observations, calculations, inferences and hypotheses.
- Prefer reproducible experiments and local analysis tools over speculation.
- Preserve original artifacts; keep raw binaries and verbose logs outside this public repository.
- Never experiment on a production account or another player's data.
- Do not tamper with paid currency, purchase receipts, rankings, guilds or live services.

## Starting status
The Android test environment boots and ADB sees an emulator. REA CLI can enumerate that device. **Grow Castle is not yet installed or analyzed.** The first milestone is to obtain a legitimate, verifiable app artifact, identify its signer and split layout, then perform a static inventory.

Version 1.51.12 / code 459 (December 2026) was previously seen in public release trackers. Treat it as a lead, not a verified artifact; check Google Play before use.

## Start here
1. Read CLAUDE.md.
2. Follow docs/ROADMAP.md.
3. Apply docs/EVIDENCE_STANDARD.md.
4. Review docs/INFRASTRUCTURE_REVIEW.md.
5. Use docs/CLAUDE_PROMPT_FR.md to start a broad, cost-aware research session.

## Scope
Gameplay and wave scaling; heroes, troops, archers and towers; stats and combat formulas; items, crafting and skills; currencies, rewards and costs; progression and time gates; local save formats and cloud synchronization; offline/online behavior; ads and purchase boundaries; Android client architecture, native libraries and third-party SDKs; network metadata and client/server responsibilities.

## Public/private boundary
Publish methods, sanitized findings, original scripts and reproducible documentation only. Keep APKs, XAPKs, DEX files, decompilations, databases, account screenshots, raw logs, API keys, private network addresses and homelab configuration outside the public repository. Store local environment details in a private note or ignored local file.

## Layout
- CLAUDE.md — persistent instructions for Claude and other coding agents.
- docs/ROADMAP.md — staged plan and exit criteria.
- docs/EVIDENCE_STANDARD.md — evidence and confidence conventions.
- docs/INFRASTRUCTURE_REVIEW.md — sanitized environment assessment.
- docs/RESEARCH_BACKLOG.md — initial investigations.
- docs/CLAUDE_PROMPT_FR.md — copy/paste project kickoff.
- docs/MODEL_AND_TOKEN_BUDGET.md — model routing and cost-aware workflow.
- SECURITY.md — safe data handling.
- CONTRIBUTING.md — contribution guidelines.

Open an issue for a research question or reproducible finding. Submit focused pull requests with evidence, tool versions, limitations and a clear change summary.
