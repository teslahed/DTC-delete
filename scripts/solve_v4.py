#!/usr/bin/env python3
# Definitive solver: enumerate table geometry, simulate FUN_00486cf0 general path,
# require byte-exact match vs OUT.
BASE="/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin"
OUT="/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin"
d=bytearray(open(BASE,'rb').read())
o=bytearray(open(OUT,'rb').read())

# 50 selected code offsets (from diff)
CODES=[0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28,
 0xce01a,0xce01c,0xce01e,0xce020,0xce022,0xce024,0xce026,0xce028,
 0xce1b2,0xce1b4,0xce1b6,0xce1b8,
 0xce23a,0xce23c,0xce23e,0xce240,0xce24a,0xce24c,0xce24e,0xce250,0xce252,0xce254,0xce256,0xce258,
 0xce5d2,0xce5d4,0xce5d6,0xce5d8,
 0xce66a,0xce66c,0xce66e,0xce670,
 0xce6e2,0xce6e4,0xce6e6,0xce6e8,0xce6ea,0xce6ec,0xce6ee,0xce6f0]
S=0xce742

# The diff byte offsets (code zeroing + status + stamp). Compute from BASE vs OUT.
diff=[i for i in range(len(d)) if d[i]!=o[i]]
# status diffs (nonzero in BASE, zero in OUT) within status region
status_diff=[i for i in diff if S<=i<0xcf36a]
code_diff=[i for i in diff if i not in status_diff and i!=0xfdff8]
print("diff total",len(diff),"status",len(status_diff),"code+other",len(code_diff))
print("status diffs:",[hex(x) for x in status_diff])

# status write offsets must be exactly: for each code, S+idx (uVar5=0/1).
# The 13 nonzero BASE status offsets must be written; other writes land on zero BASE bytes.
nz_status=set(status_diff)  # offsets changed in BASE->OUT (nonzero before)
# all status offsets that are nonzero in BASE (candidates)
def status_writes(codes, assign):
    """assign: dict code->(T,stride). returns set of status offsets or None."""
    ws=set()
    for c in codes:
        T,st=assign[c]
        rel=c-T
        if rel<0 or rel%st!=0: return None
        idx=rel//st
        ws.add(S+idx)
    return ws

# single-table search
sols=[]
for st in (1,2,4):
    for Ta in range(0xcd600,0xcd74a+1):
        if any((c-Ta)%st!=0 or c-Ta<0 for c in CODES): continue
        assign={c:(Ta,st) for c in CODES}
        ws=status_writes(CODES,assign)
        if ws is None: continue
        # 13 nonzero must be subset
        if not nz_status.issubset(ws): continue
        # every written offset not in nz_status must be zero in BASE
        bad=[x for x in ws if x not in nz_status and d[x]!=0]
        if bad: continue
        sols.append(('single',st,Ta))
print("single-table solutions:",len(sols))
for s in sols[:20]: print(s)