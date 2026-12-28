# Email-based account import without screenshots — assessment (2026-12-28)

## Goal

The website should populate the owner's full player profile automatically, without asking for screenshots. Email is the account locator, but it must not be treated as proof of ownership or as a credential.

## Current implementation reviewed

The private website source was reviewed locally on 2026-12-28. It is not part of the public GitHub tree.

- The site has its own site-password session. This is separate from Grow Castle account authentication.
- Account inputs currently include manual fields, a local screenshot reader, a save-file reader and an optional nickname lookup for current-season wave.
- The save-file route invokes a private, read-only local parser.
- The screenshot route invokes a local vision model.
- The nickname route calls the public season API. It does not retrieve the complete player profile.
- There is **no email-based game-account connector** in the current site.

Do not publish the private reader, its schema, raw save samples, account snapshots, device paths or tokens.

## What data can already be read without vision

A private parser for the local Grow Castle save has been built and tested against a fresh lab profile. The website's save reader can produce a structured profile including progression/resource fields, unit levels and decks, equipment, items, runes, passive-tree nodes, skills, workers and colony counts.

Important limitations:
- The save reader is private and intentionally kept out of the public repository.
- The test was a fresh profile. Its wave, gold and crystal values were zero/absent, and a complete advanced/real account has **not** yet been validated.
- The local save is app-private. Reading it requires an authorized local device bridge with access to the app's private data. A normal website cannot read that path on a user's phone by email alone.
- The current rooted lab emulator was rejected by the game with a store-installation warning after sideloading. Do not bypass that check.

## Public API scope

The documented public season endpoint looks up a player by in-game nickname and is used by the community tracker to obtain current-season wave/server-time samples. Its documentation explicitly says the levels used in the tracker's calculations remain in its own local player history; the API does not populate them. It is not a full account-export API.

Reference: https://github.com/miglioDev/grow-castle-progress-tracker/blob/main/DOCUMENTATION.md (section "Player Data and the Wave API").

## Email and account verification

Community reports describe the game's in-client Save/Load flow as selecting the linked email address and then entering a one-time PIN delivered to that mailbox. These are player reports, not a published developer API specification. See:
- https://www.reddit.com/r/GrowCastle/comments/1n21p9u
- https://www.reddit.com/r/GrowCastle/comments/1iaaw8v

An email address by itself is not authentication. A site that accepts only an address and then returns private stats could expose a player's data to anyone who knows their email. A verification code is needed to prove mailbox ownership.

## Recommended no-screenshot architecture

1. The owner chooses **Connect Grow Castle** in the website.
2. The website starts or pairs with a local device companion. It does not request the game's password, email PIN, cookies or cloud tokens.
3. The owner completes the cloud LOAD/verification flow **inside the legitimate Grow Castle client** on a supported device. The verification PIN stays inside that official flow.
4. Once the official client has loaded the cloud save locally, the device companion reads the app-private save through an explicitly authorized local read-only bridge.
5. The private parser converts it to a versioned, sanitized JSON profile. No screenshot or OCR is involved.
6. The owner confirms the preview; the website associates the snapshot with the website's own authenticated user and stores a timestamp/source/version.
7. Refresh uses the same local official-client sync + read-only extraction path. It does not contact the game cloud by impersonating the client.

This design gives the desired automatic site population after the initial official account verification, but it is not "email only": the official ownership proof and a compatible local data bridge are essential.

## Do not implement

- Do not use the email field as the sole authorization check.
- Do not build a website mail relay that requests or collects RAON verification PINs.
- Do not impersonate the production game client or bypass Play Integrity / installation checks to retrieve cloud saves.
- Do not replay captured production requests, edit cloud data or write back to the player's save.
- Do not add a generic arbitrary-email lookup endpoint.
- Do not store mailbox passwords, RAON PINs, session tokens or raw account files on the public web tier.

A direct cloud connector could be reconsidered only if RAON publishes or explicitly authorizes a supported account-data API.

## Required proof before calling this done

- [ ] Verify the official in-game email/OTP LOAD flow on a supported installation (read-only; owner enters the PIN in the official client).
- [ ] Verify the loaded cloud save appears in the device's local app-private storage.
- [ ] Establish a supported, authorized device bridge to read the save without screenshots. If the device does not allow access, stop rather than bypassing protection.
- [ ] Validate the private parser on a non-empty advanced profile, covering gold, crystals, wave, roster, decks, equipment, items, runes, skills and passive tree.
- [ ] Compare the structured profile with the values displayed by the official client.
- [ ] Push only sanitized JSON to the site over an authenticated local bridge; add owner/session isolation, retention and deletion controls.
- [ ] Remove screenshot upload from the primary onboarding path; keep it only as an optional fallback for unsupported devices.

**Conclusion:** the project has a promising screenshot-free extraction component already. The missing piece is a safe, supported way to get the official cloud save onto a local device and let the private reader inspect it. Email alone cannot do that.

## Local companion and synthetic implementation update (2026-12-28)

A first end-to-end software path is now implemented without pretending to solve the official-client access problem:

- The private website copy has a site-only username/password session; a legacy one-user site state can be migrated after the owner re-enters the old **website** password. New account data is stored per website-user key, not in a global shared state file.
- The site issues a random, hashed, five-minute, single-use bearer token scoped to the signed-in website user. The import endpoint accepts only the versioned local-reader source and bounded JSON, records a generated profile ID, revision, extraction/sync timestamps and category availability, and overwrites that user's latest snapshot.
- The site UI displays imported summary values and the details already present in the parser output, refreshes profile status, retains a delete action, and leaves the existing file/screenshot routes available as fallbacks.
- The public repository now contains a generic local companion CLI and synthetic tests. The CLI accepts either an already-obtained local file or uses only ADB's read-only cat command; it runs the private parser supplied from the local machine and sends the sanitized parser JSON over HTTPS. It never authenticates to Grow Castle and never asks for game email/password/PIN.
- The private reader still remains outside the public repository. It now distinguishes absent fields from real zero/empty values for its main top-level data and inventory categories; the site classifies unavailable/partial values rather than treating missing data as verified zero.

Validation completed: private site tests cover the import endpoint, synthetic complete/empty/partial profiles, two-user isolation, replay rejection, repeat sync without duplicate profile records, persistence across site login, deletion and error paths. Companion tests cover JSON shape, large integers, URL/path validation, read-only local file use, temp-file permissions, parser errors and truthful network failure reporting.

Not validated: no real player account was accessed; no official-client cloud LOAD/PIN was performed; no target Android device was connected; no app-private file read permission was demonstrated; no advanced account's parsed values were compared against the in-game UI. The test only establishes the website/companion transport and synthetic data model.

Deployment note: the host's old systemd unit referenced an unavailable path and no Grow Castle web service was installed. A loopback-only test instance may be used for validation; production deployment requires an identified host, an HTTPS reverse proxy/origin and appropriately protected data storage. Do not expose ADB or the local companion endpoint publicly.


## Production website reconciliation — 2026-12-28

The public site is [https://growcastle.est1.dev/](https://growcastle.est1.dev/). A live read-only check on 2026-12-28 found HTTP 200 for GET /, HEAD / returns 404, and GET /api/me reports a configured site password and an unauthenticated caller. The legacy POST /api/save-file, /api/screenshot and /api/live routes are present behind site authentication (unauthenticated requests return 401).

The live production API does **not** contain the profile/token/companion-import routes implemented in the private development copy and documented by the companion branch: GET /api/profile, POST /api/companion-token, and POST /api/companion-import all return 404. Production is therefore not the companion-enabled build. No production login or player import was attempted. The live UI source exposes a site password, nickname/season lookup, screenshot upload and local save-file upload; no game email or PIN field is present.

Hosting was separately checked on the actual Proxmox LXC hosts and in NPM's read-only SQLite metadata. The public deployment is a systemd-managed Node website behind Nginx Proxy Manager/OpenResty; it is not a Coolify application and the deployed app directory is not a Git checkout. See the sanitized [WEBSITE_DEPLOYMENT.md](../WEBSITE_DEPLOYMENT.md) for the public architecture and the private Obsidian project/homelab notes for internal evidence. The original source-sync procedure is not present in the deployed directory, so no production update was made.
