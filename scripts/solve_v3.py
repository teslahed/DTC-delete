#!/usr/bin/env python3
# Model FUN_00486cf0 general path (mirror inactive, M=0).
# Table A: base Ta, len La, stride u1. Table B: base Tb, len Lb, stride u6.
# Status base S, uVar5 status bytes/entry.
# For each selected code matched in a table:
#   idx = (code_off - base)/stride
#   code zeroed at base + idx*stride (+k)
#   status: if u5==0 -> 1 byte at S+idx ; else u5 bytes at S+idx*u5 (+k)
# 50 matched entries -> 50 status writes. 13 land on nonzero BASE bytes (the diff).
# Constraint: the 13 nonzero status offsets are covered by the 50 writes;
#             the other 37 writes land on BASE bytes that are already 0.

BASE = "/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin"
d = open(BASE, "rb").read()

DENSE = [0xce01a,0xce01c,0xce01e,0xce020,0xce022,0xce024,0xce026,0xce028,
 0xce1b2,0xce1b4,0xce1b6,0xce1b8,
 0xce23a,0xce23c,0xce23e,0xce240,
 0xce24a,0xce24c,0xce24e,0xce250,0xce252,0xce254,0xce256,0xce258,
 0xce5d2,0xce5d4,0xce5d6,0xce5d8,
 0xce66a,0xce66c,0xce66e,0xce670,
 0xce6e2,0xce6e4,0xce6e6,0xce6e8,0xce6ea,0xce6ec,0xce6ee,0xce6f0]
SPARSE = [0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28]
ALL = SPARSE + DENSE
STATUS = [0xce777,0xce778,0xce7aa,0xce7bb,0xce7bd,0xce7be,
          0xce82d,0xce82e,0xce831,0xce832,0xce841,0xce850,0xce851]
S = 0xce742
STATUS_SET = set(STATUS)

def status_offsets(codes, base, stride, u5):
    """Return list of status byte offsets written for these codes, or None if any code
    doesn't land on a stride-aligned slot."""
    out = []
    for o in codes:
        rel = o - base
        if rel < 0 or rel % stride != 0:
            return None
        idx = rel // stride
        if u5 == 0:
            out.append(S + idx)
        else:
            for k in range(u5):
                out.append(S + idx * u5 + k)
    return out

def valid(codes, base, stride, u5):
    so = status_offsets(codes, base, stride, u5)
    if so is None:
        return None
    sset = set(so)
    # 13 nonzero offsets must all be written
    if not STATUS_SET.issubset(sset):
        return None
    # every written offset NOT in the 13 must be a zero byte in BASE
    for off in sset:
        if off not in STATUS_SET:
            if off < len(d) and d[off] != 0:
                return None
    return so

sols = []
# table bases: search plausible ranges. Dense codes span 0xce01a..0xce6f0.
# Table base must be <= first dense code and aligned. Try a wide range.
for u1 in (1, 2, 4):
    for u6 in (1, 2, 4):
        for u5 in (0, 1, 2, 4):
            # Table A must contain all dense codes: Ta <= 0xce01a and Ta + La > 0xce6f0.
            # We don't know La, but Ta is the base; dense codes must be stride-aligned.
            # Search Ta in dense region start..first dense code.
            for Ta in range(0xcdd00, 0xce01a + 1, 2):
                # dense codes aligned to Ta with stride u1
                ok = all((o - Ta) % u1 == 0 for o in DENSE)
                if not ok:
                    continue
                soA = status_offsets(DENSE, Ta, u1, u5)
                if soA is None:
                    continue
                # Table B must contain all sparse codes.
                for Tb in range(0xcd500, 0xcd74a + 1, 2):
                    if all((o - Tb) % u6 == 0 for o in SPARSE):
                        soB = status_offsets(SPARSE, Tb, u6, u5)
                        if soB is None:
                            continue
                        allso = soA + soB
                        sset = set(allso)
                        if not STATUS_SET.issubset(sset):
                            continue
                        bad = [off for off in sset if off not in STATUS_SET and off < len(d) and d[off] != 0]
                        if not bad:
                            sols.append((u1, u6, u5, Ta, Tb))

print("solutions:", len(sols))
for s in sols[:30]:
    u1, u6, u5, Ta, Tb = s
    print(f"u1={u1} u6={u6} u5={u5} Ta={Ta:#x} Tb={Tb:#x}")