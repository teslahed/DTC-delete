BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S = 0xce742
codes = {0x0402:0xcd74a, 0x0401:0xcd754, 0x0545:0xcdcfa, 0x0546:0xcdcfc,
         0x14a4:0xcdd1a, 0x14a5:0xcdd1c, 0x1490:0xcdd1e,
         0x2455:0xcdd22, 0x2454:0xcdd24, 0x2453:0xcdd28}
cl = sorted(codes.items(), key=lambda kv: kv[1])  # sorted by pos
VIS = {53,54,104,121,123,124,270,271}
# hidden = base-zero offsets in status region 0..300
HID = set(o for o in range(0,301) if BASE[S+o]==0 and o not in VIS)
W = VIS | HID
print("VIS", sorted(VIS))
print("HID", sorted(HID))
print("W size", len(W))

# Precompute for each subset (bitmask over cl indices) and stride: list of valid bases
# A base is valid if every code in subset maps to an offset in W.
from functools import lru_cache
N = len(cl)
valid = {}  # (mask, s) -> list of bases
for mask in range(1, 1<<N):
    members = [cl[i] for i in range(N) if mask>>i & 1]
    for s in range(1,16):
        # anchor on first member (smallest pos)
        p0 = members[0][1]
        bases = []
        for o in sorted(W):
            b = p0 - s*o
            if b < 0: continue
            ok = True
            for _,p in members:
                off = (p - b)//s
                if off not in W:
                    ok = False; break
            if ok:
                bases.append(b)
        if bases:
            valid[(mask,s)] = bases
print("precompute done, valid combos:", sum(len(v) for v in valid.values()))

# Now enumerate assignments: each code -> {A only(1), B only(2), both(3)}
import itertools
sols = []
for assign in itertools.product([1,2,3], repeat=N):
    maskA = sum(1<<i for i in range(N) if assign[i] & 1)
    maskB = sum(1<<i for i in range(N) if assign[i] & 2)
    # table A combos
    combosA = []
    for s in range(1,16):
        for b in valid.get((maskA,s), []):
            combosA.append((s,b))
    combosB = []
    for s in range(1,16):
        for b in valid.get((maskB,s), []):
            combosB.append((s,b))
    for sA,bA in combosA:
        offsA = {}
        for i,(c,p) in enumerate(cl):
            if assign[i] & 1:
                offsA[i] = (p-bA)//sA
        for sB,bB in combosB:
            # compute all writes
            vis = set()
            hid = set()
            total = 0
            ok = True
            for i,(c,p) in enumerate(cl):
                writes = []
                if assign[i] & 1: writes.append(offsA[i])
                if assign[i] & 2: writes.append((p-bB)//sB)
                for o in writes:
                    total += 1
                    if o in VIS: vis.add(o)
                    elif o in HID: hid.add(o)
                    else: ok=False; break
                if not ok: break
            if ok and vis == VIS:
                sols.append((assign, sA,bA, sB,bB, sorted(hid)))
                if len(sols)<=20:
                    print("SOL assign",assign,"A",(sA,hex(bA)),"B",(sB,hex(bB)),"hid",sorted(hid))
print("total solutions:", len(sols))