# Nexus 5 (hammerhead): WPA3 (also for the hotspot), PMF and MAC randomization for LineageOS 24.0

The Nexus 5 came out in 2013, before WPA3 existed. With these changes it can join WPA3 Wi-Fi networks on Android 17.

- **Safer Wi-Fi:** it supports WPA3, and it protects the connection from fake "disconnect" messages (PMF).
- **WPA2 + WPA3 networks:** when a router offers both, the phone used to connect with WPA2, or not at all if the router required PMF. With all the changes below, including the ROM setting, it connects with WPA3. WPA2 networks still work.
- **WPA3 hotspot:** the phone's own hotspot can use WPA3-Personal or WPA2/WPA3-Personal. WPA2 hotspots work as before.
- **Wi-Fi and Bluetooth together:** Wi-Fi no longer loses packets on 2.4 GHz while Bluetooth searches for devices.
- **Enhanced Open (OWE):** it can join open networks that encrypt the traffic without a password. Client support by acroreiser.
- **Passpoint (Hotspot 2.0):** turned on, so Android can recognise such networks and join them by itself. Experimental: tested only with our own test hotspot.
- **More privacy:** it shows a different random MAC address to each network, instead of its real one.
- **Newer Wi-Fi firmware:** it uses the newer Cypress firmware (2019) instead of the old Broadcom one (2016).

**Download:** two flashable zips for TWRP, install and restore, are on the [Releases page](https://github.com/lmsql/nexus5-wpa3-pmf/releases/tag/v1.3-beta-24.0).

For LineageOS 23.2 (Android 16) and LineageOS 20.0 (Android 13), see the [lineage-23.2](https://github.com/lmsql/nexus5-wpa3-pmf/tree/lineage-23.2) and [lineage-20.0](https://github.com/lmsql/nexus5-wpa3-pmf/tree/lineage-20.0) branches.

| 5 GHz | 2.4 GHz | ROM |
|---|---|---|
| <img src="screenshots/wpa3-5ghz.png" width="240" alt="Connected with WPA3-Personal on 5 GHz"> | <img src="screenshots/wpa3-2.4ghz.png" width="240" alt="Connected with WPA3-Personal on 2.4 GHz"> | <img src="screenshots/rom.png" width="240" alt="About phone: Nexus 5, Android 17, LineageOS 24.0"> |

## Disclaimer

Use this at your own risk. It is experimental and comes without any warranty. It replaces the kernel and changes system files, so it can leave the phone unable to start, or cause data loss. Make a backup first, and have the ROM zip ready. I am not responsible for any damage.

This is an unofficial project. It is not connected to LineageOS, Google, LG, Broadcom or Cypress, or to the author of the ROM. Please report problems with it here, not in the ROM thread.

## Tested on

ROM: [LineageOS 24.0 by acroreiser](https://xdaforums.com/t/rom-unofficial-16-qpr2-17-volte-lineageos-23-2-24-0-for-nexus-5-hammerhead.4776691/), Android 17.

**v1.3**, on one Nexus 5 with **build 20261221**. The kernel version ends in `g6c921c9bd6a` (Settings, About phone, Android version). Some of these tests ran on test builds from the same day, which differ only in `0021` and in log lines:

- WPA3 on 2.4 and 5 GHz, also after Wi-Fi is turned off and on, and when the phone changes between two saved networks
- OWE with an ESP32 access point on 2.4 GHz: 2 of 2 joins with the release kernel, and 8 of 8 with the build before it. When a join was interrupted, the next one worked
- Wrong and right WPA3 passwords, see the changelog
- WPA2: joined a WPA2 hotspot, ping 10 of 10
- As a hotspot with WPA3-Personal: another Nexus 5 joined with WPA3, ping 20 of 20
- An access point that stopped answering during the WPA3 join: the join failed, and the password was not shown as wrong
- In TWRP: the install zip, the install zip a second time, and the restore zip. After the restore, all files and the boot image were the same as the original ones. Android shows Passpoint as supported after the install

**v1.2**, on another Nexus 5 (D821, 16 GB) with **build 20261219**. This code is also in v1.3:

- WPA3-only and WPA3+WPA2 (mixed) networks on 2.4 and 5 GHz
- As a hotspot: WPA3-Personal and WPA2/WPA3-Personal on 2.4 and 5 GHz. The clients were an Android phone, a Windows laptop, an ESP32 and a BW16 (RTL8720DN) board. On WPA2/WPA3, clients that only know WPA2 connect too. Two clients stayed connected together for 15 minutes
- Wi-Fi keeps working on 2.4 GHz while Bluetooth searches for devices, as a client and as a hotspot. Bluetooth audio stays clean

**Not tested:** v1.3 on a phone with the build 20261219, or over v1.2 (both passed only in an emulated TWRP), internet sharing through the hotspot with mobile data (no SIM), and a full ROM build with the device patch.

## Install with TWRP

You need TWRP (`twrp-3.7.0_9-HH.R.17-MADV_WIPEONFORK.img`, from the ROM thread) and the LineageOS 24.0 **build 20261219 or 20261221**. Your apps and files are not touched.

1. Download `nexus5-wpa3-24.0-install.zip` and `nexus5-wpa3-24.0-restore.zip` from the Releases page and copy both to the phone.
2. Start TWRP: turn the phone off, hold **Volume Down + Power**, pick **Recovery mode** with the volume keys and press Power.
3. Recommended: tap **Backup**, select **Boot** and **System**, and swipe.
4. Tap **Install**, choose `nexus5-wpa3-24.0-install.zip` and swipe to confirm.
5. Wait for "Done." If you see "ERROR", read the line: the zip stops, and undoes what it had written.
6. Tap **Reboot System**. Do not wipe anything.

The zip checks the phone and the ROM build, and saves the original firmware files and boot image in `nexus5-wpa3-backup` on the internal storage. Keep that folder, and copy it to a computer too.

## Go back

Flash `nexus5-wpa3-24.0-restore.zip` the same way. It needs the `nexus5-wpa3-backup` folder. Without it, flash the ROM zip again.

A ROM update also removes the changes. This zip refuses any other build, so wait for a new version of it.

## Good to know

After the first WPA3 connection, some routers tell the phone to use only WPA3 for that network. If you later switch the router to WPA2 only, forget the network on the phone and add it again.

If a WPA3 access point does not answer, the phone cannot know that the password is wrong. While another saved network is in range, it goes back to that one, sometimes after a second try about 11 seconds later. If that happens, choose the network again.

For the hotspot, choose the security in the hotspot settings: WPA3-Personal, or WPA2/WPA3-Personal if older devices must connect too. Some older devices do not see a hotspot that allows only WPA3.

## Contents

| Path | Content |
|---|---|
| `kernel/` | Patches for [android_kernel_lge_hammerhead](https://github.com/acroreiser/android_kernel_lge_hammerhead), branch `lineage-24.0`, on top of commit `4f152ff8`. Apply in order with `git am` |
| `device/` | Patches for [android_device_lge_hammerhead](https://github.com/acroreiser/android_device_lge_hammerhead), branch `lineage-24.0`, on top of commit `7a20269`. `0001` adds the Cypress firmware as the hotspot firmware, and the setting for the WPA3 hotspot. The ROM tree has both of these now. `0002` turns Passpoint on |
| `zImage-dtb` | The kernel of v1.3, built from `kernel/0001` to `0021` with `lineageos_hammerhead_defconfig` |
| `zip/` | Source of the two TWRP zips |
| `screenshots/` | The pictures above |
| `SHA256SUMS.txt` | Checksums of all files |

Use the kernel and device patches together. WPA3 only works with the Cypress firmware 6.37.39.113, not with the Broadcom 6.37.34.43 of the build 20261219. The build 20261221 already has it for the client side. The WPA3 hotspot needs it also as the hotspot firmware.

## What the zip changes

You only need this section if you want to do it by hand.

1. The kernel. The ramdisk of the ROM stays.
2. Cypress firmware 6.37.39.113, from the device patch, or [cyfmac4339-sdio.bin](https://gitlab.com/kernel-firmware/linux-firmware/-/blob/main/cypress/cyfmac4339-sdio.bin) from linux-firmware.
   It replaces `/system/vendor/firmware/fw_bcmdhd.bin` and, for the hotspot, `fw_bcmdhd_apsta.bin` in the same folder.
   SHA-256: `c366f88569dab307dc04aca88dabca74b5333fcf5968f5b36ab96a154fb7718e`
   It is three years newer than the one in the ROM (Broadcom 6.37.34.43, May 2016), was built in September 2019 and supports PMF.
3. `wpa_supplicant_overlay.conf`. The only change from the ROM is `pmf=1`.
4. Three settings in the ROM's `WifiOverlay.apk`, all changed to true:
   `config_wifiSaeUpgradeEnabled`, `config_wifi_connected_mac_randomization_supported` and `config_wifi_softap_sae_supported`
5. A new file, `/system/vendor/etc/permissions/android.hardware.wifi.passpoint.xml`. It tells Android that the phone has Passpoint.

On the build 20261221, points 3 and 4 and the client firmware are mostly there already. The zip then changes only the kernel, the hotspot firmware and `config_wifi_softap_sae_supported`, and adds the Passpoint file.

Back up the original files first. A ROM update can undo all of this.

## Changelog

**v1.3** (kernel `g6c921c9bd6a`)
- New: joins open networks with encryption (OWE, "Enhanced Open"). The client support is by acroreiser (`kernel/0013`), who tested it on 5 GHz.
- OWE with slow access points: the Wi-Fi firmware waits only 310 ms for the answer, and some access points need longer to compute their key. It now waits up to about 2 seconds, only for OWE (`0020`). Without this, our ESP32 access point, which answers after about 1 second, could not be joined. We have not tested OWE on 5 GHz, with other access points, or on networks that offer OWE and open Wi-Fi together (transition mode).
- Fixed: a WPA3 access point that did not answer looked like a wrong password. Now only a password that the access point refused is shown as wrong (`0015`, `0016`).
- Changed: each step of the WPA3 exchange has its own time limit, and the phone listens longer for the answer to the password check (`0018`, `0019`).
- New: when a WPA3 access point leaves the password check without an answer, the phone starts the exchange once more in the same join (`0021`). We saw the silence in 2 of 53 exchanges with a wrong password. The second exchange got the answer in one of them. In the other, the access point stayed silent again, and Android's own next try got it. All 52 wrong passwords were shown as wrong, and the right one joined 10 of 10 times. This was one router, with a test build that also wrote log lines. If the second exchange has no answer either, Android does not say that the password is wrong. See "Good to know".
- New: Passpoint (Hotspot 2.0) is turned on. The zip tells Android about it, for a ROM build there is `device/0002`. The questions to the access point (ANQP) work also while the phone is connected with PMF (`kernel/0014`), and do not wait for a search for Wi-Fi Direct devices (`0017`). Tested: with a Passpoint profile, Android asked a test hotspot on 2.4 GHz and recognised it as its home network, also while connected with WPA3. It then joined by itself, 3 of 3 times, with WPA2-Enterprise (EAP-TTLS). This was our own test hotspot on another Nexus 5, after we corrected one wrong byte in what that hotspot sent. Not tested: a real Passpoint network, other login types, and the questions to the PMF network that the phone is connected to.
- The install zip accepts the ROM builds 20261219 and 20261221, and can be flashed over v1.2.

**v1.2** (kernel build #54)
- New: WPA3 for the phone's own hotspot, as WPA3-Personal or WPA2/WPA3-Personal (`kernel/0011`). The hotspot now uses the Cypress firmware too.
- Fixed: the hotspot was shown as on, but did not transmit, after Android had given it a random MAC address. This was a bug of the earlier versions (`0010`).
- Fixed: on 2.4 GHz, Wi-Fi could lose most of its packets while Bluetooth searched for devices, for example with the Bluetooth settings open. This came with the newer Wi-Fi firmware, so it was also in the earlier versions (`0012`).
- The install zip can be flashed over v1.1.

**v1.1** (kernel build #30)
- Connects also to networks that allow only WPA3. The fix is by acroreiser (`kernel/0006`).
- LinkLayerStats is turned off, so its errors no longer flood the log (`0007`, by acroreiser).
- Reconnects on the first try to a WPA3-only network after Wi-Fi is turned off and on (`0008`), and after the router is restarted (`0009`).

**v1.0** (kernel build #26)
- First release for LineageOS 24.0.

## Build

`make ARCH=arm CROSS_COMPILE=arm-none-eabi- lineageos_hammerhead_defconfig zImage-dtb` (gcc 13.2.1 for v1.3, 14.2.1 before).

The zips are on the Releases page, with the full kernel source of v1.3. `zip/build.py` makes them.

## Credits

- **acroreiser**, for LineageOS 23.2 and 24.0 on the Nexus 5, plus the WPA3-only fix and the client support for OWE. Thank you! All our patches are on top of the `lineage-24.0` trees: https://xdaforums.com/t/rom-unofficial-16-qpr2-17-volte-lineageos-23-2-24-0-for-nexus-5-hammerhead.4776691/
- **z3DD3r**, for the earlier LineageOS work on the Nexus 5
- **Nexmon** (SEEMOO Lab), for the map of functions in the older BCM4339 firmware. We used it to find the same functions in the newer firmware and write the WPA3 patches. No Nexmon code is included: https://github.com/seemoo-lab/nexmon
- The **Linux kernel** developers, for the brcmfmac driver, which showed us how to set up PMF
- **hostapd** and **wpa_supplicant** (Jouni Malinen and contributors), which do the WPA3 handshake for the hotspot and for the client
- **Cypress** (now Infineon), for the 2019 Wi-Fi firmware. It brings PMF to this chip, and the zip includes it unchanged, under its own license
- **TWRP**, for the recovery that installs the zips. We also used it to test the Wi-Fi driver and to read kernel logs
- **LineageOS**, for the Android system that all of this runs on, and everyone credited in the ROM thread

## License

Kernel code: GPL-2.0, like the kernel it changes (see `COPYING`).
The Cypress firmware comes with its own license (`LICENCE.cypress`, in the device patch and in the zip).
