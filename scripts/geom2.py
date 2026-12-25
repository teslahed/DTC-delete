BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
data = open(BASE, 'rb').read()
S = 0xce742
out = []
def dump(addr, lo, hi, label):
    out.append(f"== {label} 0x{addr:x} (0x{lo:x}..0x{hi:x}) ==")
    row = []
    for i in range(lo, hi):
        row.append(data[i])
        if len(row) == 16:
            out.append(f"  0x{(i-len(row)+1):06x}: " + " ".join(f"{b:02x}" for b in row))
            row = []
    if row:
        out.append(f"  0x{(hi-len(row)):06x}: " + " ".join(f"{b:02x}" for b in row))
    out.append("")

# status region around visible offsets 53,54,104,121,123,124,270,271
dump(S, S+0x30, S+0x120, "status 0x30..0x120")
dump(S, S+0x110, S+0x120, "status around 121-124")
dump(S, S+0x105, S+0x120, "status 105-120")
dump(S, S+0x108, S+0x120, "status 108-120")
# cluster region
dump(0xcdcf0, 0xcdcf0, 0xcdd40, "cluster")
dump(0xcd740, 0xcd740, 0xcd760, "isolated 0402/0401")
# dense runs
dump(0xce000, 0xce000, 0xce060, "dense start")
print("\n".join(out))