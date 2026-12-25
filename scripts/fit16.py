#!/usr/bin/env python3
"""Comprehensive search: find table configs that produce u=270/271 from any occurrence,
then combine with table A to cover all visible u values."""
BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
OUT  = '/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin'
B = bytearray(open(BASE, 'rb').read())
O = open(OUT, 'rb').read()
N = len(B)
S = 0xCE742

# All occurrences of each selected code
codes_info = [
    (0x0402, '0402'), (0x0401, '0401'),
    (0x0545, '0545'), (0x0546, '0546'),
    (0x14a4, '14a4'), (0x14a5, '14a5'), (0x1490, '1490'),
    (0x2455, '2455'), (0x2454, '2454'), (0x2453, '2453'),
]
all_occ = []  # (position, code_val)
for val, name in codes_info:
    hb = val.to_bytes(2, 'big')
    i = 0
    while True:
        i = B.find(hb, i)
        if i < 0: break
        all_occ.append((i, val))
        i += 1
all_occ.sort()
print(f"Total occurrences: {len(all_occ)}")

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

# ---- Find table-A configs from sparse codes ----
print("\n=== Table-A configs (from sparse codes) ===")
tA_configs = []  # (s, b, vis_u, zeros)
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
        tA_configs.append((s, b, vis, zeros, us))
print(f"Table-A configs: {len(tA_configs)}")

# ---- Find table-B configs that produce u=270 or u=271 from ANY occurrence ----
print("\n=== Table-B configs producing u=270/271 ===")
tB_configs = []  # (s, b, vis_u, zeros, matching_occs)
seen_bb = set()
for p_occ, val_occ in all_occ:
    for s in range(1, 16):
        for u_target in (270, 271):
            su = s * u_target
            if su > p_occ: continue
            for r in range(s):
                b = p_occ - su - r
                if b < 0: continue
                if (s, b) in seen_bb: continue
                seen_bb.add((s, b))
                # Check all occurrences in window [b, b + MAXLEN)
                # We need a window length. Try len = su + s + 2 (just enough to cover this match)
                # Actually, we don't know len. Let's check all occurrences regardless of window,
                # but only count those within a reasonable window.
                # For validity: ALL occurrences at positions >= b must have u in allowedU
                # (since they would be in the window if the window is large enough)
                # But we can choose the window to be just large enough to cover our target match.
                # Let's set window = [b, p_occ + 2) (just covers the target match)
                window_end = p_occ + 2
                
                vis = set()
                zeros = set()
                matching = []
                valid = True
                for p2, val2 in all_occ:
                    if p2 < b or p2 >= window_end:
                        continue
                    u2 = u_of(p2, b, s)
                    if u2 is None: continue
                    if u2 not in allowedU:
                        valid = False
                        break
                    if u2 in VISIBLE:
                        vis.add(u2)
                    matching.append((p2, u2))
                    zr = zero_range(p2, b, s)
                    if zr:
                        zeros.update(range(zr[0], zr[1]))
                if not valid: continue
                if u_target not in vis: continue
                tB_configs.append((s, b, vis, zeros, matching))
                print(f"  s={s} b={hex(b)} u_target={u_target} vis={sorted(vis)} matching={[(hex(p),u) for p,u in matching]}")

print(f"\nTable-B configs: {len(tB_configs)}")

# ---- Combine: table A + table B ----
print("\n=== Combined search ===")
solutions = []
for sA, bA, visA, zerosA, usA in tA_configs:
    for sB, bB, visB, zerosB, matchingB in tB_configs:
        vis = visA | visB
        if vis != VISIBLE: continue
        zeros = zerosA | zerosB
        zvis = set(q for q in zeros if B[q] != 0)
        if zvis != obs_zero: continue
        solutions.append((sA, bA, sB, bB, visA, visB))
        print(f"SOLUTION sA={sA} bA={hex(bA)} sB={sB} bB={hex(bB)} visA={sorted(visA)} visB={sorted(visB)}")

print(f"\nSolutions: {len(solutions)}")