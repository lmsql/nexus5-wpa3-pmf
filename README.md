# Nexus 5 (hammerhead): WPA3, PMF and MAC randomization for LineageOS 24.0

The Nexus 5 came out in 2013, before WPA3 existed. With these changes it can join WPA3 Wi-Fi networks on Android 17.

- **Safer Wi-Fi:** it supports WPA3, and it protects the connection from fake "disconnect" messages (PMF).
- **WPA2 + WPA3 networks:** when a router offers both, the phone used to connect with WPA2, or not at all if the router required PMF. With all the changes below, including the ROM setting, it connects with WPA3. WPA2 networks still work.
- **More privacy:** it shows a different random MAC address to each network, instead of its real one.
- **Newer Wi-Fi firmware:** it uses the newer Cypress firmware (2019) instead of the old Broadcom one (2016).

**Download:** two flashable zips for TWRP, install and restore, are on the [Releases page](https://github.com/lmsql/nexus5-wpa3-pmf/releases/tag/v1.1-beta-24.0).

For LineageOS 23.2, see the [lineage-23.2 branch](https://github.com/lmsql/nexus5-wpa3-pmf/tree/lineage-23.2).

| 5 GHz | 2.4 GHz | ROM |
|---|---|---|
| <img src="screenshots/wpa3-5ghz.png" width="240" alt="Connected with WPA3-Personal on 5 GHz"> | <img src="screenshots/wpa3-2.4ghz.png" width="240" alt="Connected with WPA3-Personal on 2.4 GHz"> | <img src="screenshots/rom.png" width="240" alt="About phone: Nexus 5, Android 17, LineageOS 24.0"> |

## Disclaimer

Use this at your own risk. It is experimental and comes without any warranty. It replaces the kernel and changes system files, so it can leave the phone unable to start, or cause data loss. Make a backup first, and have the ROM zip ready. I am not responsible for any damage.

This is an unofficial project. It is not connected to LineageOS, Google, LG, Broadcom or Cypress, or to the author of the ROM. Please report problems with it here, not in the ROM thread.

## Tested on

- ROM: [LineageOS 24.0 by acroreiser](https://xdaforums.com/t/rom-unofficial-16-qpr2-17-volte-lineageos-23-2-24-0-for-nexus-5-hammerhead.4776691/), Android 17, **build 20261219**
- ROM file: `lineage-24.0-20261219-UNOFFICIAL-hammerhead-signed.zip`
- Kernel: build #30, the one in the zip
- Phone: one Nexus 5 (D821, 16 GB)
- Both zips work, and WPA3 works on 2.4 and 5 GHz, on WPA3-only and WPA3+WPA2 (mixed) networks
- Not tested: any other build, and a full ROM build with the device patch

## Install with TWRP

You need TWRP (`twrp-3.7.0_9-HH.R.17-MADV_WIPEONFORK.img`, from the ROM thread) and the LineageOS 24.0 **build 20261219**. Your apps and files are not touched.

1. Download `nexus5-wpa3-24.0-install.zip` and `nexus5-wpa3-24.0-restore.zip` from the Releases page and copy both to the phone.
2. Start TWRP: turn the phone off, hold **Volume Down + Power**, pick **Recovery mode** with the volume keys and press Power.
3. Recommended: tap **Backup**, select **Boot** and **System**, and swipe.
4. Tap **Install**, choose `nexus5-wpa3-24.0-install.zip` and swipe to confirm.
5. Wait for "Done." If you see "ERROR", read the line: the zip stops, and undoes what it had written.
6. Tap **Reboot System**. Do not wipe anything.

The zip checks the phone and the ROM build, and saves the original firmware and boot image in `nexus5-wpa3-backup` on the internal storage. Keep that folder, and copy it to a computer too.

## Go back

Flash `nexus5-wpa3-24.0-restore.zip` the same way. It needs the `nexus5-wpa3-backup` folder. Without it, flash the ROM zip again.

A ROM update also removes the changes. This zip refuses any other build, so wait for a new version of it.

## Good to know

After the first WPA3 connection, some routers tell the phone to use only WPA3 for that network. If you later switch the router to WPA2 only, forget the network on the phone and add it again.

## Contents

| Path | Content |
|---|---|
| `kernel/` | Patches for [android_kernel_lge_hammerhead](https://github.com/acroreiser/android_kernel_lge_hammerhead), branch `lineage-24.0`, on top of commit `4f152ff8`. Apply in order with `git am` |
| `device/` | Patch for [android_device_lge_hammerhead](https://github.com/acroreiser/android_device_lge_hammerhead), on top of commit `e2a0475`. It adds the Cypress firmware 6.37.39.113 with its license, `pmf=1`, and the settings for WPA3 and the random MAC |
| `zImage-dtb` | The kernel, built from the above with `lineageos_hammerhead_defconfig` |
| `zip/` | Source of the two TWRP zips |
| `screenshots/` | The pictures above |
| `SHA256SUMS.txt` | Checksums of all files |

Use the kernel and device patches together. WPA3 only works with the Cypress firmware 6.37.39.113, not with the Broadcom 6.37.34.43 that is in the ROM now.

## What the zip changes

You only need this section if you want to do it by hand.

1. The kernel. The ramdisk of the ROM stays.
2. Cypress firmware 6.37.39.113, from the device patch, or [cyfmac4339-sdio.bin](https://gitlab.com/kernel-firmware/linux-firmware/-/blob/main/cypress/cyfmac4339-sdio.bin) from linux-firmware.
   It replaces `/system/vendor/firmware/fw_bcmdhd.bin`.
   SHA-256: `c366f88569dab307dc04aca88dabca74b5333fcf5968f5b36ab96a154fb7718e`
   It is three years newer than the one in the ROM (Broadcom 6.37.34.43, May 2016), was built in September 2019 and supports PMF.
3. `wpa_supplicant_overlay.conf`. The only change from the ROM is `pmf=1`.
4. Two settings in the ROM's `WifiOverlay.apk`, both changed to true:
   `config_wifiSaeUpgradeEnabled` and `config_wifi_connected_mac_randomization_supported`

Back up the original files first. A ROM update can undo all of this.

## Changelog

**v1.1** (kernel build #30)
- Connects also to networks that allow only WPA3. The fix is by acroreiser (`kernel/0006`).
- LinkLayerStats is turned off, so its errors no longer flood the log (`0007`, by acroreiser).
- Reconnects on the first try to a WPA3-only network after Wi-Fi is turned off and on (`0008`), and after the router is restarted (`0009`).

**v1.0** (kernel build #26)
- First release for LineageOS 24.0.

## Build

`make ARCH=arm CROSS_COMPILE=arm-none-eabi- lineageos_hammerhead_defconfig zImage-dtb` (gcc 14.2.1).

The zips are on the Releases page, with the full kernel source of build #30. `zip/build.py` makes them.

## Credits

- **acroreiser**, for LineageOS 23.2 and 24.0 on the Nexus 5, plus the WPA3-only fix. All our patches are on top of the `lineage-24.0` trees: https://xdaforums.com/t/rom-unofficial-16-qpr2-17-volte-lineageos-23-2-24-0-for-nexus-5-hammerhead.4776691/
- **z3DD3r**, for the earlier LineageOS work on the Nexus 5
- **Nexmon** (SEEMOO Lab), for the map of functions in the older BCM4339 firmware. We used it to find the same functions in the newer firmware and write the WPA3 patch. No Nexmon code is included: https://github.com/seemoo-lab/nexmon
- The **Linux kernel** developers, for the brcmfmac driver, which showed us how to set up PMF
- **Cypress** (now Infineon), for the 2019 Wi-Fi firmware. It brings PMF to this chip, and the zip includes it unchanged, under its own license
- **TWRP**, for the recovery that installs the zips. We also used it to test the Wi-Fi driver and to read kernel logs
- **LineageOS**, for the Android system that all of this runs on, and everyone credited in the ROM thread

## License

Kernel code: GPL-2.0, like the kernel it changes (see `COPYING`).
The Cypress firmware in the device patch comes with its own license (`LICENCE.cypress`).
