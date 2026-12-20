# lineage-24.0 (test)

WPA3, PMF and MAC randomization for the Nexus 5, on top of acroreiser's `lineage-24.0` trees.

**Download:** two flashable zips for TWRP, install and restore, are on the [Releases page](https://github.com/lmsql/nexus5-wpa3-pmf/releases). They are only for the LineageOS 24.0 build 20261219, and they stop on any other build. The steps are the same as for [23.2](https://github.com/lmsql/nexus5-wpa3-pmf/tree/lineage-23.2#install-with-twrp).

Tested on one Nexus 5 (D821, 16 GB) with the LineageOS 24.0 ROM, build 20261219: both zips work, and WPA3 works on 2.4 and 5 GHz. Not tested: a full ROM build with the device patch.

It is experimental and comes without any warranty. Make a backup first, and have the ROM zip ready.

- `kernel/`: patches for `android_kernel_lge_hammerhead`, on top of `4f152ff8`
- `device/`: patch for `android_device_lge_hammerhead`, on top of `e2a0475`. It has the Cypress firmware 6.37.39.113 with its license, `pmf=1`, and the settings for WPA3 and the random MAC
- `zip/`: source of the two TWRP zips
- `zImage-dtb`: the kernel, built from the above with `lineageos_hammerhead_defconfig`

Apply with `git am`. Use the kernel and device patches together: WPA3 only works with this firmware version.

The kernel patches are GPL-2.0.
