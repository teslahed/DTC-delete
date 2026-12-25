#!/usr/bin/env python3
BASE = "/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin"
with open(BASE,'rb') as f: b=f.read()

def words(start,end):
    out=[]
    for off in range(start,end,2):
        w=(b[off]<<8)|b[off+1]
        out.append((off,w))
    return out

# dense region candidate
print("=== dense region 0xcde72..0xce742 (words) ===")
ws=words(0xcde72,0xce742)
nz=[(o,w) for o,w in ws if w!=0]
print("total words:",len(ws),"nonzero:",len(nz))
print("first 8:",[(hex(o),hex(w)) for o,w in ws[:8]])
print("last 8:",[(hex(o),hex(w)) for o,w in ws[-8:]])

# status region
print("=== status region 0xce742..0xce880 ===")
for off in range(0xce742,0xce880,1):
    print(f"  {off:#07x}: {b[off]:02x}")