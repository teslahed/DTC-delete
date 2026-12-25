#!/usr/bin/env python3
"""Targeted search: table 1 handles sparse codes (u in 53-124 visible), table 2
handles recurring occurrences at u=270/271 visible. Both tables: all matches'
visible u's ⊆ VISIBLE, zeroing nonzero-base bytes == obs_zero exactly,
combined visible == VISIBLE exactly."""
BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
B = bytearray(open(BASE, 'rb').read())
N = len(B)
S = 0xce742

# All occurrences of each selected code
codes_info = [
    (0x0402, '0402'), (0x0401, '0401'),
    (0x0545, '0545'), (0x0546, '0546'),
    (0x14a4, '14a4'), (0x14a5, '14a5'), (0x1490, '1490'),
    (0x2455, '2455'), (0x2454, '2454'), (0x2453, '2453'),
]
sparse_positions = [0xcd74a, 0xcd754, 0xcdcfa, 0xcdcfc, 0xcdd1a, 0xcdd1c, 0xcdd1e, 0xcdd22, 0xcdd24, 0xcdd28]
sparse_set = set(sparse_positions)

# Collect ALL occurrences
all_occ = []  # (position, code_val)
for val, name in codes_info:
    hb = val.to_bytes(2, 'big')
    i = 0
    while True:
        i = B.find(hb, i)
        if i < 0:
            break
        all_occ.append((i, val))
        i += 1
all_occ.sort()
print(f"total occurrences: {len(all_occ)}")

VISIBLE = {53, 54, 104, 121, 123, 124, 270, 271}
obs_zero_runs = [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]
obs_zero = set()
for st,ln in obs_zero_runs: obs_zero.update(range(st,st+ln))
HIDDEN = {16, 107} | set(range(171, 261))
allowedU = VISIBLE | HIDDEN
LEN = 0x20000

def u_of(p, b, s):
    d = p - b
    if d < 0 or d >= LEN: return None
    return d // s

def evaluate_table(b, s, occ_subset=None):
    """Returns (visible_u_set, zero_set, ok) where ok=False if any match has
    u not in allowedU or zeroing hits nonzero-base outside obs_zero."""
    if occ_subset is None:
        occ_subset = all_occ
    vis = set()
    zeros = set()
    for p, val in occ_subset:
        u = u_of(p, b, s)
        if u is None:
            continue
        if u not in allowedU:
            return None  # invalid: match at disallowed u
        if u in VISIBLE:
            vis.add(u)
        start = b + u * s
        zeros.update(range(start, start + s))
    # zeroing check: nonzero-base bytes zeroed must be subset of obs_zero
    zvis = set(q for q in zeros if B[q] != 0)
    if not zvis <= obs_zero:
        return None
    return (vis, zeros)

# --- Find table-2 candidates: produce u=270 or 271 ---
print("\n=== Finding table-2 candidates (u=270/271) ===")
t2_candidates = []  # (s, b, vis, zeros)
for s in range(1, 16):
    for p, val in all_occ:
        for utarget in (270, 271):
            # b such that floor((p-b)/s) == utarget  =>  b in (p-(utarget+1)*s, p-utarget*s]
            b_lo = p - (utarget + 1) * s + 1
            b_hi = p - utarget * s
            for b in range(b_lo, b_hi + 1):
                if b < 0:
                    continue
                r = evaluate_table(b, s)
                if r is None:
                    continue
                vis, zeros = r
                if utarget not in vis:
                    continue
                t2_candidates.append((s, b, vis, zeros))
            # dedupe: skip if we already have this (s,b)
    # dedupe t2_candidates by (s,b)
seen = set()
deduped = []
for s, b, vis, zeros in t2_candidates:
    if (s, b) not in seen:
        seen.add((s, b))
        deduped.append((s, b, vis, zeros))
t2_candidates = deduped
print(f"table-2 candidates: {len(t2_candidates)}")

# --- For each t2 candidate, find table-1 from sparse codes ---
print("\n=== Joint search ===")
solutions = []
for sB, bB, visB, zerosB in t2_candidates:
    # table-1: sparse codes must map to allowedU; find bA per sA
    for sA in range(1, 16):
        # candidate bA from intersection of allowed_bases over sparse codes
        # allowed_bases(p, s): b such that floor((p-b)/s) in allowedU
        cand = None
        for p in sparse_positions:
            pcand = set()
            for u in allowedU:
                su = sA * u
                if su > p:
                    continue
                maxr = min(sA, p - su + 1)
                for r in range(maxr):
                    pcand.add(p - su - r)
            if cand is None:
                cand = pcand
            else:
                cand &= pcand
            if not cand:
                break
        if not cand:
            continue
        for bA in cand:
            rA = evaluate_table(bA, sA, occ_subset=[(p, None) for p in sparse_positions])
            if rA is None:
                continue
            visA, zerosA = rA
            # combined visible
            vis = visA | visB
            if vis != VISIBLE:
                continue
            # combined zeroing nonzero-base == obs_zero
            zeros = zerosA | zerosB
            zvis = set(q for q in zeros if B[q] != 0)
            if zvis != obs_zero:
                continue
            solutions.append((sA, bA, sB, bB, visA, visB))
            print(f"SOLUTION sA={sA} bA={hex(bA)} sB={sB} bB={hex(bB)} "
                  f"visA={sorted(visA)} visB={sorted(visB)}")

print(f"\nsolutions: {len(solutions)}")