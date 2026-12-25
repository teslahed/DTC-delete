import sys

BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
YK   = open('/home/christopher/Documents/Mini R56/remaps/stage1--YK10KMXorig.bin','rb').read()
YO   = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPFOFF_EGROFF_YK10KMXorig.bin','rb').read()

positions = [
 0xcd74a,0xcd754,
 0xcdcfa,0xcdcfc,
 0xcdd1a,0xcdd1c,0xcdd1e,
 0xcdd22,0xcdd24,0xcdd28,
 0xce01a,0xce01c,0xce01e,0xce020,0xce022,0xce024,0xce026,0xce028,
 0xce1b2,0xce1b4,0xce1b6,0xce1b8,
 0xce23a,0xce23c,0xce23e,0xce240,
 0xce24a,0xce24c,0xce24e,0xce250,0xce252,0xce254,0xce256,0xce258,
 0xce5d2,0xce5d4,0xce5d6,0xce5d8,
 0xce66a,0xce66c,0xce66e,0xce670,
 0xce6e2,0xce6e4,0xce6e6,0xce6e8,0xce6ea,0xce6ec,0xce6ee,0xce6f0,
]
assert len(positions)==50

posset=set()
for p in positions:
    posset.add(p); posset.add(p+1)
stamp=set(range(0xfdff8,0xfdffc))

# observed status diffs
D_base = sorted(i for i in range(len(BASE)) if BASE[i]!=OUT[i] and i not in posset and i not in stamp)
D_yk   = sorted(i for i in range(len(YK)) if YK[i]!=YO[i] and i not in posset and i not in stamp and 0xce700<=i<0xce860)
print("D_base (%d):"%len(D_base), [hex(x) for x in D_base])
print("D_yk (%d):"%len(D_yk), [hex(x) for x in D_yk])

# sanity: codes at positions
codes=[int.from_bytes(BASE[p:p+2],'big') for p in positions]
print("codes:", " ".join(f"{c:04x}" for c in codes))

obs = sorted(set(D_base) | set(D_yk))
print("obs union (%d):"%len(obs), [hex(x) for x in obs])

sols=[]
for Ta in range(0xc0000, 0xcd74a+1, 2):
    rel=[p-Ta for p in positions]
    if any(x<0 or x%2 for x in rel): continue
    r=[x//2 for x in rel]
    o0=obs[0]
    for pi in range(len(positions)):
        S=o0-r[pi]
        P=set(S+x for x in r)
        if not all(o in P for o in obs): continue
        ok=True
        for so in P:
            if so>=len(OUT) or OUT[so]!=0 or YO[so]!=0:
                ok=False;break
        if not ok: continue
        zb=set(so for so in P if BASE[so]!=0)
        zy=set(so for so in P if YK[so]!=0)
        if zb!=set(D_base) or zy!=set(D_yk): continue
        sols.append((Ta,S))
print("solutions:", [(hex(a),hex(b)) for a,b in sols])