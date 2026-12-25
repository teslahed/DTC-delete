BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
YK   = open('/home/christopher/Documents/Mini R56/remaps/stage1--YK10KMXorig.bin','rb').read()
YO   = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPFOFF_EGROFF_YK10KMXorig.bin','rb').read()

positions = [
 0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28,
 0xce01a,0xce01c,0xce01e,0xce020,0xce022,0xce024,0xce026,0xce028,
 0xce1b2,0xce1b4,0xce1b6,0xce1b8,0xce23a,0xce23c,0xce23e,0xce240,
 0xce24a,0xce24c,0xce24e,0xce250,0xce252,0xce254,0xce256,0xce258,
 0xce5d2,0xce5d4,0xce5d6,0xce5d8,0xce66a,0xce66c,0xce66e,0xce670,
 0xce6e2,0xce6e4,0xce6e6,0xce6e8,0xce6ea,0xce6ec,0xce6ee,0xce6f0,
]
half=[p//2 for p in positions]
D_base = sorted(i for i in range(len(BASE)) if BASE[i]!=OUT[i] and 0xce700<=i<0xce860)
D_yk   = sorted(i for i in range(len(YK)) if YK[i]!=YO[i] and 0xce700<=i<0xce860)
obs=sorted(set(D_base)|set(D_yk))
print("D_base",len(D_base),"D_yk",len(D_yk),"obs",len(obs))

best=[]
for K in range(0x60000,0x70000):
    P=set(K+h for h in half)
    if not all(o in P for o in obs): continue
    ok=all(so<len(OUT) and OUT[so]==0 and YO[so]==0 for so in P)
    if not ok: continue
    zb=set(so for so in P if BASE[so]!=0)
    zy=set(so for so in P if YK[so]!=0)
    best.append((len(zb^set(D_base))+len(zy^set(D_yk)), K, sorted(zb), sorted(zy)))
best.sort()
print("candidates:",len(best))
for b in best[:10]:
    print(f"  viol={b[0]} K={b[1]:#x} zb={[hex(x) for x in b[2]]} zy={[hex(x) for x in b[3]]}")