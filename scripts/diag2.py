#!/usr/bin/env python3
"""Debug single-table candidates: show u values, status writes, failure reason."""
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
obs_zero_runs = [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]
obs_zero = set()
for st,ln in obs_zero_runs: obs_zero.update(range(st,st+ln))
obs_status_set = {0xce777,0xce778,0xce7aa,0xce7bb,0xce7bd,0xce7be,0xce850,0xce851}
allowedU = set(q - S for q in obs_status_set) | {16, 107} | set(range(171, 261))
LEN = 0x20000

def allowed_bases(p, s):
    res = set()
    for u in allowedU:
        su = s * u
        if su > p: continue
        maxr = min(s, p - su + 1)
        for r in range(maxr):
            res.add(p - su - r)
    return res

def u_of(p, b, s):
    d = p - b
    if d < 0 or d >= LEN: return None
    return d // s

nonzero_codes = set(obs_zero)  # all code byte positions
noncode_nonzero_sparse = set()
for q in range(0xcd740, 0xcdd40):
    if B[q] != 0 and q not in nonzero_codes:
        noncode_nonzero_sparse.add(q)
print("noncode nonzero in sparse:", sorted(hex(q) for q in noncode_nonzero_sparse))

for s in range(8, 16):
    cand = allowed_bases(codes[0][1], s)
    for i in range(1, len(codes)):
        cand &= allowed_bases(codes[i][1], s)
    print(f"\n=== s={s}: {len(cand)} candidates ===")
    for bA in sorted(cand):
        us = [u_of(p, bA, s) for c,p in codes]
        # all in allowedU?
        allok = all(u is not None and u in allowedU for u in us)
        if not allok:
            print(f"  b={hex(bA)}: u={us} NOT all in allowedU")
            continue
        zeros = set()
        status = set()
        for (c,p),u in zip(codes,us):
            start = bA + u*s
            zeros.update(range(start, start+s))
            status.add(S+u)
        zvis = set(q for q in zeros if B[q]!=0)
        zok = zvis == obs_zero
        vis = set(q for q in status if B[q]!=0)
        sok = vis == obs_status_set
        print(f"  b={hex(bA)}: u={us} status={[hex(S+u) for u in us]} zok={zok} sok={sok}")
        if not zok:
            print(f"     zvis^obs_zero: {sorted(hex(q) for q in (zvis^obs_zero))[:12]}")
        if not sok:
            print(f"     vis={sorted(hex(q) for q in vis)} missing={sorted(hex(q) for q in obs_status_set-vis)} extra={sorted(hex(q) for q in vis-obs_status_set)}")
