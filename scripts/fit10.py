#!/usr/bin/env python3
"""Two-table search with variable window length for table B.

Table A: from sparse codes (must all match, zeroing == obs_zero for A's portion).
Table B: produces missing visible u's (270/271) with short window.
"""
BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
B = bytearray(open(BASE, 'rb').read())
N = len(B)
S = 0xce742

codes_info = [
    (0x0402, '0402'), (0x0401, '0401'),
    (0x0545, '0545'), (0x0546, '0546'),
    (0x14a4, '14a4'), (0x14a5, '14a5'), (0x1490, '1490'),
    (0x2455, '2455'), (0x2454, '2454'), (0x2453, '2453'),
]
sparse_positions = [0xcd74a, 0xcd754, 0xcdcfa, 0xcdcfc, 0xcdd1a, 0xcdd1c, 0xcdd1e, 0xcdd22, 0xcdd24, 0xcdd28]

VISIBLE = {53, 54, 104, 121, 123, 124, 270, 271}
obs_zero_runs = [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]
obs_zero = set()
for st,ln in obs_zero_runs: obs_zero.update(range(st,st+ln))
HIDDEN = {16, 107} | set(range(171, 261))
allowedU = VISIBLE | HIDDEN

# All occurrences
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

def allowed_bases(p, s):
    res = set()
    for u in allowedU:
        su = s*u
        if su > p: continue
        maxr = min(s, p - su + 1)
        for r in range(maxr):
            res.add(p - su - r)
    return res

def zeroing_for(p, b, s):
    """Return zeroed byte range [start, start+s) for code at p matching table (b,s), or None."""
    u = u_of(p, b, s)
    if u is None: return None
    start = b + u * s
    return (start, start + s)

def check_table_zeroing(b, s, positions):
    """Check that zeroing for these positions hits nonzero-base bytes only within obs_zero."""
    zeros = set()
    for p in positions:
        zr = zeroing_for(p, b, s)
        if zr is None: continue
        zeros.update(range(zr[0], zr[1]))
    zvis = set(q for q in zeros if B[q] != 0)
    return zvis <= obs_zero, zeros

# --- Step 1: Find table-A candidates from sparse codes ---
# For each sA, find bA such that ALL sparse codes map to allowedU and zeroing is valid
print("=== Finding table-A candidates ===")
tA_candidates = []  # (sA, bA, visA, zerosA)
for sA in range(1, 16):
    cand = None
    for p in sparse_positions:
        pcand = allowed_bases(p, sA)
        cand = pcand if cand is None else (cand & pcand)
        if not cand: break
    if not cand: continue
    for bA in cand:
        # compute u for each sparse code
        us = [u_of(p, bA, sA) for p in sparse_positions]
        if any(u not in allowedU for u in us): continue
        visA = {u for u in us if u in VISIBLE}
        ok, zerosA = check_table_zeroing(bA, sA, sparse_positions)
        if not ok: continue
        tA_candidates.append((sA, bA, visA, zerosA, us))
print(f"table-A candidates: {len(tA_candidates)}")
for sA, bA, visA, zerosA, us in tA_candidates[:20]:
    print(f"  sA={sA} bA={hex(bA)} visA={sorted(visA)} us={us}")

# --- Step 2: For each tA, find table-B for missing visible u's ---
print("\n=== Finding table-B candidates ===")
solutions = []
for sA, bA, visA, zerosA, usA in tA_candidates:
    missing = VISIBLE - visA
    if not missing:
        # table A already covers all visible; table B can be empty/unused
        # check: zerosA nonzero-base == obs_zero
        zvis = set(q for q in zerosA if B[q] != 0)
        if zvis == obs_zero:
            solutions.append((sA, bA, None, None, visA, set()))
            print(f"SOLUTION single-table-A: sA={sA} bA={hex(bA)} visA={sorted(visA)}")
        continue
    
    # table B must produce 'missing' visible u's
    # Try: bB from any code occurrence at u_target in missing
    for p_occ, val_occ in all_occ:
        for sB in range(1, 16):
            for u_target in missing:
                su = sB * u_target
                if su > p_occ: continue
                for r in range(sB):
                    bB = p_occ - su - r
                    if bB < 0: continue
                    # Check table B with this (sB, bB): which occurrences match?
                    # Use window [bB, bB + LEN) but check constraints
                    visB = set()
                    zerosB = set()
                    ok = True
                    for p2, val2 in all_occ:
                        u2 = u_of(p2, bB, sB)
                        if u2 is None: continue
                        if u2 not in allowedU:
                            ok = False; break
                        if u2 in VISIBLE:
                            visB.add(u2)
                        zr = zeroing_for(p2, bB, sB)
                        if zr:
                            zerosB.update(range(zr[0], zr[1]))
                    if not ok: continue
                    # visible from B must be subset of missing (or overlap with visA is OK too)
                    # Actually visible from B can be anything in VISIBLE; combined must == VISIBLE
                    # But B's visible must not include anything outside VISIBLE (already ensured by allowedU)
                    zvisB = set(q for q in zerosB if B[q] != 0)
                    if not (zvisB <= obs_zero): continue
                    
                    # Combined check
                    vis_combined = visA | visB
                    if vis_combined != VISIBLE: continue
                    zeros_combined = zerosA | zerosB
                    zvis_combined = set(q for q in zeros_combined if B[q] != 0)
                    if zvis_combined != obs_zero: continue
                    
                    solutions.append((sA, bA, sB, bB, visA, visB))
                    print(f"SOLUTION sA={sA} bA={hex(bA)} sB={sB} bB={hex(bB)} "
                          f"visA={sorted(visA)} visB={sorted(visB)}")

print(f"\nsolutions: {len(solutions)}")