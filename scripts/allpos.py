BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S=0xce742
vis=[53,54,104,121,123,124,270,271]
codes=[0x0402,0x0401,0x0545,0x0546,0x14a4,0x14a5,0x1490,0x2455,0x2454,0x2453]
# find all occurrences of each code, report address and offset rel S
for c in codes:
    ps=[]
    for off in range(0,len(BASE)-1,2):
        if BASE[off]==(c>>8) and BASE[off+1]==(c&0xff):
            ps.append(off)
    rel=[hex(p) for p in ps]
    print(f"code {c:04x}: {rel}")