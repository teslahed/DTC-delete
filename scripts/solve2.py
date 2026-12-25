BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
YK   = open('/home/christopher/Documents/Mini R56/remaps/stage1--YK10KMXorig.bin','rb').read()
YO   = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPFOFF_EGROFF_YK10KMXorig.bin','rb').read()

S = 0xce742
vis_idx = {53,54,104,121,123,124,270,271}
# non-zero status bytes in BASE
nz = set()
for idx in range(0, 0x32000):
    off = S + idx
    if off < len(BASE) and BASE[off] != 0:
        nz.add(idx)

# 50 code positions
codes = [0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28,
         0xce01a,0xce01c,0xce01e,0xce020,0xce022,0xce024,0xce026,0xce028,
         0xce1b2,0xce1b4,0xce1b6,0xce1b8,
         0xce23a,0xce23c,0xce23e,0xce240,0xce24a,0xce24c,0xce24e,0xce250,0xce252,0xce254,0xce256,0xce258,
         0xce5d2,0xce5d4,0xce5d6,0xce5d8,0xce66a,0xce66c,0xce66e,0xce670,
         0xce6e2,0xce6e4,0xce6e6,0xce6e8,0xce6ea,0xce6ec,0xce6ee,0xce6f0]
assert len(codes)==50

def check_single(T, s):
    W = set()
    for P in codes:
        rel = P - T
        if rel < 0 or rel % s: return None
        W.add(rel // s)
    hit = {i for i in W if i in nz}
    return hit == vis_idx

# single table: prune via Ta = P - s*i for i in vis_idx
sols = []
for s in (1,2,4,5,8,10,16,20):
    cands = set()
    for P in codes:
        for i in vis_idx:
            T = P - s*i
            if 0 <= T <= 0xcd74a:
                cands.add((s,T))
    for (s,T) in sorted(cands):
        if check_single(T,s):
            sols.append((s,T))
print("single-table solutions:", sols[:20], "count", len(sols))

# two-table: A covers 48 (clusters2-10), B covers cluster1 pair (0xcd74a,0xcd754)
codesA = codes[2:]
codesB = codes[:2]
sols2 = []
for sA in (2,4,5,10):
    # A must hit visible idx NOT from B; B hits some subset
    for sB in (2,5,10):
        # B idx: (0xcd74a-Tb)/sB, (0xcd754-Tb)/sB ; Tb candidate from vis hits
        for Pb in codesB:
            for ib in vis_idx:
                Tb = Pb - sB*ib
                if not (0 <= Tb <= 0xcd74a): continue
                iB0 = (0xcd74a - Tb)//sB
                iB1 = (0xcd754 - Tb)//sB
                if 0xcd74a-Tb < 0 or (0xcd754-Tb) % sB: continue
                visB = {i for i in (iB0,iB1) if i in nz}
                visA_needed = vis_idx - visB
                # A: Ta candidates from hits in visA_needed
                Ta_c = set()
                for P in codesA:
                    for i in visA_needed:
                        T = P - sA*i
                        if 0 <= T <= 0xcdcfa: Ta_c.add(T)
                for Ta in sorted(Ta_c):
                    W = {(P-Ta)//sA for P in codesA if (P-Ta)%sA==0}
                    if any((P-Ta)%sA for P in codesA): continue
                    hitA = {i for i in W if i in nz}
                    if hitA == visA_needed and visB <= vis_idx:
                        sols2.append((sA,Ta,sB,Tb))
print("two-table solutions:", sols2[:20], "count", len(sols2))