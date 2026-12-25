#!/usr/bin/env python3
BASE="/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin"
OUT="/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin"
YB="/home/christopher/Documents/Mini R56/remaps/stage1--YK10KMXorig.bin"
YO="/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPFOFF_EGROFF_YK10KMXorig.bin"

b=bytearray(open(BASE,'rb').read()); o=open(OUT,'rb').read()
yb=bytearray(open(YB,'rb').read()); yo=open(YO,'rb').read()

def runs(x,y):
    r=[]; i=0; n=len(x)
    while i<n:
        if x[i]!=y[i]:
            j=i
            while j<n and x[j]!=y[j]: j+=1
            r.append((i,j-i)); i=j
        else: i+=1
    return r

rd=runs(b,o)
print("=== BASE->OUT diff runs:",len(rd),"bytes",sum(l for _,l in rd))
for s,l in rd:
    print(f"  {s:#08x} len {l:3d}  base={bytes(b[s:s+l]).hex()}  out={bytes(o[s:s+l]).hex()}")

print()
print("=== YK10 diff: code-region runs outside status area")
ry=runs(yb,yo)
print("total runs",len(ry),"bytes",sum(l for _,l in ry))
# status area
def in_status(i): return 0xce700<=i<0xcfa00
code_runs=[(s,l) for s,l in ry if not in_status(s) and s<0xfdff8]
stat_runs=[(s,l) for s,l in ry if in_status(s)]
print("code runs",len(code_runs),"status runs",len(stat_runs))
for s,l in stat_runs:
    print(f"  STAT {s:#08x} len {l:3d} base={bytes(yb[s:s+l]).hex()} out={bytes(yo[s:s+l]).hex()}")

print()
print("=== status region BASE vs OUT 0xce740..0xce870")
for base_off in range(0xce740,0xce870,16):
    bb=bytes(b[base_off:base_off+16]); oo=bytes(o[base_off:base_off+16]); yy=bytes(yb[base_off:base_off+16])
    mark="".join("*" if b[base_off+k]!=o[base_off+k] else "." for k in range(16))
    markY="".join("*" if yb[base_off+k]!=yo[base_off+k] else "." for k in range(16))
    print(f"{base_off:#08x} B={bb.hex()} O={oo.hex()} {mark}  Yb={yy.hex()} {markY}")