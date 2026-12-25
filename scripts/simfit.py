#!/usr/bin/env python3
"""Brute-force fitter: simulate FUN_00486cf0 general path exactly, compare to observed diff.

Model (uVar5==0, both tables share S):
  table T: base bT, stride sT, window [bT, bT+lenT)
  match: selection code (2B, BE) at window offset local_10 (even), pos p = bT + local_10
         uVar3 = local_10 // sT
         zero sT bytes at bT + uVar3*sT  (entry-aligned)
         write 1 zero byte at S + uVar3
Observed diff (sparse region): zero runs + 8 single-byte status runs.
Selection buffer: 10 codes (BE), order = file order. Three calls use 3 buffers;
we try the 10-code single-buffer model first (superset effect identical if extra
buffer codes match nothing).
"""
import re, sys
from itertools import product

BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
OUT  = '/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin'
B = bytearray(open(BASE, 'rb').read())
O = open(OUT, 'rb').read()
N = len(B)

codes = [
    (0x0402, 0xcd74a), (0x0401, 0xcd754),
    (0x0545, 0xcdcfa), (0x0546, 0xcdcfc),
    (0x14a4, 0xcdd1a), (0x14a5, 0xcdd1c), (0x1490, 0xcdd1e),
    (0x2455, 0xcdd22), (0x2454, 0xcdd24), (0x2453, 0xcdd28),
]
NC = len(codes)

# observed sparse zero runs (absolute, from diffaddr)
obs_zero_runs = [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]
obs_zero = set()
for st,ln in obs_zero_runs:
    obs_zero.update(range(st, st+ln))

# observed status runs (single bytes)
obs_status = [0xce777,0xce778,0xce7aa,0xce7bb,0xce7bd,0xce7be,0xce850,0xce851]
obs_status_set = set(obs_status)

# precompute: diff byte set (sparse+status region only; dense/stamp handled separately)
diff_sparse_status = set()
for q in range(0xcd700, 0xcff00):
    if B[q] != O[q]:
        diff_sparse_status.add(q)
expect = obs_zero | obs_status_set
# sanity
assert diff_sparse_status == expect, (sorted(diff_sparse_status ^ expect)[:20])

# base-zero offsets relative to a candidate S: need allowed set for arbitrary S.
# Status write at S+u: visible iff B[S+u] != 0. We'll check directly per candidate.

def simulate(assign, sA, bA, sB, bB, S, lenA, lenB):
    """assign[i] in {0,1,2,3}: bit0=in A, bit1=in B. Returns (zero_set, status_set) or None on invalid."""
    zeros = set()
    status = set()
    for i in range(NC):
        c, p = codes[i]
        a = assign[i]
        for T in (0, 1):
            if not (a >> T & 1):
                continue
            b, s, ln = (bA, sA, lenA) if T == 0 else (bB, sB, lenB)
            d = p - b
            if d < 0 or d >= ln or d % 2:
                return None  # code must match at even offset within window
            u = d // s
            start = b + u * s
            if start != p:
                return None  # entry must align exactly at code pos (observed runs start at code)
            for q in range(start, start + s):
                zeros.add(q)
            status.add(S + u)
    return zeros, status

def check(assign, sA, bA, sB, bB, S, lenA, lenB):
    r = simulate(assign, sA, bA, sB, bB, S, lenA, lenB)
    if r is None:
        return False
    zeros, status = r
    if zeros != obs_zero:
        return False
    # visible status writes must be exactly obs_status; hidden ones (base-zero) allowed
    for q in status:
        if q in obs_status_set:
            continue
        if q < 0 or q >= N:
            return False
        if B[q] != 0:
            return False  # nonzero base byte -> visible diff not observed
    # every obs_status must be written AND base byte nonzero (it is, they're visible)
    for q in obs_status_set:
        if q not in status:
            return False
    return True

# window lengths: unknown; codes must fit. Use generous lengths, check d < len.
# lenA/lenB >= max(d)+2 for members. We'll set len = 0x10000 and rely on other checks?
# No: len affects which codes match. Since all 10 codes must match somewhere, and
# windows are per-table, set lenA/lenB large enough to include all code positions
# (upper bounds). Extra window bytes beyond codes are harmless (no other matches
# unless buffer codes occur there - we assume buffer = these 10 codes only).
LEN = 0x20000

solutions = []
count = 0
# strides 1..15 (per decomp: up to 15); both tables same stride values allowed
for sA in range(1, 16):
    for sB in range(1, 16):
        # bases: derive from requirement that runs start exactly at code positions.
        # For each code in table T: bT ≡ p (mod sT). Collect candidate bases from
        # first code of each table... too many combos. Instead: enumerate assignments,
        # and for each, bases are pinned by congruences + one free offset per table.
        for assign in product([1,2,3], repeat=NC):
            # group by table
            inA = [i for i in range(NC) if assign[i] & 1]
            inB = [i for i in range(NC) if assign[i] & 2]
            if not inA and not inB:
                continue
            # candidate bases for A: bA = p - sA*u, u >= 0, and for all i in inA:
            # (p_i - bA) even (auto if sA even? no) and >= 0, and u_i = (p_i-bA)/sA.
            # Also status writes S+u_i: S unknown -> we solve S from visible matches.
            # Enumerate bA from first member with u in 0..some range, then check others.
            bA_cands = []
            if inA:
                p0 = codes[inA[0]][1]
                for u in range(0, 2000):
                    b = p0 - sA * u
                    if b < 0:
                        break
                    ok = True
                    for i in inA:
                        d = codes[i][1] - b
                        if d < 0 or d % 2:
                            ok = False; break
                    if ok:
                        bA_cands.append(b)
            bB_cands = []
            if inB:
                p0 = codes[inB[0]][1]
                for u in range(0, 2000):
                    b = p0 - sB * u
                    if b < 0:
                        break
                    ok = True
                    for i in inB:
                        d = codes[i][1] - b
                        if d < 0 or d % 2:
                            ok = False; break
                    if ok:
                        bB_cands.append(b)
            for bA in (bA_cands if inA else [None]):
                for bB in (bB_cands if inB else [None]):
                    count += 1
                    # solve S: for each match, status pos = S + u. Visible ones must hit obs_status.
                    # u values:
                    us = []
                    if inA:
                        for i in inA:
                            us.append((codes[i][1] - bA) // sA)
                    if inB:
                        for i in inB:
                            us.append((codes[i][1] - bB) // sB)
                    # S candidates: S = q - u for each (q in obs_status, u in us)
                    S_cands = set()
                    for q in obs_status:
                        for u in us:
                            S_cands.add(q - u)
                    for S in S_cands:
                        if check(assign, sA, bA, sB, bB, S, LEN, LEN):
                            solutions.append((assign, sA, bA, sB, bB, S))
                            print("SOLUTION:", 'assign=', ''.join(map(str, assign)),
                                  f'sA={sA} bA={hex(bA) if bA is not None else None} '
                                  f'sB={sB} bB={hex(bB) if bB is not None else None} S={hex(S)}')

print("checked:", count, "solutions:", len(solutions))