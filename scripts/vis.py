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
P=set(positions)

# visible status offsets (BASE->OUT): 8; YK10 extra: 5 -> union 13
visB=[0xce777,0xce778,0xce7aa,0xce7bb,0xce7bd,0xce7be,0xce850,0xce851]
visY=[0xce82d,0xce82e,0xce831,0xce832,0xce841]
VIS=sorted(set(visB+visY))
print("visible status offsets:",[hex(x) for x in VIS])

# check base/out bytes at visible offsets
print("BASE visible:",[(hex(v),hex(b[v])) for v in VIS])
print("OUT  visible:",[(hex(v),hex(o[v])) for v in VIS])
print("YB   visible:",[(hex(v),hex(yb[v])) for v in VIS])
print("YO   visible:",[(hex(v),hex(yo[v])) for v in VIS])

def status_region(x, lo, hi):
    return [(i,x[i]) for i in range(lo,hi) if x[i]!=0]

print("\nBASE nonzero in 0xce740..0xcfa00:")
for i,v in status_region(b,0xce740,0xcfa00):
    print(f"  {i:#x}:{v:#04x}")