import sys, re

PID = 112656
# S = 0xce742 stored at struct+0xe4 (low 24 bits), uVar5=0 -> 32-bit value 0x00CE742
pat = bytes([0x42, 0xE7, 0x0C, 0x00])

maps = open(f"/proc/{PID}/maps").read().splitlines()
regions = []
for line in maps:
    parts = line.split()
    addr_range = parts[0]
    a, b = addr_range.split('-')
    a, b = int(a, 16), int(b, 16)
    perms = parts[1]
    if 'r' in perms:
        regions.append((a, b))

print(f"regions: {len(regions)}")
hits = []
with open(f"/proc/{PID}/mem", "rb") as f:
    for (a, b) in regions:
        size = b - a
        if size > 64 * 1024 * 1024:
            size = 64 * 1024 * 1024
        try:
            f.seek(a)
            data = f.read(size)
        except Exception as e:
            continue
        idx = 0
        while True:
            i = data.find(pat, idx)
            if i < 0:
                break
            hits.append((a + i, data[max(0,i-32):i+48]))
            idx = i + 1

print(f"hits: {len(hits)}")
for (addr, ctx) in hits[:40]:
    # struct+0xe4 = this hit. So struct base = addr - 0xe4
    base = addr - 0xE4
    print(f"\nhit at {addr:#x} (struct base {base:#x})")
    print("ctx:", ctx.hex())