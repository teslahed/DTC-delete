BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
data = open(BASE, 'rb').read()

print("=== isolated codes cd740..cd760 ===")
for a in range(0xcd740, 0xcd760, 16):
    print(f"  {a:07x}: " + " ".join(f"{data[a+i]:02x}" for i in range(16)))

print("=== cluster cdcf0..cdd40 ===")
for a in range(0xcdcf0, 0xcdd40, 16):
    print(f"  {a:07x}: " + " ".join(f"{data[a+i]:02x}" for i in range(16)))

S = 0xce742
print("=== status region ce742..ce880 (rel offsets) ===")
for a in range(S, S + 0x140, 16):
    row = " ".join(f"{data[a+i]:02x}" for i in range(16))
    print(f"  off {a-S:3d} ({a:07x}): {row}")