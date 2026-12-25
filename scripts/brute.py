#!/usr/bin/env python3
BASE="/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin"
OUT="/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin"
YB="/home/christopher/Documents/Mini R56/remaps/stage1--YK10KMXorig.bin"
YO="/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPFOFF_EGROFF_YK10KMXorig.bin"
b=bytearray(open(BASE,'rb').read()); o=open(OUT,'rb').read()
yb=bytearray(open(YB,'rb').read()); yo=open(YO,'rb').read()

positions=[0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28,
 0xce01a,0xce01c,0xce01e,0xce020,0xce022,0xce024,0xce026,0xce028,
 0xce1b2,0xce1b4,0xce1b6,0xce1b8,
 0xce23a,0xce23c,0xce23e,0xce240,0xce24a,0xce24c,0xce24e,0xce250,0xce252,0xce254,0xce256,0xce258,
 0xce5d2,0xce5d4,0xce5d6,0xce5d8,
 0xce66a,0xce66c,0xce66e,0xce670,
 0xce6e2,0xce6e4,0xce6e6,0xce6e8,0xce6ea,0xce6ec,0xce6ee,0xce6f0]
P=sorted(set(positions))
PS=set(P)

visB=[0xce777,0xce778,0xce7aa,0xce7bb,0xce7bd,0xce7be,0xce850,0xce851]
visY=[0xce82d,0xce82e,0xce831,0xce832,0xce841]
VIS=sorted(set(visB+visY))

def nonzero(x,lo,hi):
    hi=min(hi,len(x))
    return set(i for i in range(lo,hi) if x[i]!=0)

# zero sets in status region for both vectors
ZB=nonzero(b,0,0x1000000)  # all nonzero in base
ZY=nonzero(yb,0,0x1000000)

sols=[]
for stride in [1,2,4,8]:
    for S in range(0xc0000,0xd0000):
        idx_vis=[off-S for off in VIS]
        if min(idx_vis)<0: continue
        rel_vis=[i*stride for i in idx_vis]
        # Ta candidates per visible idx
        cands=[set(p-r for p in P if p-r>=0) for r in rel_vis]
        inter=set.intersection(*cands) if cands else set()
        for Ta in inter:
            if Ta>P[0]: continue
            # all positions divisible by stride relative to Ta
            idxs=[(p-Ta)//stride for p in P]
            if any((p-Ta)%stride!=0 for p in P): continue
            if min(idxs)<0: continue
            offs=[S+i for i in idxs]
            if max(offs)>=len(b): continue
            # check: for BASE vector, offsets that are nonzero in BASE must be exactly visB
            nb=set(off for off in offs if b[off]!=0)
            ny=set(off for off in offs if yb[off]!=0)
            if nb!=set(visB): continue
            if ny!=set(VIS): continue
            # also OUT/YO must be zero at these offsets (they are, since diff shows zero)
            sols.append((stride,S,Ta,idxs))
            print(f"SOLUTION stride={stride} S={S:#x} Ta={Ta:#x} idxs={idxs}")
print("total solutions:",len(sols))