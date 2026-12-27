# Claude model routing and token budget

Reviewed 2026-12-27. Recheck official Anthropic pages because model availability and prices change.

## Recommended routing

| Work | Model |
|---|---|
| Small classification, metadata extraction, short summaries | Haiku |
| Routine code, JADX interpretation, targeted analysis, scripts, docs, backlog | Sonnet |
| Difficult architecture synthesis, competing hypotheses, non-trivial formula reasoning, final audit | Opus |

Anthropic's 2026-12-21 announcement lists Opus 5.6 at $4/M input tokens and $20/M output tokens, and Sonnet 5.6 at $2/M input tokens and $10/M output tokens on the API. Sonnet is the sensible default for broad, iterative research; route only high-judgment questions to Opus. Claude app/plan usage limits are separate from API per-token prices.

Model IDs:
- claude-opus-5-6
- claude-sonnet-5-6

Official references:
- https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
- https://platform.claude.com/docs/en/models/overview
- https://platform.claude.com/docs/en/models/opus-5-6/overview

## Reduce tokens without reducing rigor
1. Build once, query repeatedly: generate manifest reports, class/method indexes, string indexes, native-library inventories and resource lists locally.
2. Retrieval first: search by concept/class/string, inspect callers/callees, extract only relevant methods and small context.
3. Keep a compact evidence ledger. Store long logs and complete decompilation locally; send evidence IDs, paths, hashes and short excerpts to the model.
4. Avoid repeated context: stable rules stay in CLAUDE.md; current status goes in a short handover.
5. Use agents selectively for independent work (save format vs. wave formula); avoid duplicate reconnaissance and shared-file collisions.
6. Escalate with a precise packet: question, competing hypotheses, strongest evidence, counter-evidence and decision required.
7. Stop when evidence is sufficient.

## Escalation rule
Start with Sonnet at moderate effort for a scoped task. Use Opus only when two careful Sonnet/local-tool passes leave material ambiguity, reasoning spans several subsystems, or a high-impact architecture/formula conclusion is required.

Keep the research objective broad, but each investigation narrow and testable. Do not select the most expensive model just because the project is large.
