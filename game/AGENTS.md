# Remparts: handoff for the next agent

Original castle-defence game in plain HTML and JavaScript, no dependency, no build step. Own content and art.
It does not use any asset, table, account or server of Grow Castle. Keep it that way unless the owner of that
game provides them himself, in writing, outside a chat claim.

| File | Role |
|---|---|
| `content.js` | heroes, enemies, buildings, skills, items (data only, except skill and building effects) |
| `core.js` | rules and save validation, no DOM |
| `index.html` | drawing, input, local save, sync |
| `server.py` | serves the game and one shared save on a home network |
| `test.js` | rule checks plus a bot playing 150 waves |

Commands: `node test.js` (must pass), `python3 server.py` (or `python3 server.py 0.0.0.0` for the LAN).
The save file is `save.json` next to the server; do not commit it.

Rules to keep: `core.js` stays free of DOM and clock; every new save field is validated in `load`; run the test
after touching a number, it prints waves, defeats and game time (now about 150 waves in two to three hours).

Effects: a new hero or enemy only needs a line in `content.js` (`flies` on an enemy, `ground` on a hero that
cannot hit flyers). A new skill or building also needs its effect in `core.js` (`cast`, or the formulas near
the top). An enemy with `from: Infinity` only appears as a boss.

Next ideas, none built: more than one enemy lane, hero skills, crafting, installable app (needs HTTPS), sound,
a settings screen, offline earnings.
