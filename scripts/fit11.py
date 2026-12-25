#!/usr/bin/env python3
"""Two-table non-exclusive search: all 10 sparse positions match both tables.
Each position p maps to u_A=floor((p-bA)/sA) and u_B=floor((p-bB)/sB),
both must be in allowedU. Combined visible == VISIBLE, combined zeroing == obs_zero.
"""
BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
B = bytearray(open(BASE, 'rb').read())
N = len(B)
S = 0xce742

sparse_positions = [0xcd74a, 0xcd754, 0xcdcfa, 0xcdcfc, 0xcdd1a, 0xcdd1c, 0xcdd1e, 0xcdd22, 0xcdd24, 0xcdd28]

VISIBLE = {53, 54, 104, 121, 123, 124, 270, 271}
obs_zero_runs = [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]
obs_zero = set()
for st,ln in obs_zero_runs: obs_zero.update(range(st,st+ln))
HIDDEN = {16, 107} | set(range(171, 261))
allowedU = VISIBLE | HIDDEN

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
    if d < 0: return None
    return d // s

def zero_range(p, b, s):
    u = u_of(p, b, s)
    if u is None: return None
    start = b + u*s
    return (start, start+s)

print("=== Finding table candidates (all sparse positions map to allowedU) ===")
candidates = []  # (s, b, vis_u_set, zero_set)
for s in range(1, 16):
    cand = None
    for p in sparse_positions:
        pcand = allowed_bases(p, s)
        cand = pcand if cand is None else (cand & pcand)
        if not cand: break
    if not cand: continue
    for b in cand:
        us = [u_of(p, b, s) for p in sparse_positions]
        if any(u not in allowedU for u in us): continue
        vis = {u for u in us if u in VISIBLE}
        zeros = set()
        for p in sparse_positions:
            zr = zero_range(p, b, s)
            if zr: zeros.update(range(zr[0], zr[1]))
        candidates.append((s, b, vis, zeros, us))
        print(f"  s={s} b={hex(b)} vis={sorted(vis)} us={us}")

print(f"\ntotal candidates: {len(candidates)}")

print("\n=== Pairwise search ===")
solutions = []
for i, (sA, bA, visA, zerosA, usA) in enumerate(candidates):
    for j, (sB, bB, visB, zerosB, usB) in enumerate(candidates):
        if j < i: continue  # avoid duplicates
        vis = visA | visB
        if vis != VISIBLE: continue
        zeros = zerosA | zerosB
        zvis = set(q for q in zeros if B[q] != 0)
        if zvis != obs_zero: continue
        solutions.append((sA, bA, sB, bB, visA, visB))
        print(f"SOLUTION sA={sA} bA={hex(bA)} sB={sB} bB={hex(bB)} visA={sorted(visA)} visB={sorted(visB)}")

print(f"\nsolutions: {len(solutions)}")