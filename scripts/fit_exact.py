#!/usr/bin/env python3
"""Exact dual-table fitter for FUN_00486cf0 general path.

Model (from helper_486cf0.c, general path lines 209-279):
- Table T has base b (field +0xdc for A, +0xe0 for B), length L (field +0xd4/+0xd8),
  stride s (uVar1 for A, uVar6 for B), status base S (+0xe4 & 0xffffff), uVar5 (+0xe4 >> 24).
- Scan selection buffer (param_2, param_3 bytes, step 2) against window [b, b+L).
- On match at window offset off: zero s bytes at entry-aligned start b + (off//s)*s;
  status write at S + uVar3 where uVar3 = off//s (uVar5==0) or S + uVar3*uVar5 (uVar5!=0, uVar5 bytes).
- Both tables share the same S.
"""
import re, sys
from itertools import product

BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
OUT  = '/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin'
B = bytearray(open(BASE, 'rb').read())
O = open(OUT, 'rb').read()
S = 0xce742

# selected codes with their zeroed positions (from diff/sparse runs)
codes = [
    (0x0402, 0xcd74a), (0x0401, 0xcd754),
    (0x0545, 0xcdcfa), (0x0546, 0xcdcfc),
    (0x14a4, 0xcdd1a), (0x14a5, 0xcdd1c), (0x1490, 0xcdd1e),
    (0x2455, 0xcdd22), (0x2454, 0xcdd24), (0x2453, 0xcdd28),
]
N = len(codes)

# observed sparse zero runs (table-match zeroing only)
sparse = [(0xcd74a, 2), (0xcd754, 2), (0xcdcfa, 4), (0xcdd1a, 6), (0xcdd22, 4), (0xcd74a + 0x5de, 2)]
sparse[-1] = (0xcdd28, 2)

# observed single-byte status diffs (visible)
vis = {0x35, 0x36, 0x68, 0x79, 0x7b, 0x7c, 0x10e, 0x10f}  # rel S: 53,54,104,121,123,124,270,271

# all occurrences of each selected code in the base file (for window exclusivity)
# codes stored big-endian (high byte first) - confirmed by run leading bytes
occ = {}
for c, p in codes:
    pat = bytes([c >> 8, c & 0xFF])
    pos = [m.start() for m in re.finditer(re.escape(pat), bytes(B))]
    occ[c] = pos
print("occurrence counts:", {hex(c): len(v) for c, v in occ.items()}, file=sys.stderr)

# allowed status offsets: visible + base-zero bytes rel S
allowed = set(vis)
for r in range(0, 400):
    if B[S + r] == 0:
        allowed.add(r)
print("allowed offsets:", len(allowed), "visible:", len(vis), file=sys.stderr)

def status_off(p, b, s, u5):
    # returns list of offsets rel S written by a match at p in table (b,s)
    u3 = (p - b) // s
    if u5 == 0:
        return [u3]
    return [u3 * u5 + k for k in range(u5)]

def zero_span(p, b, s):
    start = b + ((p - b) // s) * s
    return (start, start + s)

# observed sparse runs as a set of zeroed byte positions
obs_zero = set(q for st, ln in sparse for q in range(st, st + ln))

def check_zero_runs(matches):
    """matches: list of (p, b, s). Zeroing only shows in the diff where base byte != 0."""
    got = set()
    for p, b, s in matches:
        st, en = zero_span(p, b, s)
        for q in range(st, en):
            if B[q] != 0:
                got.add(q)
    return got == obs_zero

# enumerate assignments: each code -> subset of {A, B} (1=A, 2=B, 3=both)
# For each table, enumerate (mask, stride, base) with window exclusivity.
# Then check coverage of vis and exact zero runs.

solutions = []

# precompute for each (mask, s): list of valid bases (window exclusivity + offsets in allowed)
# mask over codes; s in 1..4 (run lengths observed: 2,4,6 -> s must divide these; s in {1,2} mostly, allow up to 4)
def table_options(mask, s):
    """Return list of (base, offsets) valid for this table."""
    members = [i for i in range(N) if mask >> i & 1]
    if not members:
        return [(None, [])]
    pos = [codes[i][1] for i in members]
    # candidate bases: base must be <= min pos, and for each member offset in allowed
    # base = p_min - s*o for o in allowed with s*o <= p_min - 0 ... also offsets for others
    opts = []
    for pmin in [min(pos)]:
        for o in allowed:
            b = pmin - s * o
            if b < 0:
                continue
            offs = {}
            ok = True
            for i in members:
                off = (codes[i][1] - b) // s
                if off not in allowed or (codes[i][1] - b) % s:
                    ok = False
                    break
                offs[i] = off
            if not ok:
                continue
            # window exclusivity: window [b, b+L) contains exactly the members' positions
            # L is free, but must exclude non-member selected codes and other occurrences
            maxp = max(pos)
            # forbidden positions >= b: non-member codes + other occurrences of member codes
            forb = []
            for j in range(N):
                if not (mask >> j & 1):
                    forb.append(codes[j][1])
                else:
                    for q in occ[codes[j][0]]:
                        if q != codes[j][1]:
                            forb.append(q)
            forb = [q for q in forb if q >= b]
            min_end = maxp + 2  # window must cover max member position (2-byte code)
            max_end = min(forb) if forb else 0x200000
            if min_end > max_end:
                continue
            opts.append((b, offs))
    return opts

for assign in product([1, 2, 3], repeat=N):
    maskA = sum(1 << i for i in range(N) if assign[i] & 1)
    maskB = sum(1 << i for i in range(N) if assign[i] & 2)
    for sA in (2,):
        for sB in (2,):
            optsA = table_options(maskA, sA)
            optsB = table_options(maskB, sB)
            for bA, offsA in optsA:
                for bB, offsB in optsB:
                    offs = set()
                    for i, o in offsA.items():
                        offs.add(o)
                    for i, o in offsB.items():
                        offs.add(o)
                    if not vis <= offs:
                        continue
                    # zero-run geometry check
                    matchesA = [(codes[i][1], bA, sA) for i in offsA]
                    matchesB = [(codes[i][1], bB, sB) for i in offsB]
                    if check_zero_runs(matchesA + matchesB):
                        solutions.append((assign, sA, bA, offsA, sB, bB, offsB))

print("solutions:", len(solutions))
for sol in solutions[:20]:
    assign, sA, bA, offsA, sB, bB, offsB = sol
    print("assign:", ''.join(str(a) for a in assign), "sA", sA, "bA", hex(bA) if bA is not None else None,
          "sB", sB, "bB", hex(bB) if bB is not None else None)
    print("  offsA:", {hex(codes[i][0]): o for i, o in sorted(offsA.items())})
    print("  offsB:", {hex(codes[i][0]): o for i, o in sorted(offsB.items())})