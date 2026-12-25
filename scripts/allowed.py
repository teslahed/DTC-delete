BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
S = 0xce742

# 1) BASE status zeros (relative to S), over a wide window
zeros = set()
i = S
while i < S + 0x600:
    if BASE[i] == 0:
        j = i
        while j < S+0x600 and BASE[j] == 0: j += 1
        for k in range(i, j): zeros.add(k - S)
        i = j
    else: i += 1
visible = {53,54,104,121,123,124,270,271}
allowed = zeros | visible
print("allowed idx count:", len(allowed), "max:", max(allowed))
print("allowed sorted:", sorted(allowed))

# 2) hexdumps of dense regions to see context
def hd(a, b, label):
    print(f"\n--- {label} {a:07x}..{b-1:07x} ---")
    for r in range(a, b, 16):
        row = BASE[r:r+16]
        hexs = ' '.join(f'{x:02x}' for x in row)
        asc = ''.join(chr(x) if 32 <= x < 127 else '.' for x in row)
        print(f"{r:07x}: {hexs:<47s} {asc}")
hd(0xcd700, 0xcd780, "sparse region 1")
hd(0xcdcf0, 0xcdd40, "sparse region 2")
hd(0xcde60, 0xcdf00, "dense table start")
hd(0xce000, 0xce040, "dense runs 1-2")
hd(0xce1a0, 0xce260, "dense runs 3-4")
hd(0xce5c0, 0xce760, "dense runs 6-8 + status start")