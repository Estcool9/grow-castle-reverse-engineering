
# Model routing and token-efficient Android/game observation

Reviewed: 2026-12-27.

## Model routing
| Work | Model |
|---|---|
| Small classification, metadata extraction, short summaries | Small/fast model |
| Routine code, targeted JADX interpretation, scripts, docs, state parsing | Medium-cost coding model |
| Difficult architecture synthesis, competing hypotheses, non-trivial formula reasoning, final audit | High-reasoning model |

Choose the lowest-cost model that can produce a verifiable result. Escalate only when a cheap pass leaves a material ambiguity. Keep current provider model IDs and prices in a separate, date-stamped note; check official pricing/model pages before making cost claims.

## Reduce tokens without reducing rigor
1. Build once, query repeatedly: save manifest reports, class/method indexes, string indexes, native-library inventories, resource schemas and UI parsers locally.
2. Retrieval first: search by concept/class/string, inspect callers/callees, extract only relevant methods and small context.
3. Keep a compact evidence ledger. Store long logs and complete decompilation locally; send the model evidence IDs, paths, hashes and short excerpts.
4. Avoid repeated context: stable rules stay in CLAUDE.md; current status goes in a short handover.
5. Use agents selectively for independent tasks; avoid duplicate reconnaissance and shared-file collisions.
6. Escalate with a precise packet: question, competing hypotheses, strongest evidence, counter-evidence and decision required.
7. Stop when evidence is sufficient.

## Android agent: semantic data first, images last
1. Read the accessibility/element tree first and select only relevant text/labels/values.
2. Parse it locally into typed fields (screen, wave, hero levels, formation, resources, inventory, etc.).
3. Cache the last known state with timestamp, provenance and confidence.
4. Return only the requested fields or a diff of changed fields; do not resend the whole tree each turn.
5. If the game uses a canvas and the accessibility tree is empty/incomplete, take a local screenshot, crop/resize the relevant region and run OCR/local vision.
6. Return extracted numbers, labels, coordinates and confidence as compact JSON. Keep the screenshot local and ephemeral.
7. Escalate to a full screenshot delivered to the main multimodal model only when a specific ambiguity cannot be resolved locally.

The private CT144 setup records mobile_list_elements_on_screen as the first read and mobile_take_screenshot as fallback. Actual Grow Castle screens are not tested on CT144. A private CT115 ten-target mock UI test (including a faux game screen) recorded 8/10 for Gemma E2B (6.9 s median), 8/10 for LFM3-Omni (12.5 s) and 10/10 for Qwen4 (39.5 s; one manual recount). These are preliminary local routing observations, not a benchmark of actual gameplay.

## Compact state contract
Prefer one versioned JSON record with:
- observation time and source (accessibility/local OCR/local vision);
- screen name and completeness;
- progression (wave, castle, town archers);
- economy (gold, white/orange crystals);
- formation (leader, heroes, troops, towers);
- inventory/equipment/skills summaries;
- per-field confidence/provenance and changed-field list.

Missing values stay unknown/null. Never invent values from a partial screen. Account identifiers, credentials, cookies, tokens, screenshots and personal snapshots remain local/private.

## Escalation rule
Use the cheap local pass for parsing and standard screens. Ask a stronger vision model only for a difficult target or uncertain OCR. Ask a high-reasoning model only for cross-system recommendations or ambiguous formula/state interpretation. The agent should reason over compact state records, not repeated screenshot pixels.
