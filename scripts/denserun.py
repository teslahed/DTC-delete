BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
runs=[(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2),
(0xce01a,9),(0xce024,6),(0xce1b2,8),(0xce23a,8),(0xce24a,16),(0xce5d2,8),(0xce66a,8),(0xce6e2,16)]
for a,l in runs:
    print(f"run 0x{a:07x} len={l}")
    print("  base:", ' '.join(f'{BASE[a+k]:02x}' for k in range(l)))