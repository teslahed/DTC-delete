#!/usr/bin/env python3
import struct

BASE_PATH = "/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin"
data = open(BASE_PATH, "rb").read()
print("base size", hex(len(data)))

DENSE = [
 0xce01a,0xce01c,0xce01e,0xce020,0xce022,0xce024,0xce026,0xce028,
 0xce1b2,0xce1b4,0xce1b6,0xce1b8,
 0xce23a,0xce23c,0xce23e,0xce240,
 0xce24a,0xce24c,0xce24e,0xce250,0xce252,0xce254,0xce256,0xce258,
 0xce5d2,0xce5d4,0xce5d6,0xce5d8,
 0xce66a,0xce66c,0xce66e,0xce670,
 0xce6e2,0xce6e4,0xce6e6,0xce6e8,0xce6ea,0xce6ec,0xce6ee,0xce6f0,
]
SPARSE = [0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28]
ALLCODES = SPARSE + DENSE
STATUS = [0xce777,0xce778,0xce7aa,0xce7bb,0xce7bd,0xce7be,
          0xce82d,0xce82e,0xce831,0xce832,0xce841,0xce850,0xce851]
S = 0xce742
STATUS_SET = set(STATUS)

# status byte values in BASE at the 13 offsets (should be nonzero)
print("base status values:", [(hex(o), hex(data[o])) for o in STATUS])

def idx_off(o, base, stride):
    d = o - base
    if d < 0 or d % stride != 0:
        return None
    return d // stride

def solve(uvar1, uvar6, uvar5, Ta, Tb):
    """Assign each code to table A (stride uvar1, base Ta) or B (stride uvar6, base Tb).
    Return list of (code, idx, status_offset) for matched codes, or None if a code unmatched."""
    res = []
    for o in ALLCODES:
        ia = idx_off(o, Ta, uvar1)
        ib = idx_off(o, Tb, uvar6)
        if ia is not None:
            res.append((o, ia, S + ia * uvar5))
        elif ib is not None:
            res.append((o, ib, S + ib * uvar5))
        else:
            return None
    return res

def check(res):
    sofs = set(r[2] for r in res)
    # all 13 status offsets must be written
    if not STATUS_SET.issubset(sofs):
        return False, "status offsets not covered"
    # for written offsets NOT in the 13, base byte must be zero
    for r in res:
        if r[2] not in STATUS_SET:
            if data[r[2]] != 0:
                return False, f"status {hex(r[2])} written but base nonzero"
    return True, "ok"

best = []
for uvar1 in (1, 2, 4):
    for uvar6 in (1, 2, 4):
        for uvar5 in (1, 2, 4):
            # Ta range: dense table base, before first dense code, in dense region
            for Ta in range(0xcdd00, 0xce020, 2):
                for Tb in range(0xcd500, 0xcd760, 2):
                    res = solve(uvar1, uvar6, uvar5, Ta, Tb)
                    if res is None:
                        continue
                    ok, msg = check(res)
                    if ok:
                        best.append((uvar1, uvar6, uvar5, Ta, Tb, res))

print("solutions:", len(best))
for b in best[:20]:
    u1, u6, u5, Ta, Tb, res = b
    print(f"u1={u1} u6={u6} u5={u5} Ta={Ta:#x} Tb={Tb:#x}")
    # show which codes go to which table
    a = [hex(o) for (o, i, s) in res if idx_off(o, Ta, u1) is not None]
    print("  A codes:", len(a))