# Static analysis of Grow Castle 1.51.12 (code 459)

No game code, assets or tables are reproduced here, only measurements and derived formulas.

## GC-20261227-004: artifact
- **Status:** observed. XAPK supplied by the project owner, 76,366,523 bytes, SHA-256 `fef952638d0f5f50f803ff20fa89a382f34a74b69bc46498eb23f86c6e849a2d`.
- Package `com.raongames.growcastle`, minSdk 24, target 36. Splits: base, `arm64_v8a`, `armeabi_v7a`.
- All splits pass apksigner. Publisher SHA-1 matches the reference of GC-20261227-001; SHA-256 `eaf23f5d9ba98885d2553d39f8d6513cffcfb591de496b246ab25a55f19516ed`, RSA 1024. A Google Play source stamp verifies.
- Installs and launches to the main screen on the lab guest (arm64 translation).

## GC-20261227-005: architecture
- **Status:** observed.
- Unity 2022.3.62f2, IL2CPP, metadata v31, not encrypted. Il2CppDumper 6.7.46 works.
- Game code is in `Scripts.dll` (2575 types) and `Plugins.dll`.
- Balance data ships as plaintext JSON TextAssets (units, skills, monsters, items, treasures, orbs, world maps, workers and more; 259 TextAssets in total).
- Sensitive values use obfuscated number types (`XOREnc.*`, CodeStage `Obscured*`).
- Third-party SDKs: Play Billing, Google Ads, Firebase, Unity Ads. RootTools classes are bundled and a `CheatDetector` class exists (behaviour not analyzed).
- Save code: `SerializeExtensions` serializes a `SaveData` type. Format and storage location not analyzed.

## GC-20261227-006: next-upgrade gold price
- **Status:** static (ARM64 disassembly). L is the current level.

| Unit | Price | Method |
|---|---|---|
| Castle | 100·L·min(25, ⌊L/9⌋+1), so 2500·L from L=216 | `Castle.CalcLevelUpPrice` |
| Town archers | L·min(1000, 25·(⌊L/15⌋+1)), so 1000·L from L=585 | `Archer.CalcLevelUpPrice` |
| Heroes/leaders, L ≤ 199 | 250·L·(⌊L/20⌋+1) | `Units.Data.GetUpgradeGold` |
| L 200 to 5000 | 3000·L | same |
| L 5001 to 9999 | 4000·L | same |
| L ≥ 10000 | 5000·L | same |
| Workers | table base price × (1 + 0.2·max(0, level − workerCount)); orcs also × 0.5 | `HumanWorkers`/`OrcWorkers.get_UpgradePrice` |

- `GetUpgradeGold` returns 0 for unit types 2 and 3, and at max level.
- The community asymptotes (see community-model.md) agree; the low-level ramps are new.

## GC-20261227-007: runtime check
- **Status:** observed, one point each. On a fresh profile the buttons show castle L1 = 100 G and archer L1 = 25 G, as predicted.
- Not checked at runtime: any higher level, heroes, workers.

## Reproduce
From a private work directory holding `il2cpp/{libil2cpp.so,dump.cs,script.json}`:
1. `python3 -I tools/il2cpp_index.py il2cpp/dump.cs show Castle`
2. `python3 -I tools/disasm.py il2cpp/libil2cpp.so il2cpp/script.json 'Castle$$CalcLevelUpPrice'` (needs capstone)
3. `python3 -I tools/statics.py GameData.Increase` (gives `SlavePrice = 0.2`)
4. `python3 -I tools/textassets.py data.unity3d OUT` (needs UnityPy)
