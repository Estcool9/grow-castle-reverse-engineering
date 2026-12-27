
# Grow Castle — Reverse Engineering Research

An unofficial, evidence-driven study of Grow Castle as a complete system: gameplay, combat, progression, economy, persistence, runtime behavior, client/server boundaries and owner-authorized analysis.

**Not affiliated with or endorsed by RAON GAMES.** This project does not distribute the game, APKs, assets, decompiled source, credentials, save files or other proprietary materials.

## Principles
- Analyze an identified app build and record its package, version, signing identity and SHA-256.
- Separate direct observations, calculations, inferences and hypotheses.
- Prefer reproducible experiments and local analysis tools over speculation.
- Preserve original artifacts; keep raw binaries and verbose logs outside this public repository.
- Never access another player's account or data.
- Do not tamper with paid currency, purchase receipts, rankings, guilds or live services.
- Keep real-account observation read-only by default; require owner confirmation for any permitted one-off reversible UI change.
- Do not build unattended play, farming macros, CAPTCHA bypass or anti-cheat evasion.

## Current status (2026-12-27)
- Grow Castle 1.51.12 / version code 459 is statically analyzed and installed/launched in the isolated CT107 Android lab; see [static findings](docs/findings/2026-12-27-static-analysis.md) and [wave scaling](docs/findings/2026-12-27-wave-scaling.md).
- A separate Android 12 / redroid agent-control environment (CT144) is documented in the private homelab. MCPHub/mobile-mcp can list screen elements and capture screenshots in general tests, but Grow Castle is **not yet installed or tested there**.
- A proposed owner-account companion architecture is documented in [ACCOUNT_AGENT.md](docs/ACCOUNT_AGENT.md). It starts with semantic/accessibility reads, local parsing and compact JSON/diffs; screenshots are a local fallback, not the default model input.
- No real-account login or live cloud operation has been performed in CT144.

## Start here
1. Read CLAUDE.md.
2. Follow docs/ROADMAP.md.
3. Apply docs/EVIDENCE_STANDARD.md.
4. Review docs/INFRASTRUCTURE_REVIEW.md.
5. Read [docs/ACCOUNT_AGENT.md](docs/ACCOUNT_AGENT.md) for the real-account observation/assistance design.
6. Use docs/CLAUDE_PROMPT_FR.md to start a broad, cost-aware research session.

## Scope
Gameplay and wave scaling; heroes, troops, archers and towers; stats and combat formulas; items, crafting and skills; currencies, rewards and costs; progression and time gates; local save formats and cloud synchronization; offline/online behavior; ads and purchase boundaries; Android client architecture, native libraries and third-party SDKs; network metadata and client/server responsibilities; and an owner-authorized assistant that reads the owner's visible progression and proposes bounded formation changes.

## Public/private boundary
Publish methods, sanitized findings, original scripts and reproducible documentation only. Keep APKs, XAPKs, DEX files, decompilations, databases, account screenshots, raw logs, API keys, private network addresses, homelab configuration, player identifiers, account tokens and personal snapshots outside the public repository. Store local environment details in a private note or ignored local file.

## Layout
- CLAUDE.md — persistent instructions for Claude and other coding agents.
- docs/ROADMAP.md — staged plan and exit criteria.
- docs/EVIDENCE_STANDARD.md — evidence and confidence conventions.
- docs/INFRASTRUCTURE_REVIEW.md — sanitized environment assessment.
- docs/ACCOUNT_AGENT.md — owner-account observation, low-token state pipeline and guarded UI assistance.
- docs/RESEARCH_BACKLOG.md — active investigations.
- docs/CLAUDE_PROMPT_FR.md — copy/paste project kickoff.
- docs/MODEL_AND_TOKEN_BUDGET.md — model routing and cost-aware workflow.
- SECURITY.md — safe data handling.
- CONTRIBUTING.md — contribution guidelines.

Open an issue for a research question or reproducible finding. Submit focused pull requests with evidence, tool versions, limitations and a clear change summary.
