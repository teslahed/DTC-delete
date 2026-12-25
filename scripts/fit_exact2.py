#!/usr/bin/env python3
"""Exact dual-table fitter v2: wide allowed set, strides 1-4, diagnostics."""
import re, sys
from itertools import product

BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
OUT  = '/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin'
B = bytearray(open(BASE, 'rb').read())
S = 0xce742
N_FILE = len(B)

codes = [
    (0x0402, 0xcd74a), (0x0401, 0xcd754),
    (0x0545, 0xcdcfa), (0x0546, 0xcdcfc),
    (0x14a4, 0xcdd1a), (0x14a5, 0xcdd1c), (0x1490, 0xcdd1e),
    (0x2455, 0xcdd22), (0x2454, 0xcdd24), (0x2453, 0xcdd28),
]
N = len(codes)
sparse = [(0xcd74a, 2), (0xcd754, 2), (0xcdcfa, 4), (0xcdd1a, 6), (0xcdd22, 4), (0xcdd28, 2)]
vis = {0x35, 0x36, 0x68, 0x79, 0x7b, 0x7c, 0x10e, 0x10f}
VIS_LIST = sorted(vis)

occ = {}
for c, p in codes:
    pat = bytes([c >> 8, c & 0xFF])
    occ[c] = [m.start() for m in re.finditer(re.escape(pat), bytes(B))]

# allowed offsets: visible + base-zero, scanned wide
SCAN = 0x20000
allowed = set(vis)
zero_cnt = 0
for r in range(SCAN):
    if S + r >= N_FILE:
        break
    if B[S + r] == 0:
        allowed.add(r)
        zero_cnt += 1
print(f"allowed={len(allowed)} visible={len(vis)} base-zero scanned={zero_cnt}", file=sys.stderr)

obs_zero = set(q for st, ln in sparse for q in range(st, st + ln))

def zero_span(p, b, s):
    start = b + ((p - b) // s) * s
    return (start, start + s)

def check_zero(matches):
    got = set()
    for p, b, s in matches:
        st, en = zero_span(p, b, s)
        for q in range(st, en):
            if B[q] != 0:
                got.add(q)
    return got == obs_zero

# precompute table options per (mask, s)
# option = (base, offs_dict {code_idx: offset}, cov bitmask over vis)
cache = {}
def table_options(mask, s):
    key = (mask, s)
    if key in cache:
        return cache[key]
    members = [i for i in range(N) if mask >> i & 1]
    opts = []
    if not members:
        cache[key] = [(None, {}, 0)]
        return cache[key]
    pos = [codes[i][1] for i in members]
    # base candidates from EVERY member: b = p_i - s*o for o in allowed (offsets may be negative)
    cand = set()
    for i in members:
        for o in allowed:
            b = codes[i][1] - s * o
            if b >= 0:
                cand.add(b)
    opts = []
    seen = set()
    for b in sorted(cand):
        if b in seen:
            continue
        seen.add(b)
        offs = {}
        ok = True
        for i in members:
            d = codes[i][1] - b
            if d < 0 or d % 2:
                ok = False
                break
            off = d // s
            if off not in allowed:
                ok = False
                break
            offs[i] = off
        if not ok:
            continue
        # window exclusivity
        maxp = max(pos)
        forb = []
        for j in range(N):
            if not (mask >> j & 1):
                forb.append(codes[j][1])
            else:
                for q in occ[codes[j][0]]:
                    if q != codes[j][1]:
                        forb.append(q)
        forb = [q for q in forb if q >= b]
        if maxp + 2 > (min(forb) if forb else N_FILE):
            continue
        cov = 0
        for i, o in offs.items():
            if o in vis:
                cov |= 1 << VIS_LIST.index(o)
        opts.append((b, offs, cov))
    cache[key] = opts
    return opts

FULL = (1 << len(VIS_LIST)) - 1
solutions = []
stats = {'assign': 0, 'cov': 0, 'zero': 0}

for assign in product([1, 2, 3], repeat=N):
    stats['assign'] += 1
    maskA = sum(1 << i for i in range(N) if assign[i] & 1)
    maskB = sum(1 << i for i in range(N) if assign[i] & 2)
    for sA in (1, 2, 3, 4):
        for sB in (1, 2, 3, 4):
            for bA, offsA, covA in table_options(maskA, sA):
                for bB, offsB, covB in table_options(maskB, sB):
                    if covA | covB != FULL:
                        continue
                    stats['cov'] += 1
                    matches = [(codes[i][1], bA, sA) for i in offsA] + \
                              [(codes[i][1], bB, sB) for i in offsB]
                    if check_zero(matches):
                        stats['zero'] += 1
                        solutions.append((assign, sA, bA, dict(offsA), sB, bB, dict(offsB)))

print("stats:", stats)
print("solutions:", len(solutions))
for sol in solutions[:30]:
    assign, sA, bA, offsA, sB, bB, offsB = sol
    print(f"assign={''.join(map(str,assign))} sA={sA} bA={hex(bA) if bA is not None else None} "
          f"sB={sB} bB={hex(bB) if bB is not None else None}")
    print("  A:", {hex(codes[i][0]): o for i, o in sorted(offsA.items())})
    print("  B:", {hex(codes[i][0]): o for i, o in sorted(offsB.items())})