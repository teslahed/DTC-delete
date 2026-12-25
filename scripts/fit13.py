#!/usr/bin/env python3
"""Search over S values with uVar5 = k (1, 2, 3, 4 byte status writes).
For uVar5=k: each match writes k bytes at [S + u*k, S + u*k + k).
Visible bytes are those where B[S + u*k + j] != 0.
"""
BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
B = bytearray(open(BASE, 'rb').read())
N = len(B)

sparse_positions = [0xcd74a, 0xcd754, 0xcdcfa, 0xcdcfc, 0xcdd1a, 0xcdd1c, 0xcdd1e, 0xcdd22, 0xcdd24, 0xcdd28]
status_addrs = [0xce777, 0xce778, 0xce7aa, 0xce7bb, 0xce7bd, 0xce7be, 0xce850, 0xce851]
obs_zero_runs = [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]
obs_zero = set()
for st,ln in obs_zero_runs: obs_zero.update(range(st,st+ln))

def u_of(p, b, s):
    d = p - b
    if d < 0: return None
    return d // s

def allowed_bases(p, s, allowedU):
    res = set()
    for u in allowedU:
        su = s*u
        if su > p: continue
        maxr = min(s, p - su + 1)
        for r in range(maxr):
            res.add(p - su - r)
    return res

def zero_range(p, b, s):
    u = u_of(p, b, s)
    if u is None: return None
    start = b + u*s
    return (start, start+s)

def check_S_k(S, k):
    """uVar5=k: writes k bytes at S+u*k .. S+u*k+k-1 per match.
    Returns solution or None."""
    # For each status addr, find which (u, j) it could come from:
    # addr = S + u*k + j, j in 0..k-1, u >= 0
    # => u = (addr - S - j) / k, must be integer >= 0
    visible_us = set()  # set of u values that produce visible writes
    addr_to_u = {}
    for addr in status_addrs:
        possible_us = []
        for j in range(k):
            diff = addr - S - j
            if diff >= 0 and diff % k == 0:
                u = diff // k
                possible_us.append(u)
        if not possible_us:
            return None  # this addr can't be produced
        addr_to_u[addr] = possible_us
        for u in possible_us:
            visible_us.add(u)
    
    # allowedU: visible_us U hidden (base-zero offsets)
    # Hidden: offsets where B[S+o]==0, but for uVar5=k, a "hidden u" means
    # all k bytes at S+u*k..S+u*k+k-1 are zero, OR some are zero and some visible.
    # Actually, allowed u values are those where the write doesn't produce
    # unexpected visible bytes. Let me define: u is allowed if writing k bytes
    # at S+u*k..+k-1 doesn't produce visible bytes outside status_addrs.
    # Simpler: u is allowed if all visible bytes from this write are in status_addrs.
    
    def write_visible_bytes(u):
        """Return set of visible (nonzero base) bytes written by this u."""
        vis = set()
        for j in range(k):
            q = S + u*k + j
            if q >= N: return None  # out of bounds
            if B[q] != 0:
                vis.add(q)
        return vis
    
    # Compute allowed U values (0 <= u <= some max)
    max_u = 500
    allowedU = set()
    for u in range(max_u + 1):
        vis = write_visible_bytes(u)
        if vis is None: continue
        if vis <= set(status_addrs):
            allowedU.add(u)
    
    if not visible_us <= allowedU:
        return None  # some visible u not allowed (would produce extra visible bytes)
    
    # Find table candidates
    candidates = []
    for s in range(1, 16):
        cand = None
        for p in sparse_positions:
            pcand = allowed_bases(p, s, allowedU)
            cand = pcand if cand is None else (cand & pcand)
            if not cand: break
        if not cand: continue
        for b in cand:
            us = [u_of(p, b, s) for p in sparse_positions]
            if any(u not in allowedU for u in us): continue
            # visible bytes from this table
            vis_bytes = set()
            for u in us:
                wv = write_visible_bytes(u)
                if wv is None: 
                    vis_bytes = None; break
                vis_bytes |= wv
            if vis_bytes is None: continue
            zeros = set()
            for p in sparse_positions:
                zr = zero_range(p, b, s)
                if zr: zeros.update(range(zr[0], zr[1]))
            candidates.append((s, b, us, zeros, vis_bytes))

    # Pairwise: combined visible bytes == set(status_addrs), combined zeroing == obs_zero
    target_vis = set(status_addrs)
    for i in range(len(candidates)):
        sA, bA, usA, zerosA, visA = candidates[i]
        for j in range(i, len(candidates)):
            sB, bB, usB, zerosB, visB = candidates[j]
            if visA | visB != target_vis:
                continue
            zeros = zerosA | zerosB
            zvis = set(q for q in zeros if B[q] != 0)
            if zvis != obs_zero:
                continue
            return (S, k, sA, bA, sB, bB)
    return None

solutions = []
for k in [1, 2, 3, 4]:
    print(f"=== uVar5 = {k} ===")
    for S in range(0xcd000, 0xce778):
        r = check_S_k(S, k)
        if r:
            solutions.append(r)
            print(f"SOLUTION S={hex(S)} k={k} sA={r[2]} bA={hex(r[3])} sB={r[4]} bB={hex(r[5])}")

print(f"\nTotal solutions: {len(solutions)}")