#!/usr/bin/env python3
"""Verify: zero 10 code positions + 8 status bytes + 8 dense ranges + stamp == expected output."""
BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
OUT  = '/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin'

B = bytearray(open(BASE, 'rb').read())
O = open(OUT, 'rb').read()
N = len(B)

R = bytearray(B)

# 1. Zero the 10 DTC code positions (2 bytes each)
dtc_positions = [
    0xcd74a, 0xcd754,   # 0402, 0401
    0xcdcfa, 0xcdcfc,   # 0545, 0546
    0xcdd1a, 0xcdd1c, 0xcdd1e,  # 14a4, 14a5, 1490
    0xcdd22, 0xcdd24, 0xcdd28,  # 2455, 2454, 2453
]
for p in dtc_positions:
    R[p] = 0
    R[p+1] = 0

# 2. Zero 8 dense ranges (from diffaddr)
dense_ranges = [
    (0xce01a, 0xce023), (0xce024, 0xce02a), (0xce1b2, 0xce1ba),
    (0xce23a, 0xce242), (0xce24a, 0xce25a), (0xce5d2, 0xce5da),
    (0xce66a, 0xce672), (0xce6e2, 0xce6f2),
]
for st, en in dense_ranges:
    for q in range(st, en):
        R[q] = 0

# 3. Zero 8 status bytes
status_addrs = [0xce777, 0xce778, 0xce7aa, 0xce7bb, 0xce7bd, 0xce7be, 0xce850, 0xce851]
for q in status_addrs:
    R[q] = 0

# 4. Write stamp at 0xFDFF8
R[0xFDFF8:0xFDFFC] = b'\x5c\x50\xd3\xe7'  # stamp as stored on disk

# Compare
changed = set()
for i in range(N):
    if R[i] != B[i]:
        changed.add(i)

expected = set()
for i in range(N):
    if O[i] != B[i]:
        expected.add(i)

missing = expected - changed
extra = changed - expected
mismatch = set()
for i in changed & expected:
    if R[i] != O[i]:
        mismatch.add(i)

print(f"Expected changes: {len(expected)}, Produced changes: {len(changed)}")
print(f"Missing: {sorted(hex(i) for i in missing)}")
print(f"Extra: {sorted(hex(i) for i in extra)}")
print(f"Value mismatches: {sorted(hex(i) for i in mismatch)}")
print(f"PERFECT MATCH: {len(missing) == 0 and len(extra) == 0 and len(mismatch) == 0}")
