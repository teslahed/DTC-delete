#!/usr/bin/env python3
"""Exhaustive search over (S, sA, bA, sB, bB) for uVar5=0, 1-byte status writes.
For each S, visible_u = {addr - S}. Find table configs where all sparse positions
map to allowedU in at least one table, combined visible == visible_u, zeroing == obs_zero."""
BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
OUT  = '/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin'
B = bytearray(open(BASE, 'rb').read())
O = open(OUT, 'rb').read()
N = len(B)

sparse_positions = [0xcd74a, 0xcd754, 0xcdcfa, 0xcdcfc, 0xcdd1a, 0xcdd1c, 0xcdd1e, 0xcdd22, 0xcdd24, 0xcdd28]
status_addrs = [0xce777, 0xce778, 0xce7aa, 0xce7bb, 0xce7bd, 0xce7be, 0xce850, 0xce851]
obs_zero_runs = [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]
obs_zero = set()
for st,ln in obs_zero_runs: obs_zero.update(range(st,st+ln))

def u_of(p, b, s):
    d = p - b
    if d < 0: return None
    return d // s

def allowed_bases(p, s, allowedU):
    res = set()
    for u in allowedU:
        su = s*u
        if su > p: continue
        maxr = min(s, p - su + 1)
        for r in range(maxr):
            res.add(p - su - r)
    return res

def zero_range(p, b, s):
    u = u_of(p, b, s)
    if u is None: return None
    start = b + u*s
    return (start, start+s)

def check_S(S):
    visible_u = {a - S for a in status_addrs}
    if any(u < 0 for u in visible_u): return None
    # hidden: base-zero offsets
    hidden = set()
    for u in range(0, 500):
        q = S + u
        if q >= N: break
        if B[q] == 0: hidden.add(u)
    allowedU = visible_u | hidden

    # Find table candidates: all sparse positions map to allowedU
    candidates = []
    for s in range(1, 16):
        cand = None
        for p in sparse_positions:
            pcand = allowed_bases(p, s, allowedU)
            cand = pcand if cand is None else (cand & pcand)
            if not cand: break
        if not cand: continue
        for b in cand:
            us = [u_of(p, b, s) for p in sparse_positions]
            if any(u not in allowedU for u in us): continue
            vis = {u for u in us if u in visible_u}
            zeros = set()
            for p in sparse_positions:
                zr = zero_range(p, b, s)
                if zr: zeros.update(range(zr[0], zr[1]))
            candidates.append((s, b, vis, zeros))

    # Pairwise search
    for i in range(len(candidates)):
        sA, bA, visA, zerosA = candidates[i]
        for j in range(i, len(candidates)):
            sB, bB, visB, zerosB = candidates[j]
            if visA | visB != visible_u: continue
            zeros = zerosA | zerosB
            zvis = set(q for q in zeros if B[q] != 0)
            if zvis != obs_zero: continue
            return (S, sA, bA, sB, bB, visA, visB)
    return None

solutions = []
# S must be <= min status addr = 0xce777, and >= max_addr - 271 (so u <= 271 for stride>=1)
for S in range(0xce600, 0xce778):
    r = check_S(S)
    if r:
        solutions.append(r)
        print(f"SOLUTION S={hex(S)} sA={r[1]} bA={hex(r[2])} sB={r[3]} bB={hex(r[4])} visA={sorted(r[5])} visB={sorted(r[6])}")

print(f"\nTotal solutions: {len(solutions)}")