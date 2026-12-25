#!/usr/bin/env python3
"""Fully exhaustive: for each (sA,sB) and each partition of the 10 codes into
tables A/B, find bA (intersection of allowed_bases over A-codes) and bB, then
check full diff (zeroing + status). Non-exclusive: a code matched by both tables
counts once but both u's must be in allowedU and visible u's must agree.
"""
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
NC = len(codes)
VISIBLE = {53, 54, 104, 121, 123, 124, 270, 271}
obs_zero_runs = [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]
obs_zero = set()
for st,ln in obs_zero_runs: obs_zero.update(range(st,st+ln))
allowedU = VISIBLE | {16, 107} | set(range(171, 261))
LEN = 0x20000

def allowed_bases(p, s):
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

import itertools
solutions = []
total = 0
# For speed: precompute allowed_bases for each code x each stride
ab = [[allowed_bases(codes[i][1], s) for s in range(16)] for i in range(NC)]  # ab[i][s]

for sA in range(1, 16):
    for sB in range(1, 16):
        # enumerate partitions: assign each code to A-only, B-only, or both.
        # To bound: try exclusive first (each code exactly one table), 2^NC.
        for mask in range(1 << NC):
            assignA = [i for i in range(NC) if not (mask >> i) & 1]
            assignB = [i for i in range(NC) if (mask >> i) & 1]
            if not assignA and not assignB: continue
            # bA candidates: intersection over A-codes
            if assignA:
                candA = ab[assignA[0]][sA].copy()
                for i in assignA[1:]:
                    candA &= ab[i][sA]
                if not candA: continue
            else:
                candA = {None}
            if assignB:
                candB = ab[assignB[0]][sB].copy()
                for i in assignB[1:]:
                    candB &= ab[i][sB]
                if not candB: continue
            else:
                candB = {None}
            for bA in candA:
                for bB in candB:
                    total += 1
                    # compute u for each code in its assigned table(s)
                    zeros = set(); status = set(); ok = True
                    for i in range(NC):
                        c,p = codes[i]
                        inA = i in assignA; inB = i in assignB
                        ulist = []
                        if inA:
                            u = u_of(p, bA, sA)
                            if u is None or u not in allowedU: ok=False; break
                            ulist.append(('A',u))
                        if inB:
                            u = u_of(p, bB, sB)
                            if u is None or u not in allowedU: ok=False; break
                            ulist.append(('B',u))
                        if not ok: break
                        # visible u's must agree across tables
                        vis_u = [u for t,u in ulist if u in VISIBLE]
                        if len(set(vis_u)) > 1: ok=False; break
                        # zeroing: use each table's entry
                        for t,u in ulist:
                            s = sA if t=='A' else sB
                            b = bA if t=='A' else bB
                            zeros.update(range(b + u*s, b + u*s + s))
                        # status
                        for t,u in ulist:
                            status.add(S + u)
                    if not ok: continue
                    zvis = set(q for q in zeros if B[q] != 0)
                    if zvis != obs_zero: continue
                    vis = set(q for q in status if 0 <= q < N and B[q] != 0)
                    if vis != {S+u for u in VISIBLE}: continue
                    # all VISIBLE covered
                    if {q - S for q in vis} != VISIBLE: continue
                    solutions.append((sA,bA,sB,bB,mask))
                    print(f"SOLUTION sA={sA} bA={hex(bA) if bA is not None else None} "
                          f"sB={sB} bB={hex(bB) if bB is not None else None} mask={mask}")

print("total:", total, "solutions:", len(solutions))