#!/usr/bin/env python3
"""Brute-force simulator: try all (S, sA, bA, sB, bB) combos and check against expected output."""
BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
OUT  = '/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin'
B = bytearray(open(BASE, 'rb').read())
O = open(OUT, 'rb').read()
N = len(B)

# Expected diff
expected = set()
for i in range(N):
    if O[i] != B[i]:
        expected.add(i)

# Status write addresses and sparse zero runs
status_addrs = [0xce777, 0xce778, 0xce7aa, 0xce7bb, 0xce7bd, 0xce7be, 0xce850, 0xce851]
obs_zero_runs = [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]
obs_zero = set()
for st,ln in obs_zero_runs: obs_zero.update(range(st,st+ln))

# All occurrences of selected codes
codes_info = [
    (0x0402, '0402'), (0x0401, '0401'),
    (0x0545, '0545'), (0x0546, '0546'),
    (0x14a4, '14a4'), (0x14a5, '14a5'), (0x1490, '1490'),
    (0x2455, '2455'), (0x2454, '2454'), (0x2453, '2453'),
]
all_occ = []
for val, name in codes_info:
    hb = val.to_bytes(2, 'big')
    i = 0
    while True:
        i = B.find(hb, i)
        if i < 0: break
        all_occ.append((i, val))
        i += 1
all_occ.sort()

def u_of(p, b, s):
    d = p - b
    if d < 0: return None
    return d // s

def simulate(S, sA, bA, lenA, sB, bB, lenB):
    """Simulate FUN_00486cf0 general path + return set of changed positions and their values."""
    R = bytearray(B)
    
    def apply_table(b, s, length):
        for p, val in all_occ:
            if p < b or p >= b + length:
                continue
            u = u_of(p, b, s)
            if u is None: continue
            start = b + u * s
            for j in range(s):
                if start + j < N:
                    R[start + j] = 0
            q = S + u
            if q < N:
                R[q] = 0
    
    apply_table(bA, sA, lenA)
    apply_table(bB, sB, lenB)
    return R

# Strategy: For each S, find visible u values. Then find table configs.
# Try S values where status_addrs - S gives reasonable u values.
solutions = []
for S in range(0xCE600, 0xCE778):
    visible_u = {a - S for a in status_addrs if a >= S}
    if any(u < 0 for u in visible_u): continue
    if len(visible_u) != len(status_addrs): continue
    
    # Hidden u values
    hidden = set()
    for u in range(0, 500):
        q = S + u
        if q >= N: break
        if B[q] == 0: hidden.add(u)
    allowedU = visible_u | hidden
    
    # Find table-A configs from sparse codes
    tA = []
    for s in range(1, 16):
        cand = None
        for p in [0xcd74a, 0xcd754]:
            pcand = set()
            for u in allowedU:
                su = s*u
                if su > p: continue
                maxr = min(s, p - su + 1)
                for r in range(maxr):
                    pcand.add(p - su - r)
            cand = pcand if cand is None else (cand & pcand)
            if not cand: break
        if not cand: continue
        for b in cand:
            us = [u_of(p, b, s) for p in [0xcd74a, 0xcd754]]
            if any(u not in allowedU for u in us): continue
            vis = {u for u in us if u in visible_u}
            tA.append((s, b, vis))
    
    # Find table-B configs from sparse codes
    tB = []
    cluster = [0xcdcfa, 0xcdcfc, 0xcdd1a, 0xcdd1c, 0xcdd1e, 0xcdd22, 0xcdd24, 0xcdd28]
    for s in range(1, 16):
        cand = None
        for p in cluster:
            pcand = set()
            for u in allowedU:
                su = s*u
                if su > p: continue
                maxr = min(s, p - su + 1)
                for r in range(maxr):
                    pcand.add(p - su - r)
            cand = pcand if cand is None else (cand & pcand)
            if not cand: break
        if not cand: continue
        for b in cand:
            us = [u_of(p, b, s) for p in cluster]
            if any(u not in allowedU for u in us): continue
            vis = {u for u in us if u in visible_u}
            tB.append((s, b, vis))
    
    # Combine
    for sA, bA, visA in tA:
        for sB, bB, visB in tB:
            if visA | visB != visible_u: continue
            # Simulate and check
            # Use len large enough to cover all matching positions
            maxA = max(0xcd74a, 0xcd754)
            maxB = max(cluster)
            lenA = maxA - bA + 4 if bA <= maxA else 4
            lenB = maxB - bB + 4 if bB <= maxB else 4
            R = simulate(S, sA, bA, lenA, sB, bB, lenB)
            
            changed = set()
            for i in range(N):
                if R[i] != B[i]:
                    changed.add(i)
            
            if changed == expected:
                solutions.append((S, sA, bA, sB, bB))
                print(f"SOLUTION S={hex(S)} sA={sA} bA={hex(bA)} sB={sB} bB={hex(bB)}")

print(f"\nSolutions: {len(solutions)}")