BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
S = 0xce742

codes = [0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28,
         0xce01a,0xce01c,0xce01e,0xce020,0xce022,0xce024,0xce026,0xce028,
         0xce1b2,0xce1b4,0xce1b6,0xce1b8,
         0xce23a,0xce23c,0xce23e,0xce240,0xce24a,0xce24c,0xce24e,0xce250,0xce252,0xce254,0xce256,0xce258,
         0xce5d2,0xce5d4,0xce5d6,0xce5d8,0xce66a,0xce66c,0xce66e,0xce670,
         0xce6e2,0xce6e4,0xce6e6,0xce6e8,0xce6ea,0xce6ec,0xce6ee,0xce6f0]
cs = set(codes)

def dump(a, b, label):
    print(f"=== {label}: {a:#x}..{b:#x} ===")
    for off in range(a, b, 16):
        row = BASE[off:off+16]
        hexs = ' '.join(f'{x:02x}' for x in row)
        marks = ''.join('C' if off+i in cs else ('.' ) for i in range(len(row)))
        print(f"  {off:07x}: {hexs}  |{marks}|")

# dense table start region
dump(0xcde60, 0xcdf20, "dense table start")
# around first dense code cluster
dump(0xcd740, 0xcd770, "sparse cluster1")
dump(0xcdcf0, 0xcdd40, "sparse cluster1b")
# status region start
dump(0xce730, 0xce790, "status region")
# a middle dense cluster
dump(0xce230, 0xce260, "dense cluster4")