#!/usr/bin/env python3
"""Find ALL valid table configs (all sparse positions map to allowedU) for S=0xCE742,
and list the visible u-sets they produce. Then check if any pair covers VISIBLE."""
BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
B = bytearray(open(BASE, 'rb').read())
N = len(B)
S = 0xCE742

sparse_positions = [0xcd74a, 0xcd754, 0xcdcfa, 0xcdcfc, 0xcdd1a, 0xcdd1c, 0xcdd1e, 0xcdd22, 0xcdd24, 0xcdd28]
VISIBLE = {53, 54, 104, 121, 123, 124, 270, 271}
obs_zero_runs = [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]
obs_zero = set()
for st,ln in obs_zero_runs: obs_zero.update(range(st,st+ln))
HIDDEN = {16, 107} | set(range(171, 261))
allowedU = VISIBLE | HIDDEN

def u_of(p, b, s):
    d = p - b
    if d < 0: return None
    return d // s

def allowed_bases(p, s):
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

# Find ALL valid table configs
candidates = []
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

print(f"Valid table candidates: {len(candidates)}")
# Group by visible set
from collections import defaultdict
by_vis = defaultdict(list)
for s, b, vis, zeros, us in candidates:
    by_vis[frozenset(vis)].append((s, b, zeros, us))

for vis_set, cfgs in sorted(by_vis.items(), key=lambda x: -len(x[0])):
    print(f"  visible={sorted(vis_set)}: {len(cfgs)} configs")
    for s, b, zeros, us in cfgs[:3]:
        print(f"    s={s} b={hex(b)} us={us}")

# Pairwise search
solutions = []
vis_list = list(by_vis.keys())
for i in range(len(vis_list)):
    for j in range(i, len(vis_list)):
        visA = vis_list[i]
        visB = vis_list[j]
        if visA | visB != VISIBLE: continue
        for sA, bA, zerosA, usA in by_vis[visA]:
            for sB, bB, zerosB, usB in by_vis[visB]:
                zeros = zerosA | zerosB
                zvis = set(q for q in zeros if B[q] != 0)
                if zvis != obs_zero: continue
                solutions.append((sA, bA, sB, bB, visA, visB))
                print(f"SOLUTION sA={sA} bA={hex(bA)} sB={sB} bB={hex(bB)} visA={sorted(visA)} visB={sorted(visB)}")

print(f"\nSolutions: {len(solutions)}")