#!/usr/bin/env python3
"""Direct simulator: FUN_00486cf0 general path + post-call range ops.
Compare output to expected SVedit result byte-by-byte."""
BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
OUT  = '/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin'
B = bytearray(open(BASE, 'rb').read())
O = open(OUT, 'rb').read()
N = len(B)
S = 0xCE742
K = 1  # uVar5: 1 = 1-byte status writes

# Selection codes (10 codes, BE)
codes = [0x0402, 0x0401, 0x0545, 0x0546, 0x14a4, 0x14a5, 0x1490, 0x2455, 0x2454, 0x2453]

def simulate(sA, bA, lenA, sB, bB, lenB, range_ops):
    """Simulate FUN_00486cf0 general path + post-call range ops.
    range_ops: list of (start, end) file offsets to zero (from post-call code).
    Returns output bytearray."""
    R = bytearray(B)
    
    # Table A matches
    for p in range(N - 1):
        code = (B[p] << 8) | B[p + 1]
        if code not in codes:
            continue
        if p < bA or p >= bA + lenA:
            continue
        u = (p - bA) // sA
        start = bA + u * sA
        for j in range(sA):
            if start + j < N:
                R[start + j] = 0
        # Status write
        q = S + u
        if q < N:
            R[q] = 0
    
    # Table B matches
    for p in range(N - 1):
        code = (B[p] << 8) | B[p + 1]
        if code not in codes:
            continue
        if p < bB or p >= bB + lenB:
            continue
        u = (p - bB) // sB
        start = bB + u * sB
        for j in range(sB):
            if start + j < N:
                R[start + j] = 0
        q = S + u
        if q < N:
            R[q] = 0
    
    # Post-call range ops
    for start, end in range_ops:
        for q in range(start, end):
            if q < N:
                R[q] = 0
    
    return R

# Expected diff: find all bytes that differ
expected_diff = set()
for i in range(N):
    if B[i] != O[i]:
        expected_diff.add(i)

print(f"Expected diff bytes: {len(expected_diff)}")
print(f"Expected diff positions: {sorted(hex(i) for i in expected_diff)}")

# Test config: table A = (s=8, b=0xcd5a0), table B = (s=2, b=0xcdade)
# Range ops: 8 dense runs from diffaddr
range_ops = [
    (0xce01a, 0xce023), (0xce024, 0xce02a), (0xce1b2, 0xce1ba),
    (0xce23a, 0xce242), (0xce24a, 0xce25a), (0xce5d2, 0xce5da),
    (0xce66a, 0xce672), (0xce6e2, 0xce6f2),
]

R = simulate(8, 0xcd5a0, 0x20000, 2, 0xcdade, 543, range_ops)

# Compare: my simulation changes R[i] from B[i]; expected changes O[i] from B[i]
# A position is "produced" if R[i] != B[i] (my sim changed it)
# A position is "expected" if O[i] != B[i] (expected output changed it)
produced = set()
for i in range(N):
    if R[i] != B[i]:
        produced.add(i)

expected = set()
for i in range(N):
    if O[i] != B[i]:
        expected.add(i)

missing = expected - produced  # expected to change but my sim didn't
extra = produced - expected    # my sim changed but expected didn't

# Also verify: where both changed, do they match?
mismatch = set()
for i in produced & expected:
    if R[i] != O[i]:
        mismatch.add(i)

print(f"\nConfig: sA=8 bA=0xcd5a0 sB=2 bB=0xcdade")
print(f"Expected changes: {len(expected)}, Produced changes: {len(produced)}")
print(f"Missing: {sorted(hex(i) for i in missing)}")
print(f"Extra: {sorted(hex(i) for i in extra)}")
print(f"Value mismatches: {sorted(hex(i) for i in mismatch)}")
print(f"Perfect match: {len(missing) == 0 and len(extra) == 0 and len(mismatch) == 0}")
