#!/usr/bin/env python3
"""Fitter v5: correct floor-u model + exclusive assignment over (sA,sB).

Model (uVar5==0, 1-byte status writes):
  table T: base bT, stride sT
  code p matches T iff u = floor((p - bT)/sT) >= 0 and u in allowedU
  zero [bT + u*sT, bT + u*sT + sT)  (= [p - (d%sT), ...+sT))
  status write at S + u
Exclusive assignment: each code matched by exactly one table (the other table
must NOT have u in allowedU for it).
allowedU = visible status offsets {53,54,104,121,123,124,270,271}
           U hidden base-zero {16,107} U {171..260}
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

obs_zero_runs = [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]
obs_zero = set()
for st,ln in obs_zero_runs: obs_zero.update(range(st,st+ln))
obs_status = [0xce777,0xce778,0xce7aa,0xce7bb,0xce7bd,0xce7be,0xce850,0xce851]
obs_status_set = set(obs_status)

allowedU = set(q - S for q in obs_status) | {16, 107} | set(range(171, 261))
LEN = 0x20000

def allowed_bases(p, s):
    """{b : u=floor((p-b)/s) in allowedU, b>=0, u>=0}"""
    res = set()
    for u in allowedU:
        su = s * u
        if su > p:  # b = p-su-r >=0 needs su<=p (r>=0)
            continue
        maxr = min(s, p - su + 1)
        for r in range(maxr):
            res.add(p - su - r)
    return res

def u_of(p, b, s):
    d = p - b
    if d < 0 or d >= LEN:
        return None
    return d // s

def verify(sA, bA, sB, bB, assign):
    """assign[i] in {0,1}: 0=tableA, 1=tableB. Exclusive."""
    zeros = set()
    status = set()
    for i,(c,p) in enumerate(codes):
        b, s = (bA, sA) if assign[i]==0 else (bB, sB)
        u = u_of(p, b, s)
        if u is None or u not in allowedU:
            return False
        # other table must NOT match (exclusive)
        b2, s2 = (bB, sB) if assign[i]==0 else (bA, sA)
        u2 = u_of(p, b2, s2)
        if u2 is not None and u2 in allowedU:
            return False
        start = b + u * s
        zeros.update(range(start, start + s))
        status.add(S + u)
    # zero check: nonzero-base bytes zeroed == obs_zero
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

# Single-table case: all codes in table A, table B unused.
print("== single table A ==")
for sA in range(1, 16):
    cand = allowed_bases(codes[0][1], sA)
    for i in range(1, NC):
        cand &= allowed_bases(codes[i][1], sA)
    for bA in cand:
        count += 1
        if verify(sA, bA, 1, 0, [0]*NC):
            solutions.append(('singleA', sA, bA))
            print(f'SOLUTION singleA sA={sA} bA={hex(bA)}')

# Two-table exclusive assignments.
import itertools
print("== two table exclusive ==")
for mask in range(1, (1<<NC)-1):
    assign = [(mask >> i) & 1 for i in range(NC)]
    X = [i for i in range(NC) if assign[i]==0]
    Y = [i for i in range(NC) if assign[i]==1]
    for sA in range(1, 16):
        candA = allowed_bases(codes[X[0]][1], sA)
        for i in X[1:]:
            candA &= allowed_bases(codes[i][1], sA)
        if not candA: continue
        # filter: no Y code matches A
        candA = [b for b in candA if all(u_of(codes[i][1], b, sA) not in (allowedU) for i in Y)]
        if not candA: continue
        for sB in range(1, 16):
            candB = allowed_bases(codes[Y[0]][1], sB)
            for i in Y[1:]:
                candB &= allowed_bases(codes[i][1], sB)
            if not candB: continue
            candB = [b for b in candB if all(u_of(codes[i][1], b, sB) not in allowedU for i in X)]
            if not candB: continue
            for bA in candA:
                for bB in candB:
                    count += 1
                    if verify(sA, bA, sB, bB, assign):
                        solutions.append(('dual', sA, bA, sB, bB, assign))
                        print(f"SOLUTION dual sA={sA} bA={hex(bA)} sB={sB} bB={hex(bB)} assign={assign}")

print("checked:", count, "solutions:", len(solutions))