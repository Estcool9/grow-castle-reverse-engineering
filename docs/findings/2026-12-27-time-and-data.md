# Time model and data tables, 1.51.12

## GC-20261227-018: clocks (coding agent, not re-checked)
- `GameSpeed` drives both Unity `Time.timeScale` and a visual delta time. The built-in speed button cycles from 1 to a maximum of at least 2, which server buffs can raise.
- Battle logic has its own `BattleClock`, stepped from `FixedUpdate`; faster speeds take more battle steps, with a per-update cap of 3.
- Some timers ignore time scale (`unscaledTime`), and at least one helper reads the device wall clock. Server time is parsed separately for online features.

## GC-20261227-019: balance table schemas (observed)
| Table | Rows | Main fields |
|---|---|---|
| Units | 289 | code, type, class, element, damage, attack speed, range, price |
| Skills | 224 | cooldown, base value, value per level, max, duration, MP cost |
| Monsters | 52 | HP, speed, damage, attack speed, range, exp, gold, wave, interval |
| Items / ItemStats | 95 / 122 | slot, drop rate; min, max, upgrade per value, max level |
| ItemUpgrades | 100 | gold and dark crystal per grade and level |
| Treasures / Orbs | 45 / 36 | max level, stat scaling; min and max roll |
| Dungeons | 10 | bosses, boss delay, defense, contracts |
| WorldMaps | 616 | defense, type, zone, time, base value, value per level |
