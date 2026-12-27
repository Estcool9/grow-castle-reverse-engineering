
# Grow Castle account companion — CT144 design

**Status:** architecture proposal; not validated against Grow Castle UI or a real account.  
**Date:** 2026-12-27.

## Purpose

Give an owner-authorized agent a low-token way to inspect the owner's visible progression, explain stats, compare builds and propose hero/leader swaps. Keep real-account observation read-only by default and any permitted change explicit, one-off and verified. This is not an unattended farming bot.

## 1. CT144 environment facts

The private homelab notes describe CT144 as an Android 12 / redroid LXC with redroid, ws-scrcpy and mobile-mcp 1.0.24. MCPHub exposes an Android server with the apps/smart groups and device identifier redroid:5555.

The documented first-choice mobile operations are mobile_list_elements_on_screen (semantic/accessibility information) and mobile_take_screenshot (visual fallback). The private note records successful element listing and screenshot capture in general tests on 2026-12-27. It also explicitly says that no game/APK was installed and no real game screen was tested. CT144 is therefore prepared, but not yet a working Grow Castle companion.

CT107 / REA remains the isolated reverse-engineering and test environment. Keep roles separate: CT107 for static analysis, synthetic/test profiles and reproducible experiments; CT144 for owner-authorized observation after security and compatibility gates.

### CT144 security boundary

The private note describes a privileged LXC with AppArmor unconfined and a LAN-only ws-scrcpy HTTP interface without authentication. Treat this as a sensitive control surface:
- Do not publish ws-scrcpy through a public reverse proxy or expose ADB.
- Prefer the restricted MCPHub route; verify authentication and source ACLs before using a logged-in account.
- Recheck firewall scope and bind addresses before enabling agent access.
- Never put MCP tokens, .env files, account credentials, cookies, cloud tokens or device secrets in GitHub, Obsidian or model prompts.
- Keep an owner-visible stop/disable path and a single explicit device target.

## 2. Companion objectives

Support named objectives rather than a single vague "best build":
1. Wave push / stable progression.
2. Gold income and sustainable net gain.
3. Crystal efficiency and legitimate reward/storage planning.
4. Boss, dragon or colony focus.
5. Damage, survivability or cooldown constraint.
6. Low-attention routine using legitimate in-game options, without unattended clicker loops.
7. A/B comparison of two formations or equipment configurations.

Answer questions about wave, castle/town archer levels, heroes, troops, towers, skills, equipment, items, resources, events, active formation and changes since the last check.

Every recommendation must show its objective, observed current setup, exact proposed swaps, expected benefit, costs/risks, confidence and missing data. Do not claim improvement without a measured or formula-backed reason.

## 3. Token-efficient observation pipeline

**Default: do not send a screenshot to the main reasoning model when structured state is sufficient.**

1. Call mobile_list_elements_on_screen first. Retain only useful text, labels, roles, resource IDs, bounds and selected/enabled states.
2. Parse the semantic tree locally into a compact screen record (home, heroes, units, items, skills, town, wave, event, settings).
3. Cache the latest snapshot locally. Return only requested fields or changed fields since the previous read.
4. If the screen is a Unity/canvas view and the semantic tree is empty or incomplete, take one screenshot locally.
5. Crop/resize only the relevant area and run local OCR or a local vision model on CT115. Return extracted labels, numbers, confidence and coordinates—not the original image—to the main agent.
6. Ask the main model to inspect a screenshot only for a specific unresolved ambiguity. Avoid repeatedly attaching full-screen captures.

### Preliminary local vision results

The private CT115 experiment on 2026-12-27 used ten large targets, including a mock-drawn game screen—not Grow Castle itself. Gemma E2B scored 8/10 (6.9 s median), LFM3-Omni 8/10 (12.5 s), and Qwen4 10/10 (39.5 s; one result manually recounted). These are initial routing hints, not a real-game benchmark. Start with the cheaper local model and escalate only when confidence is inadequate.

### Proposed compact state contract

The adapter should emit a versioned object similar to:

~~~json
{
  "schema_version": 1,
  "observed_at": "ISO-8601",
  "source": "accessibility_tree | local_ocr | local_vision",
  "screen": "home | heroes | units | items | skills | town | event | unknown",
  "completeness": "complete | partial",
  "progression": {
    "wave": null,
    "castle_level": null,
    "town_archer_levels": []
  },
  "economy": {
    "gold": null,
    "white_crystals": null,
    "orange_crystals": null
  },
  "formation": {
    "leader": null,
    "heroes": [],
    "troops": [],
    "towers": []
  },
  "inventory_summary": {},
  "events": [],
  "changed_fields": [],
  "confidence": {}
}
~~~

This is a target schema, not a claim that mobile-mcp already exposes these fields. Every value must retain provenance (screen/element, OCR span or parser rule), timestamp and confidence. Missing values remain null/unknown. Keep real-account snapshots local/private; never commit them.

### Proposed local query interface

- gc.get_overview()
- gc.get_progression()
- gc.get_economy()
- gc.get_roster()
- gc.get_formation()
- gc.get_equipment()
- gc.get_skills()
- gc.get_activity(activity_id)
- gc.diff(previous_snapshot_id)
- gc.propose_loadout(objective)

Return concise records, not raw screenshots or full accessibility dumps. Cache stable data and expose freshness/completeness explicitly.

## 4. Real-account interaction model

### Phase A — read-only
- The owner installs/opens the game and performs any required sign-in interactively.
- Never ask the owner to send passwords, recovery codes, Google credentials, cookies or access tokens.
- Verify app version, launch stability, semantic-tree coverage and cloud-sync behavior first.
- Inspect screens and visible stats only. Do not change formation, upgrade anything or claim rewards.
- Use a separate/low-risk profile for compatibility checks where possible.

### Phase B — coach and plan
- Compare observed roster/inventory with researched game formulas and clearly labelled community hypotheses.
- Present exact proposed additions/removals/leader changes and explain why they match the selected objective.
- Separate reversible formation changes from resource-consuming or irreversible actions.
- The owner chooses and confirms the plan.

### Phase C — single-step assisted changes
- A user-requested, one-off, reversible hero/leader swap may be considered.
- Before acting, display the target and exact action; require a fresh explicit confirmation.
- Execute one action, re-read the screen and verify the formation. Stop if state differs from the plan.
- Never chain ambiguous taps, retry blindly or continue after a failed observation.
- No autonomous farming, repeated clicking, unattended play, CAPTCHA handling, human-like timing, anti-cheat evasion, ranking/guild manipulation, purchase/receipt manipulation or currency edits.
- Do not buy, spend crystals, consume rare items, respec, reset, overwrite cloud saves or change account/security settings.

Public community guidance warns that macros/autoclickers may be bannable. Until official rules and game compatibility are confirmed, keep actions user-initiated and limited to low-risk assistance. Built-in game features may be recommended, but the agent should not run unattended play loops.

## 5. Real-account and cloud-save safeguards

- Redroid is an emulated Android environment. Grow Castle compatibility, Play Integrity behavior, account policy and cloud-sync safety on CT144 are unknown.
- Do not bypass device-integrity checks, emulator detection, anti-cheat or account controls. If the game refuses to run or login is flagged, stop and use a supported physical-device workflow.
- Never restore an old VM/container snapshot over an authenticated live profile or let two devices write cloud state concurrently.
- Do not replay captured requests, manipulate cloud payloads, change server-owned values or write directly to production endpoints.
- Keep a private local audit trail of owner-approved UI actions and before/after observations. Redact player identifiers and tokens from model-visible output.

## 6. Delivery plan

1. **Secure access:** verify MCPHub authentication/source ACLs, CT144 firewall scope and the unauthenticated web-display boundary. Confirm ADB is not exposed.
2. **App readiness:** install a legitimate current build and confirm launch in redroid. Owner signs in interactively. Do not bypass integrity checks.
3. **Observation proof:** test the semantic tree on actual home, hero, unit and item screens. If missing, establish a local crop/OCR/vision fallback.
4. **State adapter:** emit versioned compact JSON and cached diffs; prove repeated reads are consistent and missing fields remain unknown.
5. **Advisor:** use actual observed roster/equipment plus verified formulas for the named objectives.
6. **Guarded controls:** separately approve and test one reversible hero swap; verify exact before/after state.
7. **Expand carefully:** add new read-only screens or one-off reversible actions only after their risks and cloud behavior are tested.

## 7. Unknowns / current non-claims

- Whether Grow Castle installs and launches on CT144 Android 12 redroid.
- Whether Unity game screens expose useful accessibility labels.
- Which stats are accessible and which require local OCR.
- Whether a compact state adapter already exists.
- Whether game/account policy permits use in this environment.
- Whether a hero/leader swap can be safely verified without triggering an unexpected save or spend.
- No CT144 Grow Castle session, real-account login, live cloud operation or gameplay action has been performed as part of this design.

Private infrastructure references: HomeLab/01-Compute/Android-redroid.md and HomeLab/02-Virtualization/LXC-and-VM-Inventory.md. Private IPs, tokens, firewall files and host-level configuration are deliberately omitted.
