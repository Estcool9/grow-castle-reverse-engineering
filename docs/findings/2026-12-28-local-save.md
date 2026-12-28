# Local save and Java layer (1.51.12, static)

## Save

- `DB` holds the player's data as a dictionary of tagged values and writes it with EasySave2 (`ES2Writer`), then `DB.SaveSafe`.
- `DB.Load` uses `ES2.LoadAll` and reads typed values by tag. A backup can be restored with `DB.TryRestore`.
- `DB.get_FilePath` builds the path from the app's internal data directory (`Phone.get_InternalPath` or `PackageManager.get_DataPath`, plus `/files`), not shared storage.
- So reading the save needs root on the device that holds it. The lab emulator is a production Play image: `adb root` is refused.

Not verified: the file name, whether the file is encrypted, and the list of tags. All need one sample save from a rootable test device.

## Java layer

jadx on the base APK: 12,588 Java files, 119 decompilation errors. Only a handful are under `com.raongames`; the rest is Unity and third-party SDKs. The game logic is in the IL2CPP library.
