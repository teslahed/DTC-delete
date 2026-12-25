import re
D = open('/tmp/svedit_unpacked_raw.bin','rb').read()  # VA 0x400000

# 1. locate "EDC16C35" strings
for m in re.finditer(b'EDC16C35', D):
    print(f"EDC16C35 @ VA {0x400000+m.start():#x}")

# 2. find numeric strings: tokens of >=4 digits/hex bounded by non-token chars
# collect (va, text) for decimal numbers in plausible offset range and 0x-hex
pat = re.compile(rb'(?<![0-9a-zA-Z_])([0-9]{4,8}|0[xX][0-9a-fA-F]{4,8})(?![0-9a-zA-Z_])')
cands = []
for m in pat.finditer(D):
    t = m.group(1)
    if t[:2] in (b'0x', b'0X'):
        v = int(t, 16)
    else:
        v = int(t)
    if 0x40000 <= v <= 0x120000:
        cands.append((0x400000+m.start(), v, t))
print(f"\nnumeric-string candidates: {len(cands)}")

# cluster: group candidates within 64-byte windows
cands.sort()
clusters = []
cur = [cands[0]]
for c in cands[1:]:
    if c[0] - cur[-1][0] <= 64:
        cur.append(c)
    else:
        clusters.append(cur); cur = [c]
clusters.append(cur)
big = [cl for cl in clusters if len(cl) >= 3]
print(f"clusters with >=3 candidates: {len(big)}")
for cl in big:
    print(f"  cluster @ {cl[0][0]:#x}..{cl[-1][0]:#x} n={len(cl)}: {[(hex(c[1]), c[2].decode()) for c in cl]}")