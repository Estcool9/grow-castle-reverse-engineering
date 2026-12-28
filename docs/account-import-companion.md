# Local account import companion

> **Production availability:** the public site at [growcastle.est1.dev](https://growcastle.est1.dev/) is still running the legacy website build as of 2026-12-28. Its profile, token and companion-import API routes return 404. This guide documents the companion and a tested development API contract; it is **not yet a live production workflow**. Do not create a token or send an import until a companion-enabled site release has been deployed and verified. See [WEBSITE_DEPLOYMENT.md](WEBSITE_DEPLOYMENT.md).

## What this does

The companion reads a save file that the owner already has legitimate local access to, calls the private local parser installed outside this repository, and sends a small versioned JSON profile to the website.

It does **not** sign in to Grow Castle, contact RAON cloud services, request an email address, handle a game password or PIN, replay captured requests, change the save, or write to the device. It is not an official RAON integration.

## User flow

1. Install and launch the official Grow Castle client from its supported store on the device.
2. The owner performs the game's own Save/Load flow, including any email verification step, inside the game. Keep the PIN in that client; never type it into this website or companion.
3. Sign in to the website using a separate website username and password. Do not reuse the game's email or credentials.
4. Choose **Prepare local synchronization**. The website creates a temporary, single-use token that expires after five minutes.
5. On the computer with the local reader installed, run the companion command below. Paste the temporary website token only at the hidden terminal prompt.
6. On a confirmed import, the website stores the latest profile for that website account. The profile page refreshes its status automatically; subsequent imports increment the same profile revision instead of creating duplicates.
7. For updates, repeat steps 4–6 after the official client has synchronized the latest save locally.

No website form or endpoint accepts the game's email, password, cloud token or verification PIN.

## Installation and invocation

Requirements: Python 3.10+, Node.js 20+ for the website, the private read-only parser and its support files installed locally, and (only for the device-read path) an authorized Android Debug Bridge installation.

The parser, schema, game tables and account saves are deliberately **not** included in this repository. Supply their locations locally.

### Preferred: read-only ADB bridge

The owner must first establish that ADB already has legitimate permission to read the chosen file. The companion uses only the ADB exec-out cat command; it does not run su, change permissions, remount storage, or enable remote ADB.

```sh
python3 tools/local_sync.py \
  --site https://YOUR-SITE-HOST \
  --serial YOUR-ADB-SERIAL \
  --remote-file /absolute/path/already-readable/by-adb \
  --parser /local/private/readsave.py \
  --account-dir /local/private/account-reader-data \
  --tables-dir /local/game-text-tables
```

If the operating system denies access to app-private data, stop. Do not root, sideload, patch the app, bypass Play Integrity, or loosen Android permissions to make this command work. A production game installation commonly keeps its save in an app-private directory that the ADB shell user cannot read.

### Fallback: an existing local file

Where the owner already has an authorized local copy, the same read-only parser can be used without ADB:

```sh
python3 tools/local_sync.py \
  --site https://YOUR-SITE-HOST \
  --save-file /local/path/to/already-obtained-save.dat \
  --parser /local/private/readsave.py \
  --account-dir /local/private/account-reader-data \
  --tables-dir /local/game-text-tables
```

This fallback still requires the owner to supply a local file; it is not the automatic no-export path.

The terminal prompts for the website's short-lived import token with input echo disabled. Do not put that token in shell history or command-line arguments. The program reports success only after the website explicitly confirms it.

HTTP is accepted only for loopback testing (localhost, 127.0.0.1, ::1). A remote website must use HTTPS. The token is not a game credential, is scoped to the signed-in website user, and is usable once for five minutes.

## Profile format

Version 1 has this outer shape:

```json
{
  "schemaVersion": 1,
  "source": "local-save-read-only",
  "gameVersion": null,
  "extractedAt": "2026-12-28T00:00:00Z",
  "data": {
    "level": null,
    "wave": null,
    "gold": null,
    "units": null,
    "decks": null,
    "details": {
      "equipment": null,
      "items": null,
      "runes": null,
      "orbs": null,
      "orbDecks": null,
      "tree": null,
      "skills": null,
      "workers": null,
      "orcWorker": null,
      "statue": null,
      "colonies": null,
      "extraData": {
        "experience": null,
        "overExperienceRaw": null,
        "monsterResearch": null,
        "costumes": null,
        "bossKills": null,
        "treasureExperience": null,
        "townUnits": null,
        "archerCostume": null,
        "unlockedClasses": null,
        "selectedClassPerDeck": null
      }
    }
  }
}
```

The example shows the *shape* and unavailable/null semantics, not a real player profile or claim that all fields were verified. The parser returns null for values it cannot locate; a valid empty list or zero remains distinct from an absent field. Unknown fields are retained by the site after recursive size/depth/type validation. Integers outside JavaScript's safe integer range are represented as decimal strings to avoid rounding.

The website records a non-sensitive generated profile ID, schema version, optional game version, extraction time, server sync time, revision number and per-category availability (available, partial, unavailable). The latest profile replaces the prior snapshot for that website account. Profile storage is per website user. The delete control removes that user's imported profile and resets that user's linked advice state.

## Tested and untested boundaries

Automated tests cover synthetic profiles, large numbers, partial and empty profiles, malformed JSON, unknown schema versions, repeated imports, persistence, token reuse, deletion and user isolation.

The following have **not** been validated by this code change:

- Any live player account or real Grow Castle email/PIN flow.
- A working official-client cloud sync on the target device.
- ADB read permission for the app-private save on the owner-controlled Android device or another official installation.
- A non-empty advanced profile compared field-by-field with the official game UI.
- The interpretation or completeness of every parser field on current game versions.

The private reader previously had limited fresh-profile observations; wave, gold and crystals were absent/zero in that profile. Treat such fields as unknown until compared to an actual supported-client profile. The reader also preserves additional schema-backed fields (experience, raw over-experience parts, research/costume/boss/treasure counters, in-town units and archer costumes, and unlocked/selected unit classes) without asserting unverified interpretations. No direct account API documented or authorized by RAON was found in the reviewed project evidence; ask RAON for explicit API permission before considering server-side account access.

## Troubleshooting

- **Token expired / already used**: create a new token in the website and rerun the companion.
- **ADB is not installed / no device**: install platform tools locally and connect the owner-controlled device with normal USB debugging consent.
- **ADB permission denied / file not readable**: stop and use only a supported owner-authorized export/bridge. Do not elevate privileges or circumvent app protections.
- **Parser unavailable / file rejected**: verify the private parser, matching schema, game tables and supported game version locally. The private parser does not automatically track all future game updates.
- **Site connection fails**: use the HTTPS origin, check that the site is reachable, and create a fresh token. Network failure is never reported as a successful import.
- **Partial profile**: inspect category availability; absent fields remain null rather than being presented as verified zeros.

## Data handling

The companion writes a temporary local file with mode 0600 and removes it after parsing. The raw save is not uploaded; only the parser's JSON output is sent. The website writes per-user JSON files with mode 0600 under a data directory with mode 0700. Configure that directory outside the public web root, restrict backups, and delete snapshots no longer needed. The site session is separate from the Grow Castle account session.
