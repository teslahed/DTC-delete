#!/usr/bin/env python3
"""Diagnostics: candidate base counts for single table and per-assignment."""
BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
B = bytearray(open(BASE, 'rb').read())
N = len(B)
S = 0xce742

codes = [
    (0x0402, 0xcd74a), (0x0401, 0xcd754),
    (0x0545, 0xcdcfa), (0x0546, 0xcdcfc),
    (0x14a4, 0xcdd1a), (0x14a5, 0xcdd1c), (0x1490, 0xcdd1e),
    (0x2455, 0xcdd22), (0x2454, 0xcdd24), (0x2453, 0xcdd28),
]
obs_status_set = {0xce777,0xce778,0xce7aa,0xce7bb,0xce7bd,0xce7be,0xce850,0xce851}
allowedU = set(q - S for q in obs_status_set) | {16, 107} | set(range(171, 261))
LEN = 0x20000

def allowed_bases(p, s):
    res = set()
    for u in allowedU:
        su = s * u
        if su > p:
            continue
        maxr = min(s, p - su + 1)
        for r in range(maxr):
            res.add(p - su - r)
    return res

def u_of(p, b, s):
    d = p - b
    if d < 0 or d >= LEN:
        return None
    return d // s

print("== single table candidates per stride ==")
for s in range(1, 16):
    cand = allowed_bases(codes[0][1], s)
    for i in range(1, len(codes)):
        cand &= allowed_bases(codes[i][1], s)
    print(f"  s={s}: {len(cand)} candidates")

print("== per-code allowed base sizes (s=2) ==")
for c,p in codes:
    print(f"  {hex(c)}@{hex(p)}: {len(allowed_bases(p,2))}")
