BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()

def hexdump(data, start, end, label):
    print(f"=== {label} [{start:#x}..{end:#x}) ===")
    for base in range(start, end, 16):
        chunk = data[base:base+16]
        hexs = ' '.join(f'{b:02x}' for b in chunk)
        print(f"{base:#08x}: {hexs}")

# Examine each cluster region + surrounding to find table boundaries
hexdump(BASE, 0xcd700, 0xcd790, "cluster1 area")
hexdump(BASE, 0xcdce0, 0xcdd50, "cluster2+3 area")
hexdump(BASE, 0xcdfE0, 0xce050, "cluster4 area")
hexdump(BASE, 0xce190, 0xce280, "cluster5,6,7 area")
hexdump(BASE, 0xce5b0, 0xce710, "cluster8,9,10 area")