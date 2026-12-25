BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
S = 0xce742

# nz map over idx 0..2500, print as ranges of (nz/zero)
runs = []
cur = None
for idx in range(0, 2500):
    off = S + idx
    nz = off < len(BASE) and BASE[off] != 0
    if cur is None or cur[0] != nz:
        if cur: runs.append((cur[0], cur[1], idx-1))
        cur = (nz, idx)
runs.append((cur[0], cur[1], 2499))
print("BASE status nz runs (idx ranges):")
for nz, a, b in runs:
    vals = sorted(set(BASE[S+a:S+b+1]))
    print(f"  {'NZ ' if nz else 'zero'} {a:5d}..{b:5d}  vals={vals[:8]}{'...' if len(vals)>8 else ''}")

# what does OUT look like in same region (to see all status writes incl. invisible)?
print("\nOUT nz runs:")
runs = []
cur = None
for idx in range(0, 2500):
    off = S + idx
    nz = off < len(OUT) and OUT[off] != 0
    if cur is None or cur[0] != nz:
        if cur: runs.append((cur[0], cur[1], idx-1))
        cur = (nz, idx)
runs.append((cur[0], cur[1], 2499))
for nz, a, b in runs:
    print(f"  {'NZ ' if nz else 'zero'} {a:5d}..{b:5d}")