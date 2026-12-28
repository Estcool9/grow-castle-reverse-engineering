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

## Public project website

**[growcastle.est1.dev](https://growcastle.est1.dev/)** is the public website for this research project. It provides Grow Castle player-stat entry/import features and advice on what to upgrade next. The currently deployed production build supports the existing site login, manual values, screenshot reading, local save-file upload and a season-wave lookup by in-game nickname. The new local companion import described in this repository is **not yet deployed to production**; see [the deployment and verification record](docs/WEBSITE_DEPLOYMENT.md).

## Starting status
The research environment and game build have been analyzed; this repository contains static findings, calculators, simulation and an owner-operated local companion prototype. Build 1.51.12 / code 459 was analyzed in the lab in December 2026; this is a recorded build, not a claim that it remains the latest release. See [the findings](docs/findings/2026-12-27-static-analysis.md) and [current status](docs/STATUS.md).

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
- docs/WEBSITE_DEPLOYMENT.md — public site, verified hosting architecture, production limits and operational checks.
- docs/EVIDENCE_STANDARD.md — evidence and confidence conventions.
- docs/INFRASTRUCTURE_REVIEW.md — sanitized environment assessment.
- docs/RESEARCH_BACKLOG.md — initial investigations.
- docs/CLAUDE_PROMPT_FR.md — copy/paste project kickoff.
- docs/MODEL_AND_TOKEN_BUDGET.md — model routing and cost-aware workflow.
- SECURITY.md — safe data handling.
- CONTRIBUTING.md — contribution guidelines.

Open an issue for a research question or reproducible finding. Submit focused pull requests with evidence, tool versions, limitations and a clear change summary.
