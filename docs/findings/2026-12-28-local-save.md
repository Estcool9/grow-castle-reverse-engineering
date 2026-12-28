# Local save and Java layer (1.51.12)

## Save

- `DB` holds the player's data as a dictionary of tagged values and writes it with EasySave2.
- The file is in the app's private data directory, so reading it needs root on the device that holds it.
- Checked on a fresh test profile on a rootable lab emulator: the file can be read and decoded into level, castle and unit data.
- The reader is kept private on purpose: a documented format would make save editing easier.

Not verified: wave, gold and crystals (empty on a new profile), and behaviour with a real account.

## Java layer

jadx on the base APK: 12,588 Java files, 119 decompilation errors. Only a handful are under `com.raongames`; the rest is Unity and third-party SDKs. The game logic is in the IL2CPP library.
