#!/usr/bin/env python3
BASE="/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin"
OUT="/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin"
YB="/home/christopher/Documents/Mini R56/remaps/stage1--YK10KMXorig.bin"
YO="/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPFOFF_EGROFF_YK10KMXorig.bin"
b=bytearray(open(BASE,'rb').read()); o=open(OUT,'rb').read()
yb=bytearray(open(YB,'rb').read()); yo=open(YO,'rb').read()

# code diff offsets (BASE->OUT), exclude status area + stamp
code_runs=[(s,l) for s,l in [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2),
 (0xce01a,9),(0xce024,6),(0xce1b2,8),(0xce23a,8),(0xce24a,16),(0xce5d2,8),(0xce66a,8),(0xce6e2,16)]]
D=set()
for s,l in code_runs:
    for i in range(s,s+l):
        if b[i]!=0: D.add(i)
print("code diff nonzero bytes:",len(D))

# For each code diff run, show context: BASE bytes before/after to see entry boundaries
print("=== code run contexts (BASE), 8 bytes before .. run .. 8 after ===")
for s,l in code_runs:
    ctx=bytes(b[s-8:s+l+8])
    print(f"{s:#08x} len{l:2d} base={bytes(b[s:s+l]).hex()} ctx={ctx.hex()}")

# verify YK10 code offsets identical to BASE code runs
def runs(x,y):
    r=[];i=0;n=len(x)
    while i<n:
        if x[i]!=y[i]:
            j=i
            while j<n and x[j]!=y[j]:j+=1
            r.append((i,j-i));i=j
        else:i+=1
    return r
ry=[(s,l) for s,l in runs(yb,yo) if not(0xce700<=s<0xcfa00) and s<0xfdff8]
bset=set(s for s,l in code_runs); yset=set(s for s,l in ry)
print("BASE code run starts == YK10 code run starts:", bset==yset)
if bset!=yset:
    print("only in BASE:",[hex(x) for x in sorted(bset-yset)][:20])
    print("only in YK10:",[hex(x) for x in sorted(yset-bset)][:20])
# also check the zeroed byte sets match
def nonzero_diff(x,y,runs_):
    s=set()
    for st,l in runs_:
        for i in range(st,st+l):
            if x[i]!=0: s.add(i)
    return s
nb=nonzero_diff(b,o,code_runs); ny=nonzero_diff(yb,yo,ry)
print("nonzero diff byte sets equal:", nb==ny, len(nb),len(ny))
if nb!=ny:
    print("only BASE:",[hex(x) for x in sorted(nb-ny)][:20])
    print("only YK10:",[hex(x) for x in sorted(ny-nb)][:20])