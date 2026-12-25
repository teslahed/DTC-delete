#!/usr/bin/env python3
"""Exhaustive non-exclusive 2-table general path (uVar5=0, 1-byte status at S+u).
Every code matches both tables; u_A, u_B must both be in allowedU.
Visible union must == VISIBLE; no code may produce two different visible u's.
Zeroing union's nonzero-base bytes == obs_zero.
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
VISIBLE = {53, 54, 104, 121, 123, 124, 270, 271}
obs_zero_runs = [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]
obs_zero = set()
for st,ln in obs_zero_runs: obs_zero.update(range(st,st+ln))
allowedU = VISIBLE | {16, 107} | set(range(171, 261))
LEN = 0x20000

def allowed_bases(p, s):
    res = set()
    for u in allowedU:
        su = s * u
        if su > p: continue
        maxr = min(s, p - su + 1)
        for r in range(maxr):
            res.add(p - su - r)
    return res

def u_of(p, b, s):
    d = p - b
    if d < 0 or d >= LEN: return None
    return d // s

solutions = []
count = 0
# bA anchored on 0402, bB anchored on 0545 (cluster) - both must match somewhere
for sA in range(1, 16):
    bAcands = allowed_bases(codes[0][1], sA)   # 0402 -> A
    for sB in range(1, 16):
        bBcands = allowed_bases(codes[2][1], sB)  # 0545 -> B
        for bA in bAcands:
            # precompute u_A for all codes
            uA = [u_of(p, bA, sA) for c,p in codes]
            if any(u is None or u not in allowedU for u in uA):
                continue
            visA = {u for u in uA if u in VISIBLE}
            for bB in bBcands:
                count += 1
                uB = [u_of(p, bB, sB) for c,p in codes]
                if any(u is None or u not in allowedU for u in uB):
                    continue
                visB = {u for u in uB if u in VISIBLE}
                # no code with two different visible u's
                ok = True
                for i in range(NC):
                    if uA[i] in VISIBLE and uB[i] in VISIBLE and uA[i] != uB[i]:
                        ok = False; break
                if not ok: continue
                if visA | visB != VISIBLE:
                    continue
                # zeroing
                zeros = set()
                for i in range(NC):
                    zeros.update(range(bA + uA[i]*sA, bA + uA[i]*sA + sA))
                    zeros.update(range(bB + uB[i]*sB, bB + uB[i]*sB + sB))
                zvis = set(q for q in zeros if B[q] != 0)
                if zvis != obs_zero:
                    continue
                solutions.append((sA,bA,sB,bB))
                print(f"SOLUTION sA={sA} bA={hex(bA)} sB={sB} bB={hex(bB)} visA={sorted(visA)} visB={sorted(visB)}")

print("checked:", count, "solutions:", len(solutions))