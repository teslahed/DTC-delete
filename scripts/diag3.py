#!/usr/bin/env python3
"""Status-grouping check: for candidate S, can 2 tables (strides 1-15) produce
visible u-set = {d - S for d in status diff bytes} from the 10 sparse codes?
Each code matches both tables; u_A, u_B in allowedU; visible union == target.
"""
BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
B = bytearray(open(BASE, 'rb').read())
N = len(B)

codes = [
    (0x0402, 0xcd74a), (0x0401, 0xcd754),
    (0x0545, 0xcdcfa), (0x0546, 0xcdcfc),
    (0x14a4, 0xcdd1a), (0x14a5, 0xcdd1c), (0x1490, 0xcdd1e),
    (0x2455, 0xcdd22), (0x2454, 0xcdd24), (0x2453, 0xcdd28),
]
status_diff_abs = [0xce777,0xce778,0xce7aa,0xce7bb,0xce7bd,0xce7be,0xce850,0xce851]
obs_zero = set()
for st,ln in [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]:
    obs_zero.update(range(st,st+ln))
LEN = 0x20000

def allowed_bases(p, s, allowedU):
    res = set()
    for u in allowedU:
        su = s*u
        if su > p: continue
        maxr = min(s, p - su + 1)
        for r in range(maxr):
            res.add(p - su - r)
    return res

def u_of(p, b, s):
    d = p - b
    if d < 0 or d >= LEN: return None
    return d // s

def status_groupable(S):
    target = {d - S for d in status_diff_abs}
    # all target u must be >=0
    if any(u < 0 for u in target): return False, None
    # allowedU = target U hidden (base zero near S)
    allowedU = set(target)
    # scan a window around S for hidden offsets
    for off in range(0, 400):
        q = S + off
        if q >= N: break
        if B[q] == 0:
            allowedU.add(off)
    for sA in range(1, 16):
        bAcands = allowed_bases(codes[0][1], sA, allowedU)
        for bA in bAcands:
            uA = [u_of(p, bA, sA) for c,p in codes]
            if any(u is None or u not in allowedU for u in uA): continue
            visA = {u for u in uA if u in target}
            for sB in range(1, 16):
                bBcands = allowed_bases(codes[2][1], sB, allowedU)
                for bB in bBcands:
                    uB = [u_of(p, bB, sB) for c,p in codes]
                    if any(u is None or u not in allowedU for u in uB): continue
                    visB = {u for u in uB if u in target}
                    ok = all(not(uA[i] in target and uB[i] in target and uA[i]!=uB[i]) for i in range(10))
                    if ok and (visA | visB) == target:
                        return True, (sA,bA,sB,bB,visA,visB)
    return False, None

for S in [0xce742, 0xce741, 0xce743, 0xce740, 0xce744, 0xce700, 0xce800]:
    ok, cfg = status_groupable(S)
    print(f"S={hex(S)}: groupable={ok} cfg={cfg}")
