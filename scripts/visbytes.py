BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
S=0xce742
for o in [53,54,104,121,123,124,270,271]:
    a=S+o
    print(f"off {o:3d} addr 0x{a:07x} base=0x{BASE[a]:02x} out=0x{OUT[a]:02x}")
print("status region dump rel S 40..140:")
for o in range(40,140,16):
    print(f"  {o:3d}:", ' '.join(f'{BASE[S+o+k]:02x}' for k in range(16)))
print("status region dump rel S 240..290:")
for o in range(240,290,16):
    print(f"  {o:3d}:", ' '.join(f'{BASE[S+o+k]:02x}' for k in range(16)))