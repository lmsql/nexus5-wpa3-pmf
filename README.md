# Nexus 5 (hammerhead): WPA3 (also for the hotspot), PMF and MAC randomization

The Nexus 5 came out in 2013, before WPA3 existed. With these changes it can join WPA3 Wi-Fi networks on Android 13.

- **Safer Wi-Fi:** it supports WPA3, and it protects the connection from fake "disconnect" messages (PMF).
- **WPA2 + WPA3 networks:** when a router offers both, the phone used to connect with WPA2, or not at all if the router required PMF. With all the changes below, including the ROM setting, it connects with WPA3. WPA2 networks still work.
- **WPA3 hotspot:** the phone's own hotspot can use WPA3-Personal or WPA2/WPA3-Personal. WPA2 hotspots work as before.
- **Wi-Fi and Bluetooth together:** Wi-Fi no longer loses packets on 2.4 GHz while Bluetooth searches for devices.
- **More privacy:** it shows a different random MAC address to each network, instead of its real one.
- **Newer Wi-Fi firmware:** it uses the newer Cypress firmware (2019) instead of the old Broadcom one (2016).

**Download:** a flashable zip for TWRP is on the [Releases page](https://github.com/lmsql/nexus5-wpa3-pmf/releases/tag/v1.2-beta-20.0), with a second zip that brings the original files back.

For the newer ROMs, see the [lineage-24.0](https://github.com/lmsql/nexus5-wpa3-pmf/tree/lineage-24.0) (Android 17) and [lineage-23.2](https://github.com/lmsql/nexus5-wpa3-pmf/tree/lineage-23.2) (Android 16) branches.

This is the same code as v1.2 for 23.2 and 24.0, moved to the older kernel of LineageOS 20.0. I tested it on one Nexus 5 (see "Tested on"). Feedback from others is welcome.

## Disclaimer

Use this at your own risk. It is experimental and comes without any warranty. It replaces the kernel and changes system files, so it can leave the phone unable to start, or cause data loss. Make a backup first, and have the ROM zip ready. I am not responsible for any damage.

This is an unofficial project. It is not connected to LineageOS, Google, LG, Broadcom or Cypress, or to the author of the ROM. Please report problems with it here, not to the author of the ROM.

## Tested on

- ROM: LineageOS 20.0 by z3DD3r, Android 13, **build 20231230**, from https://sourceforge.net/projects/hammerhead-lineageos/files/20.0/
- ROM file: `lineage-20.0-20231230-UNOFFICIAL-hammerhead-signed.zip`
- Kernel: build #60, the one in the zip
- Tested on one Nexus 5 (D821, 16 GB), with the install zip on a clean ROM:
  - Wi-Fi on WPA3 networks on 5 GHz and on 2.4 GHz, with a random MAC address
  - Wi-Fi on 2.4 GHz and on 5 GHz while Bluetooth searched for devices
  - the hotspot as WPA3-Personal on 2.4 GHz and on 5 GHz, and as WPA2/WPA3-Personal on 5 GHz, with a BW16 (RTL8720DN) board as the client
- Not tested on a phone: the restore zip (only in an emulated TWRP), Bluetooth audio, several hotspot clients at once, and any other build

## Install with TWRP

You need TWRP (tested with `twrp-3.7.0_9-HH.R.17-MADV_WIPEONFORK.img`) and the LineageOS 20.0 **build 20231230**. Your apps and files are not touched.

1. Download `nexus5-wpa3-20.0-install.zip` and `nexus5-wpa3-20.0-restore.zip` from the Releases page and copy both to the phone.
2. Start TWRP: turn the phone off, hold **Volume Down + Power**, pick **Recovery mode** with the volume keys and press Power.
3. Recommended: tap **Backup**, select **Boot** and **System**, and swipe.
4. Tap **Install**, choose `nexus5-wpa3-20.0-install.zip` and swipe to confirm.
5. Wait for "Done." If you see "ERROR", read the line: the zip stops, and undoes what it had written.
6. Tap **Reboot System**. Do not wipe anything.

The zip checks the phone and the ROM build, and saves the original firmware files and boot image in `nexus5-wpa3-backup` on the internal storage. Keep that folder, and copy it to a computer too.

## Go back

Flash `nexus5-wpa3-20.0-restore.zip` the same way. It needs the `nexus5-wpa3-backup` folder. Without it, flash the ROM zip again.

A ROM update also removes the changes. This zip refuses any other build, so wait for a new version of it.

## Good to know

After the first WPA3 connection, some routers tell the phone to use only WPA3 for that network. If you later switch the router to WPA2 only, forget the network on the phone and add it again.

For the hotspot, choose the security in the hotspot settings: WPA3-Personal, or WPA2/WPA3-Personal if older devices must connect too. Some older devices do not see a hotspot that allows only WPA3. On this ROM, new hotspots start as WPA2/WPA3-Personal.

## Contents

Patches for the 3.4.113 kernel of LineageOS 20.0. The same kernel is used by LineageOS 19.1.
Base: https://github.com/z3DD3r/android_kernel_lge_hammerhead, branch `lineage-20.0`, commit `c802a74b`.

| Path | Content |
|---|---|
| `patches/` | All changes, apply in order with `git am` |
| `kernel.config` | Kernel configuration |
| `zip/` | Source of the two TWRP zips |
| `wpa_supplicant_overlay.conf` | Goes to `/vendor/etc/wifi/` |
| `SHA256SUMS.txt` | Checksums of all files |

## What the zip changes

You only need this section if you want to do it by hand.

1. The kernel. The ramdisk of the ROM stays.
2. Cypress firmware 6.37.39.113, which is in the zip but not in this repository: [cyfmac4339-sdio.bin](https://gitlab.com/kernel-firmware/linux-firmware/-/blob/main/cypress/cyfmac4339-sdio.bin) from linux-firmware.
   It replaces `/system/vendor/firmware/fw_bcmdhd.bin` and, for the hotspot, `fw_bcmdhd_apsta.bin` in the same folder.
   SHA-256: `c366f88569dab307dc04aca88dabca74b5333fcf5968f5b36ab96a154fb7718e`
   It is three years newer than the one in the ROM (Broadcom 6.37.34.43, May 2016), was built in September 2019 and supports PMF.
3. `wpa_supplicant_overlay.conf`. The only change from the ROM is `pmf=1`.
4. Three Wi-Fi settings, all changed to true:
   `config_wifiSaeUpgradeEnabled`, `config_wifi_connected_mac_randomization_supported` and `config_wifi_softap_sae_supported`
   This ROM has no `WifiOverlay.apk`. The settings are inside `ServiceWifiResources.apk`, in `/system/apex/com.android.wifi/priv-app/ServiceWifiResources@TQ3A.230901.001/`, and the zip changes them there.

Back up the original files first. A ROM update can undo all of this.

## Changelog

**v1.2** (kernel build #60)
- First release for LineageOS 20.0. It has everything of v1.2 for 23.2 and 24.0: WPA3 and PMF for Wi-Fi, MAC randomization, WPA3 for the hotspot, and the fix for Wi-Fi packet loss on 2.4 GHz while Bluetooth searches for devices.
- `patches/0001` to `0012` are the same changes as on the other branches. `0013` only lets this older kernel build with a current compiler.

## Build

`make ARCH=arm CROSS_COMPILE=arm-none-eabi- zImage-dtb` (gcc 14.2.1).

Use `lineageos_hammerhead_defconfig`, or `kernel.config`.

The zips are on the Releases page, with the full kernel source of build #60. `zip/build.py` makes them.

## Credits

- **z3DD3r**, for LineageOS 20.0 on the Nexus 5. All our patches are on top of the `lineage-20.0` kernel, and the zip is made for the build of 2023-12-30: https://sourceforge.net/projects/hammerhead-lineageos/
- **acroreiser**, for the WPA3-only fix and the LinkLayerStats fix (`patches/0006` and `0007`), and for the newer LineageOS versions on the Nexus 5, where these changes were made first
- **Nexmon** (SEEMOO Lab), for the map of functions in the older BCM4339 firmware. We used it to find the same functions in the newer firmware and write the WPA3 patches. No Nexmon code is included: https://github.com/seemoo-lab/nexmon
- The **Linux kernel** developers, for the brcmfmac driver, which showed us how to set up PMF
- **hostapd** and **wpa_supplicant** (Jouni Malinen and contributors), which do the WPA3 handshake for the hotspot and for the client
- **Cypress** (now Infineon), for the 2019 Wi-Fi firmware. It brings PMF to this chip, and the zip includes it unchanged, under its own license
- **TWRP**, for the recovery that installs the zips. We also used it to test the Wi-Fi driver and to read kernel logs
- **LineageOS**, for the Android system that all of this runs on, and everyone who worked on the ROM

## License

Kernel code: GPL-2.0, like the kernel it changes (see `COPYING`).
