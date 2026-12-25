BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S=0xce742

def dump(lo,hi,label):
    print(f"=== {label} 0x{lo:x}..0x{hi:x} ===")
    for row in range(lo,hi,16):
        chunk=BASE[row:row+16]
        hexs=' '.join(f'{b:02x}' for b in chunk)
        asc=''.join(chr(b) if 32<=b<127 else '.' for b in chunk)
        print(f'{row:07x}: {hexs:<48s} {asc}')

# code cluster region
dump(0xcd740,0xcd770,"isolated pair region")
dump(0xcdcf0,0xcdd40,"dense cluster region")
# status region
dump(S, S+0x120, "status region rel S")