# Advice web app (phase 7, first slice)

A small local Node + Python web app over the analysis tools in `tools/`. It tells a player what to upgrade next, for a chosen goal (waves, gold, boss), from the 1.51.12 tables and price formulas already in this repo. No part of it talks to the game servers or edits any save.

## What it does
- Ranks upgrades by goal: cheapest useful spend first, with target level, total cost, waves to farm, and a reason tagged by source (`calcule` = game formula, `estime` = base damage only, `communaute` = player guidance).
- Flags support heroes already at their level cap, available promotions, the next boss, and the HP-weighted element resistances of the waves ahead.
- Account input is read-only and the player's own choice: manual entry, a screenshot read by a local vision model, or a local save file read by a private reader kept out of this repo. A public read-only season endpoint returns the season wave by nickname.

## Boundaries
- No login to the game, no forged client requests, no bypass of the client integrity check. A browser "enter an email, get a code" cloud login was deliberately not built: doing it outside the official client would mean impersonating the client against production and getting past its Play Integrity check, and exposing it openly would turn it into a relay that sends the game's verification mail to arbitrary addresses.
- Served behind a password; account data, the save reader and all infrastructure details stay private and are not in this repo.

## Not yet
- Skill, item and passive-tree modifiers in the damage ranking (base damage only for now).
- Verified reads of a screenshot or save from an advanced account.
