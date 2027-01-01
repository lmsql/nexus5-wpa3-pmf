# builds both zips: build.py BOOT_WITH_OUR_KERNEL BOOT_OF_ROM_19 BOOT_OF_ROM_21 FIRMWARE LICENCE COPYING OUTDIR
import sys, struct, hashlib, zipfile, os
new, rom19, rom21, fw, lic, cop, out = sys.argv[1:]
here = os.path.dirname(os.path.abspath(__file__))
R = lambda f: open(f, 'rb').read()

def kernel(f):
    if len(f) == 64 and not os.path.exists(f):
        return f        # the SHA-256 of a kernel instead of its boot image
    d = R(f)
    assert d[:8] == b'ANDROID!'
    n, = struct.unpack_from('<I', d, 8)
    return d[2048:2048 + n]

h = lambda b: b if isinstance(b, str) else hashlib.sha256(b).hexdigest()
kn = kernel(new)
s = R(here + '/update-binary.in').decode('ascii').replace('\r\n', '\n')
s = s.replace('@K_N@', h(kn)).replace('@K_O19@', h(kernel(rom19))).replace('@K_O21@', h(kernel(rom21)))

def mk(name, mode, extra):
    p = os.path.join(out, name)
    z = zipfile.ZipFile(p, 'w', zipfile.ZIP_DEFLATED, compresslevel=9)
    M = 'META-INF/com/google/android/'
    for n, b in [(M + 'update-binary', s.replace('@MODE@', mode).encode()),
                 (M + 'updater-script', b'# The work is done by update-binary\n')] + extra:
        i = zipfile.ZipInfo(n, (2026, 12, 24, 0, 0, 0))
        i.compress_type = zipfile.ZIP_DEFLATED
        i.create_system = 3
        i.external_attr = (0o755 if n.endswith('binary') else 0o644) << 16
        z.writestr(i, b)
    z.close()
    print(name, os.path.getsize(p), h(R(p)))

mk('nexus5-wpa3-24.0-install.zip', 'install',
   [('payload/kernel', kn), ('payload/cyfmac4339-sdio.bin', R(fw)),
    ('LICENCE.cypress', R(lic)), ('COPYING', R(cop))])
mk('nexus5-wpa3-24.0-restore.zip', 'restore', [('COPYING', R(cop))])
