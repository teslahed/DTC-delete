BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S=0xce742
# all 2-byte code-like entries in the code region 0xcdcf0..0xcdd40, non-zero
print("code region entries (non-zero 2-byte pairs):")
for off in range(0xcdcf0, 0xcdd40, 2):
    b=BASE[off:off+2]
    if b!=b'\x00\x00':
        val=(b[0]<<8)|b[1]
        print(f"  0x{off:07x} relBase(cdcf0)={off-0xcdcf0:4d} val={val:04x} relS_status_if_table_at_cdcf0_stride? ")
# status region: list all non-zero offsets rel S in 0..300
print("\nstatus region non-zero offsets rel S (0..300):")
nz=[]
for o in range(0,300):
    if BASE[S+o]!=0:
        nz.append((o,BASE[S+o]))
print(" ".join(f"{o}:{v:02x}" for o,v in nz))