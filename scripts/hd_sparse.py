BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
S = 0xce742

def hd(lo, hi, step=16):
    for a in range(lo, hi, step):
        b = BASE[a:a+step]
        o = OUT[a:a+step]
        hexs = ' '.join(f'{x:02x}' for x in b)
        # mark changed bytes
        marks = ''
        for i,x in enumerate(b):
            marks += ('*' if o[i]!=x else ' ')
        print(f'{a:07x}: {hexs}  |{marks}|')

print("=== sparse region 0xcd700..0xcdd40 ===")
hd(0xcd700, 0xcdd40)