BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()

regions = [(0xcdfe0,0xcdff0),(0xcdff0,0xce000),(0xce000,0xce010),(0xce010,0xce030),(0xce030,0xce040),
           (0xce1a0,0xce1c0),(0xce230,0xce260),(0xce5c0,0xce5e0),(0xce660,0xce680),(0xce6d0,0xce700)]
for lo,hi in regions:
    print(f"=== {lo:07x}..{hi:07x} ===")
    for row in range(lo,hi,16):
        chunk=BASE[row:row+16]
        o=OUT[row:row+16]
        hexs=' '.join(f'{b:02x}' for b in chunk)
        asc=''.join(chr(b) if 32<=b<127 else '.' for b in chunk)
        mark=''
        for i in range(min(16,hi-row)):
            if chunk[i]!=o[i]: mark+='*'
        print(f'{row:07x}: {hexs:<48s} {asc}  {mark}')