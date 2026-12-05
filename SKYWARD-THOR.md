# Skyward Thor

A single-game Peanuts Native build for Skyward Sword HD 1.0.1 on the AYN Thor. The APK carries the Android runtime and the [Skyward Sword companion](https://github.com/igawa6/eden-duo-companions/tree/main/packages/SkywardSwordHD). Each player supplies their own game and prepares it on their Thor.

## Play

Complete Peanuts' first-run setup with your own console files. Select the base game and its 1.0.1 update, open the game page, and tap **Build**. Leave **Install the companion** on. The build installs the bundled companion on a Thor with its second display active. Launch the game and choose button-only controls if the game asks.

| Action | Thor control |
| --- | --- |
| Move | Left stick |
| Slash | Flick the right stick or swipe the lower screen with the sword drawn |
| Stab | Press the right stick or tap the round map with the sword drawn |
| Look around | Hold L and move the right stick. The lower L corner also toggles camera lock. |
| Shield bash | Tap the shield corner with a shield equipped |
| Change active item | Tap Gear, then drag the item onto the hub |
| Open the pouch or full map | Tap Bag or Map |

The default console mode is Handheld. Physical controls stay active alongside the touch companion. Personal mappings remain available in game settings.

## Build the player

Use a full checkout and the upstream [Android build prerequisites](android/README.md) on a supported build host. Prepare the native packer with [the on-device build guide](android/ONDEVICE.md). On Linux, use `peanuts/scripts/ondevice-stage.sh <work-dir>`. Set `NX_PACK_STAGE` to the absolute path of the resulting `stage` directory.

Run `python3 peanuts/scripts/build-skyward-thor.py` from the repository root. The script verifies the upstream companion by SHA-256 and Gradle checks it again before packaging. For a local copy, add `--companion path/to/package.dsmod.zip`. The resulting development APK is `android/app/out/nxnative-android-peanuts.apk`. Its application ID is `dev.nxnative.android.skywardthor`.

The runtime and companion are GPL-3.0-or-later. Companion release and corresponding source: [igawa6/eden-duo-companions, skyward-sword-hd-1.0.1](https://github.com/igawa6/eden-duo-companions/tree/skyward-sword-hd-1.0.1).
