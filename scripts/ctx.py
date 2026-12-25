#!/usr/bin/env python3
BASE="/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin"
b=open(BASE,'rb').read()

# Find contiguous "code table" regions: scan for nonzero 2-byte words, group runs separated by small gaps
import re
# Look at region 0xcd000..0xcf400
lo,hi=0xcd000,0xcf400
# print regions around each cluster with context
regions=[(0xcd700,0xcd790),(0xcdca0,0xcdd60),(0xcdfe0,0xce060),(0xce180,0xce1e0),
         (0xce220,0xce280),(0xce5a0,0xce600),(0xce640,0xce6a0),(0xce6b0,0xce720)]
for a,bnd in regions:
    print(f"=== {a:#x}..{bnd:#x} ===")
    for off in range(a,bnd,16):
        row=b[off:off+16]
        # mark which 2-byte slots are nonzero
        print(f"{off:#08x}  {row.hex()}")