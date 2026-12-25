BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()

def hd(lo, hi, step=16):
    for a in range(lo, hi, step):
        b = BASE[a:a+step]
        o = OUT[a:a+step]
        hexs = ' '.join(f'{x:02x}' for x in b)
        marks = ''.join(('*' if o[i]!=x else '.') for i,x in enumerate(b))
        print(f'{a:07x}: {hexs}')
        print(f'         {marks}')

import sys
lo,hi = int(sys.argv[1],16), int(sys.argv[2],16)
hd(lo,hi)