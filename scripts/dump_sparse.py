#!/usr/bin/env python3
BASE = "/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin"
d = open(BASE, "rb").read()
SPARSE = [0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28]
SEL = set(SPARSE)

def show(center, span=10):
    print(f"--- around {center:#x} ---")
    for o in range(center-span, center+span, 2):
        w = (d[o] << 8) | d[o+1]
        mark = " <== SEL" if o in SEL else ""
        print(f"  {o:07x}: {w:04x}{mark}")

for c in SPARSE:
    show(c, 8)

# status gap boundaries
print("\nstatus nonzero gap check:")
nz = [o for o in range(0xce742, 0xce85c) if d[o] != 0]
print("first nonzero:", hex(nz[0]), "last:", hex(nz[-1]))
# find gaps
prev = nz[0]
for o in nz[1:]:
    if o != prev+1:
        print(f"  gap: {hex(prev+1)}..{hex(o-1)} (len {o-prev-1})")
    prev = o