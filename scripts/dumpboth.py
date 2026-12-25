#!/usr/bin/env python3
"""Dump base bytes: sparse code region + status region, with zero/nonzero map."""
BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
B = open(BASE, 'rb').read()
S = 0xce742

def dump(lo, hi, label):
    print(f"=== {label}: {hex(lo)}..{hex(hi)} ===")
    for q in range(lo, hi, 16):
        row = B[q:q+16]
        nz = ''.join('#' if b else '.' for b in row)
        hx = ' '.join(f'{b:02x}' for b in row)
        print(f'{q:07x}  {hx}  {nz}')

# sparse code region
dump(0xcd740, 0xcd760, 'sparse 0402/0401')
dump(0xcdcf0, 0xcdd40, 'sparse cluster')
# status region relative to S
dump(S, S+0x120, 'status rel S 0..0x120')
# check specific offsets
print('--- specific status offsets rel S ---')
for off in [16,53,54,104,105,107,120,121,122,123,124,125,137,138,139,141,171,260,270,271,272,273,274]:
    print(f'  off {off:3d} (abs {hex(S+off)}): {B[S+off]:02x} {"ZERO" if B[S+off]==0 else "NONZERO"}')