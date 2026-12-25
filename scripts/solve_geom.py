import sys

BASE="/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin"
OUT="/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin"
b=bytearray(open(BASE,'rb').read())
o=open(OUT,'rb').read()

# observed code diff offsets (exclude status region 0xce740..0xce85f and stamp)
code_diff=[i for i in range(len(b)) if b[i]!=o[i] and not (0xce700<=i<0xcfa00) and i<0xfdff8]
code_set=set(code_diff)
print("code diff bytes:",len(code_diff))

# selected codes with offsets
sparse=[0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28]
dense=[0xce01a,0xce01c,0xce01e,0xce020,0xce022,0xce024,0xce026,0xce028,
       0xce1b2,0xce1b4,0xce1b6,0xce1b8,
       0xce23a,0xce23c,0xce23e,0xce240,0xce24a,0xce24c,0xce24e,0xce250,0xce252,0xce254,0xce256,0xce258,
       0xce5d2,0xce5d4,0xce5d6,0xce5d8,
       0xce66a,0xce66c,0xce66e,0xce670,
       0xce6e2,0xce6e4,0xce6e6,0xce6e8,0xce6ea,0xce6ec,0xce6ee,0xce6f0]
print("sparse",len(sparse),"dense",len(dense))

def simulate_code_zero(codes, T, st, buf):
    """return set of byte offsets that get zeroed (entry bytes)"""
    zeroed=set()
    for c in codes:
        rel=c-T
        if rel<0: continue
        idx=rel//st
        for k in range(st):
            zeroed.add(T+idx*st+k)
    return zeroed

def code_diff_match(codes, T, st):
    zeroed=simulate_code_zero(codes,T,st)
    # predicted diff = zeroed bytes that were nonzero in BASE
    pred=set(x for x in zeroed if b[x]!=0)
    return pred==code_set, pred

# Try: sparse codes in table1, dense in table2. Brute force bases.
# Table1 base range, table2 base range.
def find_bases(codes, lo, hi):
    sols=[]
    for st in (1,2,4):
        for T in range(lo,hi+1):
            ok,pred=code_diff_match(codes,T,st)
            if ok:
                sols.append((T,st))
    return sols

# sparse table base must be <= 0xcd74a; allow wide range
print("searching sparse table bases...")
s1=find_bases(sparse, 0xcd74a-0x2000, 0xcd74a)
print("sparse sols:", [(hex(t),s) for t,s in s1][:50], "count",len(s1))
print("searching dense table bases...")
s2=find_bases(dense, 0xce01a-0x2000, 0xce01a)
print("dense sols:", [(hex(t),s) for t,s in s2][:50], "count",len(s2))