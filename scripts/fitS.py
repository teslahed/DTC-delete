BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
S = 0xce742
codes = {
 'c1':0xcd74a,'c2':0xcd754,'c3':0xcdcfa,'c4':0xcdcfc,
 'c5':0xcdd1a,'c6':0xcdd1c,'c7':0xcdd1e,'c8':0xcdd22,'c9':0xcdd24,'c10':0xcdd28,
}
vis = [S+53,S+54,S+104,S+121,S+123,S+124,S+270,S+271]
visset = set(vis)
WLO,WHI = 0xcd000, 0xcf000
zmask = bytearray(WHI-WLO)
for i in range(WLO,WHI): zmask[i-WLO] = 1 if BASE[i]==0 else 0

ck = sorted(codes, key=lambda n: codes[n])
sols=[]; nopt=0
for st in range(1,16):
    for B in range(0xc0000, codes['c1']+1, 2):
        matched=[]
        for n in ck:
            d=codes[n]-B
            if d>=0 and d%2==0:
                matched.append((n,codes[n],d//st))
        if len(matched)<1: continue
        nopt+=1
        # entry-zeroing cleanliness: entry region nonzero bytes must be subset of code's own 2 bytes
        good=True
        for n,p,oi in matched:
            E=B+(p-B)//st*st
            for i in range(E,E+st):
                if WLO<=i<WHI and BASE[i]!=0 and i not in (p,p+1):
                    good=False;break
            if not good:break
        if not good: continue
        # status writes: o -> S+o ; must be vis OR base-zero in window; all vis covered
        hits=set()
        ok=True
        for n,p,oi in matched:
            W=S+oi
            if W in visset: hits.add(W)
            elif WLO<=W<WHI and zmask[W-WLO]: pass
            elif W<S or W>=S+0x300: pass  # outside window, treat as base (need zero) -> skip check
            else: ok=False;break
        if not ok: continue
        if hits!=visset: continue
        sols.append((st,B,sorted(oi for n,p,oi in matched)))
print(f"nopt={nopt} sols={len(sols)}")
for st,B,oi in sols[:50]:
    print(f"  st={st} B={hex(B)} offsets={oi}")