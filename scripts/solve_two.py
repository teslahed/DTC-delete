#!/usr/bin/env python3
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
STATUS = [0xce777,0xce778,0xce7aa,0xce7bb,0xce7bd,0xce7be,
          0xce82d,0xce82e,0xce831,0xce832,0xce841,0xce850,0xce851]
S = 0xce742
IDX = set(so - S for so in STATUS)

def covered(base, codes):
    s=set()
    for o in codes:
        d=o-base
        if d>=0 and d%2==0:
            s.add(d//2)
    return s & IDX

# precompute
A_cov={}
for Ta in range(0xcdc00, 0xce742, 2):
    c=covered(Ta,DENSE)
    if c: A_cov[Ta]=c
B_cov={}
for Tb in range(0xcd500, 0xcdd30, 2):
    c=covered(Tb,SPARSE)
    if c: B_cov[Tb]=c
print("Ta candidates:",len(A_cov),"Tb candidates:",len(B_cov))

sols=[]
for Ta,ca in A_cov.items():
    need = IDX - ca
    if not need:
        sols.append((Ta,None,ca,set()))
        continue
    for Tb,cb in B_cov.items():
        if cb & need == need:
            sols.append((Ta,Tb,ca,cb))
print("solutions:",len(sols))
for s in sols[:30]:
    Ta,Tb,ca,cb=s
    print(f"  Ta={Ta if Ta is None else hex(Ta)} Tb={Tb if Tb is None else hex(Tb)} A={sorted(ca)} B={sorted(cb)}")