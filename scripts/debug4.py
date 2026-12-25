BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S = 0xce742

dense = [0xce01a,0xce01c,0xce01e,0xce020,0xce022,0xce024,0xce026,0xce028,
         0xce1b2,0xce1b4,0xce1b6,0xce1b8,
         0xce23a,0xce23c,0xce23e,0xce240,0xce24a,0xce24c,0xce24e,0xce250,0xce252,0xce254,0xce256,0xce258,
         0xce5d2,0xce5d4,0xce5d6,0xce5d8,
         0xce66a,0xce66c,0xce66e,0xce670,
         0xce6e2,0xce6e4,0xce6e6,0xce6e8,0xce6ea,0xce6ec,0xce6ee,0xce6f0]
sparse = [0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28]
obs = [53,54,104,121,123,124,235,236,239,240,255,270,271]
obsset = set(obs)

# how much of the status region is zero?
zero_idx = [i for i in range(0, 0x900) if BASE[S+i] == 0]
print("zero status idx count in 0..0x900:", len(zero_idx))
# runs of zeros
runs = []
i = 0
while i < len(zero_idx):
    j = i
    while j+1 < len(zero_idx) and zero_idx[j+1] == zero_idx[j]+1: j += 1
    runs.append((zero_idx[i], zero_idx[j]))
    i = j+1
print("zero runs:", [(hex(a),hex(b)) for a,b in runs])

def report(T, positions, name):
    bad = []
    for p in positions:
        idx = (p - T)//2
        if BASE[S+idx] != 0 and idx not in obsset:
            bad.append((idx, hex(p), BASE[S+idx]))
    print(f"{name} T={T:#x}: bad (nonzero BASE, unobserved): {len(bad)}")
    for idx, p, v in bad[:12]:
        print(f"   idx {idx} (pos {p}) BASE={v:02x}")

# natural dense base
report(0xcde70, dense, "dense")
# natural sparse bases: try a few
for Tb in [0xcd740, 0xcd74a, 0xcd790, 0xcdc00, 0xcdcf0, 0xcdd00]:
    report(Tb, sparse, "sparse")