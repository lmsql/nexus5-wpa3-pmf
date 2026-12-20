# builds both zips: build.py BOOT_WITH_OUR_KERNEL BOOT_OF_THE_ROM FIRMWARE LICENCE COPYING OUTDIR
import sys, struct, hashlib, zipfile, os
new, rom, fw, lic, cop, out = sys.argv[1:]
here = os.path.dirname(os.path.abspath(__file__))
R = lambda f: open(f, 'rb').read()

def kernel(f):
    d = R(f)
    assert d[:8] == b'ANDROID!'
    n, = struct.unpack_from('<I', d, 8)
    return d[2048:2048 + n]

h = lambda b: hashlib.sha256(b).hexdigest()
kn, ko = kernel(new), kernel(rom)
s = R(here + '/update-binary.in').decode('ascii').replace('\r\n', '\n')
s = s.replace('@K_N@', h(kn)).replace('@K_O@', h(ko))

def mk(name, mode, extra):
    p = os.path.join(out, name)
    z = zipfile.ZipFile(p, 'w', zipfile.ZIP_DEFLATED, compresslevel=9)
    M = 'META-INF/com/google/android/'
    for n, b in [(M + 'update-binary', s.replace('@MODE@', mode).encode()),
                 (M + 'updater-script', b'# The work is done by update-binary\n')] + extra:
        i = zipfile.ZipInfo(n, (2026, 12, 20, 0, 0, 0))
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
