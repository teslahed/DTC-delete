#!/usr/bin/env python3
"""Fitter v3: enumerate run tilings -> (matches with strides) -> table/stride assignment
-> solve S and bases from visible-status constraint -> verify full sparse diff."""
import re, sys
from itertools import product, permutations

BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
B = bytearray(open(BASE, 'rb').read())
N = len(B)

codes = {
    0x0402: 0xcd74a, 0x0401: 0xcd754, 0x0545: 0xcdcfa, 0x0546: 0xcdcfc,
    0x14a4: 0xcdd1a, 0x14a5: 0xcdd1c, 0x1490: 0xcdd1e,
    0x2455: 0xcdd22, 0x2454: 0xcdd24, 0x2453: 0xcdd28,
}
obs_zero_runs = [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]
obs_zero = set()
for st,ln in obs_zero_runs: obs_zero.update(range(st,st+ln))
obs_status = [0xce777,0xce778,0xce7aa,0xce7bb,0xce7bd,0xce7be,0xce850,0xce851]
obs_status_set = set(obs_status)

# ---- run tilings: each run tiled by entries [p, p+s) starting at code positions ----
# run3 [cdcfa,4): (0545,s4) | (0545,s2)+(0546,s2)
run3 = [[(0x0545,4)], [(0x0545,2),(0x0546,2)]]
# run4 [cdd1a,6): (14a4,s6) | (14a4,14a5,1490 all s2) | (14a4,s2)+(14a5,s4) | (14a4,s4)+(1490,s2)
run4 = [[(0x14a4,6)], [(0x14a4,2),(0x14a5,2),(0x1490,2)],
        [(0x14a4,2),(0x14a5,4)], [(0x14a4,4),(0x1490,2)]]
# run5 [cdd22,4): (2455,s4) | (2455,s2)+(2454,s2)
run5 = [[(0x2455,4)], [(0x2455,2),(0x2454,2)]]

# fixed: run1 (0402,2), run2 (0401,2), run6 (2453,2)
fixed = [(0x0402,2),(0x0401,2),(0x2453,2)]

def verify_entries(matches):
    """matches: list of (code, stride). Entry [p, p+s). Union must equal obs_zero."""
    z = set()
    for c,s in matches:
        p = codes[c]
        z.update(range(p, p+s))
    return z == obs_zero

solutions = []
tested = 0
for t3, t4, t5 in product(run3, run4, run5):
    matches = fixed + t3 + t4 + t5
    if not verify_entries(matches):
        continue
    # strides per match; distinct strides <= 2 (two tables)
    strides = sorted(set(s for c,s in matches))
    if len(strides) > 2:
        continue
    # table assignment: each match goes to a table whose stride == its stride.
    # If one distinct stride: all matches in one table? No - both tables exist; matches
    # with stride s can be in either table if that table's stride is s.
    # Enumerate (sA, sB) from strides (with repetition):
    stride_opts = [(strides[0], strides[0])] if len(strides)==1 else [(strides[0],strides[1]),(strides[1],strides[0])]
    for sA, sB in stride_opts:
        # assignment of matches to tables: match with stride s -> table with that stride.
        # matches with stride sA -> table A; stride sB -> table B. If sA==sB, free choice (2^k).
        idxA = [i for i,(c,s) in enumerate(matches) if s == sA]
        idxB = [i for i,(c,s) in enumerate(matches) if s == sB]
        if sA == sB:
            # all matches can go to either table; but both tables share stride -> try all subsets? 
            # Instead: treat as: all in A, all in B, or split - exponential. Start with all-in-one.
            assign_opts = [list(range(len(matches))), []]
        else:
            assign_opts = [idxA, idxB]  # forced
        for idx in assign_opts:
            if not idx and sA != sB:
                continue
            # matches in this list go to table with stride s (sA if idx is idxA...)
            # For sA==sB case: single table holds all (idx = all) or none.
            # We'll handle single-table-holds-all: put all matches in table A (sA).
            # (table B empty -> ignore)
            # matches: (code, stride)
            # offsets within table: u_i = (p_i - b)/s ; differences fixed.
            # Choose reference match i0=0: u_0 free; b = p_0 - s*u_0.
            # status pos_i = S + u_i = S + u_0 + (p_i - p_0)//s
            # visible: S+u_i in obs_status_set (and base byte nonzero); hidden: base byte zero.
            # enumerate S candidates and u_0 candidates:
            #   for each visible q and each i: u_0 = q - S - delta_i ... circular; instead:
            #   enumerate S in range, u_0 in range, check. Prune: S+u_0 must be valid status pos.
            s = sA  # single table stride (sA==sB case) or forced table stride
            # compute deltas from match 0
            p0 = codes[matches[0][0]]
            deltas = [(codes[c][1] - p0)//s for c,_ in matches]  # integer, may be negative
            # S range: status positions observed; u_0 range: b>=0 -> u_0 <= p_0/s
            umax = p0 // s
            # For speed: enumerate u_0 in 0..umax, S in (obs_status - u_0 - delta_i) candidates
            # Simpler: S candidates = {q - u_i} for q in obs_status, u_i = u_0 + delta_i.
            # Enumerate u_0 (0..umax) and for each, S candidates from q - u_0 - delta_0:
            for u0 in range(0, umax+1):
                b = p0 - s*u0
                if b < 0: break
                # all matches must have u_i >= 0 and even d (auto: d = p_i - b = s*u_i)
                us = [u0 + d for d in deltas]
                if min(us) < 0: continue
                # status positions = S + u_i; visible ones in obs_status_set
                # S candidates: for each obs_status q: S = q - u_i for some i (the visible writers)
                Sset = set(q - u for q in obs_status for u in us)
                for S in Sset:
                    if S < 0 or S + max(us) >= N: continue
                    # check: visible writers exactly cover obs_status; others base-zero
                    vis = set()
                    ok = True
                    for u in us:
                        q = S + u
                        if q in obs_status_set:
                            vis.add(q)
                        elif B[q] != 0:
                            ok = False; break
                    if ok and vis == obs_status_set:
                        solutions.append((matches, sA, sB, b, S, idx))
                        tested += 1
                        print("SOLUTION matches=", [(hex(c), s) for c,s in matches],
                              f"sA={sA} sB={sB} base={hex(b)} S={hex(S)}")

print("solutions:", len(solutions))