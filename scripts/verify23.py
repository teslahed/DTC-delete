BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
for i in range(0xce230, 0xce260):
    if BASE[i]!=OUT[i]:
        print(f"{i:07x}: {BASE[i]:02x} -> {OUT[i]:02x}")