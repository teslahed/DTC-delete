#!/usr/bin/env python3
import sys

BASE = "/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin"
OUT  = "/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin"

def load(p):
    with open(p,'rb') as f:
        return f.read()

b = load(BASE); o = load(OUT)
assert len(b)==len(o)==2097152, (len(b),len(o))

# diff runs
runs=[]
i=0; n=len(b)
while i<n:
    if b[i]!=o[i]:
        j=i
        while j<n and b[j]!=o[j]:
            j+=1
        runs.append((i,j,b[i:j],o[i:j]))
        i=j
    else:
        i+=1

print("total diff runs:", len(runs))
tot=0
for (s,e,bs,os_) in runs:
    tot+=e-s
    print(f"  {s:#08x}..{e-1:#08x} len={e-s} base={bs.hex()} out={os_.hex()}")
print("total diff bytes:", tot)