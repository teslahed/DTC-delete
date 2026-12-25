BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()

S = 0xce742
# All 50 zeroed code positions (2-byte codes)
code_positions = []
for i in range(len(BASE)):
    if BASE[i]!=OUT[i] and 0xcd000<=i<0xcf000:
        code_positions.append(i)
# dedupe to code starts (2-byte aligned runs) -> just take all diff offsets in code region
# Better: reconstruct from runs
import itertools
diffs=[i for i in range(len(BASE)) if BASE[i]!=OUT[i]]
code_diffs=[i for i in diffs if 0xcd000<=i<0xcf000 and not (0xce742<=i<S+0x200)]
# group
runs=[]
for k,g in itertools.groupby(enumerate(code_diffs), lambda t:t[1]-t[0]):
    g=list(g); runs.append((g[0][1],g[-1][1]))
codes=[]
for (s,e) in runs:
    p=s
    while p<=e:
        codes.append(p); p+=2
print("num codes:", len(codes))
print("positions:", [hex(c) for c in codes])

# visible status idx
vis_idx=[53,54,104,121,123,124,270,271]
# zero status idx in BASE (where invisible writes land)
zero_idx=set()
for idx in range(0,0x200):
    off=S+idx
    if off<len(BASE) and BASE[off]==0:
        zero_idx.add(idx)
print("\nzero status idx count:", len(zero_idx))
print("zero idx sample:", sorted(zero_idx)[:40])

# Try: single table, stride s, base T. For each code, idx=(P-T)/s.
# status offset S+idx must be in vis_idx (8 codes) or zero_idx (42 codes).
# Search T and s.
def check(T,s):
    vis=0; zero=0; bad=0
    for P in codes:
        rel=P-T
        if rel<0 or rel%s!=0: bad+=1; continue
        idx=rel//s
        off=S+idx
        if idx in vis_idx: vis+=1
        elif idx in zero_idx: zero+=1
        else: bad+=1
    return vis,zero,bad

best=[]
for s in [2,4,6,8,10,12,16,20,24,32]:
    for T in range(0xc0000,0xcf000,2):
        v,z,b=check(T,s)
        if v==8 and b==0:
            best.append((s,T,v,z,b))
print("\nSingle-table candidates (s,T) with vis=8,bad=0:", len(best))
for x in best[:20]: print("  ",x)