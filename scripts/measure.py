#!/usr/bin/env python3
BASE="/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin"
OUT="/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin"
b=open(BASE,'rb').read(); o=open(OUT,'rb').read()

def hexdump(x,lo,hi,label):
    print(f"=== {label} {lo:#x}..{hi:#x} ===")
    for off in range(lo,hi,16):
        print(f"{off:#08x}  {x[off:off+16].hex()}")

# status region BASE vs OUT
hexdump(b,0xce740,0xce870,"BASE status region")
hexdump(o,0xce740,0xce870,"OUT  status region")
# dense code region
hexdump(b,0xce000,0xce040,"BASE dense codes 0xce000")
hexdump(o,0xce000,0xce040,"OUT  dense codes 0xce000")

# full diff grouped
print("=== FULL DIFF ===")
diffs=[i for i in range(len(b)) if b[i]!=o[i]]
print("count:",len(diffs))
# group into runs
runs=[]
for i in diffs:
    if runs and i==runs[-1][0]+runs[-1][1]:
        runs[-1][1]+=1
    else:
        runs.append([i,1])
for off,ln in runs:
    seg_b=b[off:off+ln]; seg_o=o[off:off+ln]
    print(f"{off:#08x} len={ln:#x}  B={seg_b.hex()}  O={seg_o.hex()}")