BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
data = open(BASE, 'rb').read()

codes = {
    'c1': 0xcd74a, 'c2': 0xcd754,
    'c3': 0xcdcfa, 'c4': 0xcdcfc,
    'c5': 0xcdd1a, 'c6': 0xcdd1c, 'c7': 0xcdd1e,
    'c8': 0xcdd22, 'c9': 0xcdd24,
    'c10': 0xcdd28,
}
LO, HI = 0xc0000, 0xcde00
nonzero = bytearray(HI - LO)
for i in range(LO, HI):
    nonzero[i - LO] = 1 if data[i] != 0 else 0

def clean_region(E, s):
    """region [E, E+s) contains only nonzero bytes of its own code (checked by caller)"""
    for i in range(E, E + s):
        if E <= i < HI and nonzero[i - LO] and not (i in (0,)):
            pass
    return True

# valid table options: (s, B) such that every matched code's zeroing region
# [E, E+s) has nonzero bytes == exactly the code's 2 bytes (for codes whose
# region lies in [LO,HI)); regions outside [LO,HI) skipped.
options = []
for s in range(1, 16):
    for B in range(LO, codes['c10'] + 1):
        matched = []
        ok = True
        for name, p in codes.items():
            d = p - B
            if d < 0 or d % 2 != 0:
                continue  # scan step 2 won't hit p
            matched.append((name, p, d // s))
            E = B + (d // s) * s
            # region bytes in [LO,HI): nonzero must be subset of {p, p+1}
            rlo, rhi = max(E, LO), min(E + s, HI)
            for i in range(rlo, rhi):
                if nonzero[i - LO] and i != p and i != p + 1:
                    ok = False
                    break
            if not ok:
                break
        if ok and matched:
            options.append((s, B, tuple((n, p, o) for n, p, o in matched)))

print(f"valid table options: {len(options)}")
from collections import Counter
print("stride distribution:", dict(Counter(s for s, B, m in options)))
# show a few for stride 2
for s, B, m in options[:0]:
    pass
samp = [(s, B, [n for n, p, o in m]) for s, B, m in options if s == 2][:10]
for x in samp:
    print("  s=2", hex(x[1]), x[2])