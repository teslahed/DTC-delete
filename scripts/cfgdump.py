D = open('/tmp/svedit_unpacked_raw.bin','rb').read()
BASE = 0x400000
def va(x): return x - BASE
def s_at(x, maxlen=80):
    o = va(x)
    e = D.find(b'\x00', o)
    return D[o:e].decode('latin1')

print("=== strings used in setup block ===")
for x in (0x661d16, 0x661d17, 0x662ddc, 0x662df8, 0x662e08, 0x662e18, 0x662e28, 0x662e38):
    print(f"  {x:#x}: {s_at(x)!r}")

print("\n=== around EDC16C35 (0x662714) ===")
o = va(0x662714)
print(D[o-96:o+128])

# dump pointer-like dwords around 0x662698 (=0x662714-0x7c) region: look for struct
print("\n=== scan 0x662600..0x662900 for char* into .rdata ===")
import struct
for off in range(va(0x662600), va(0x662900), 4):
    v = struct.unpack_from('<I', D, off)[0]
    if 0x660000 <= v < 0x680000:
        print(f"  {BASE+off:#x}: -> {v:#x}  {s_at(v,40)!r}")