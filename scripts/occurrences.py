#!/usr/bin/env python3
"""Find all occurrences of each selected 2-byte BE code in the firmware."""
BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
B = open(BASE, 'rb').read()
N = len(B)

codes = [
    (0x0402, '0402'), (0x0401, '0401'),
    (0x0545, '0545'), (0x0546, '0546'),
    (0x14a4, '14a4'), (0x14a5, '14a5'), (0x1490, '1490'),
    (0x2455, '2455'), (0x2454, '2454'), (0x2453, '2453'),
]

for val, name in codes:
    hb = val.to_bytes(2, 'big')
    occ = []
    i = 0
    while True:
        i = B.find(hb, i)
        if i < 0:
            break
        occ.append(i)
        i += 1
    print(f"{name} ({hex(val)}): {len(occ)} occurrences")
    # print positions in sparse region and nearby
    sparse = [hex(p) for p in occ if 0xcd700 <= p < 0xcde00]
    print(f"   sparse/cd700-cde00: {sparse}")
    print(f"   first 8: {[hex(p) for p in occ[:8]]}")
    print(f"   last 4:  {[hex(p) for p in occ[-4:]]}")
