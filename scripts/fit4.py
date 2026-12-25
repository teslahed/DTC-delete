#!/usr/bin/env python3
"""Clean brute-force fitter for FUN_00486cf0 general path.

Enumerate (sA, bA, sB, bB). For each code, check alignment in A and/or B:
  match in T iff (p-bT) >= 0, (p-bT) % sT == 0, u=(p-bT)//sT in allowedU.
Simulate: zero [p, p+sT) per match; status write at S+u per match.
Check: {q in zeros : B[q]!=0} == obs_zero  AND  visible status == obs_status
        AND  every obs_status covered  AND  every code matches >=1 table.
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

obs_zero_runs = [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]
obs_zero = set()
for st,ln in obs_zero_runs: obs_zero.update(range(st,st+ln))
obs_status = [0xce777,0xce778,0xce7aa,0xce7bb,0xce7bd,0xce7be,0xce850,0xce851]
obs_status_set = set(obs_status)

# allowed u: visible offsets (q-S) + hidden base-zero offsets
allowedU = set(q - S for q in obs_status)          # {53,54,104,121,123,124,270,271}
allowedU |= {16, 107}
allowedU |= set(range(171, 261))
print('allowedU size:', len(allowedU), 'min', min(allowedU), 'max', max(allowedU))

LEN = 0x20000  # generous window

def test(sA, bA, sB, bB):
    zeros = set()
    status = set()
    matched = [False]*len(codes)
    for i,(c,p) in enumerate(codes):
        # table A
        d = p - bA
        if 0 <= d < LEN and d % sA == 0:
            u = d // sA
            if u in allowedU:
                matched[i] = True
                zeros.update(range(p, p+sA))
                status.add(S + u)
        # table B
        d = p - bB
        if 0 <= d < LEN and d % sB == 0:
            u = d // sB
            if u in allowedU:
                matched[i] = True
                zeros.update(range(p, p+sB))
                status.add(S + u)
    if not all(matched):
        return False
    # zero check: nonzero-base bytes zeroed must equal obs_zero exactly
    zvis = set(q for q in zeros if B[q] != 0)
    if zvis != obs_zero:
        return False
    # status check
    vis = set()
    for q in status:
        if q < 0 or q >= N:
            return False
        if B[q] != 0:
            vis.add(q)
    if vis != obs_status_set:
        return False
    return True

solutions = []
count = 0
# bA candidates from 0402 (must match somewhere; try A and B bases from each code)
# For table A: bA = p0 - sA*u for 0402, u in allowedU
# For table B: bB = p0 - sB*u for some code; use 0545 as anchor, but also try 0402
def base_cands(p0, s):
    return [p0 - s*u for u in allowedU if p0 - s*u >= 0]

for sA in range(1, 16):
    bAcands = base_cands(0xcd74a, sA)  # 0402 anchor for A
    for sB in range(1, 16):
        # bB anchor: try 0545 (cluster) and 0401
        bBcands = set(base_cands(0xcdcfa, sB)) | set(base_cands(0xcd754, sB))
        for bA in bAcands:
            for bB in bBcands:
                count += 1
                if test(sA, bA, sB, bB):
                    solutions.append((sA, bA, sB, bB))
                    print(f'SOLUTION sA={sA} bA={hex(bA)} sB={sB} bB={hex(bB)}')

print('checked:', count, 'solutions:', len(solutions))