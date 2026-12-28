# Grow Castle — Reverse Engineering Research

An unofficial, evidence-driven study of Grow Castle as a complete system: gameplay, combat, progression, economy, persistence, runtime behavior and client/server boundaries.

**Not affiliated with or endorsed by RAON GAMES.** This project does not distribute the game, APKs, assets, decompiled source, credentials, save files or other proprietary materials.

## Live website

The companion/advice website is available at **[growcastle.est1.dev](https://growcastle.est1.dev/)**. It is hosted separately on the project maintainer's self-managed homelab; it is not served by GitHub Pages. See [the sanitized deployment overview](docs/WEBSITE_DEPLOYMENT.md).

## Principles
- Analyze an identified app build and record its package, version, signing identity and SHA-256.
- Separate direct observations, calculations, inferences and hypotheses.
- Prefer reproducible experiments and local analysis tools over speculation.
- Preserve original artifacts; keep raw binaries and verbose logs outside the public repository.
- Never experiment on a production account or another player's data.
- Do not tamper with paid currency, purchase receipts, rankings, guilds or live services.

## Starting status
A local Grow Castle build 1.51.12 / version code 459 was installed and analyzed in the isolated CT107 research environment in December 2026. Findings are recorded under `docs/findings/`. This is the analyzed artifact version, not a guarantee that it remains the latest release; verify the store listing before any new acquisition or runtime test.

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
- docs/WEBSITE_DEPLOYMENT.md — public site URL and sanitized hosting/deployment architecture.
- docs/RESEARCH_BACKLOG.md — initial investigations.
- docs/CLAUDE_PROMPT_FR.md — copy/paste project kickoff.
- docs/MODEL_AND_TOKEN_BUDGET.md — model routing and cost-aware workflow.
- SECURITY.md — safe data handling.
- CONTRIBUTING.md — contribution guidelines.

Open an issue for a research question or reproducible finding. Submit focused pull requests with evidence, tool versions, limitations and a clear change summary.
