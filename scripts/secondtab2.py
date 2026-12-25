BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S=0xce742
vis=[53,54,104,121,123,124,270,271]
visset=set(vis)
codes=[0x0402,0x0401,0x0545,0x0546,0x14a4,0x14a5,0x1490,0x2455,0x2454,0x2453]
# all positions
pos={}
for c in codes:
    ps=[]
    for off in range(0,len(BASE)-1,2):
        if BASE[off]==(c>>8) and BASE[off+1]==(c&0xff):
            ps.append(off)
    pos[c]=ps
# stride 2: status offset = (p-B)//2. For each B, collect offsets, check vis subset
for st in [2]:
    for B in range(0xc0000,0xf0000,2):
        offs=set()
        for c in codes:
            for p in pos[c]:
                d=p-B
                if d>=0 and d%st==0:
                    offs.add(d//st)
        if visset.issubset(offs):
            print(f"B={hex(B)} offsets sample {sorted(offs&visset)} all={sorted(offs)[:20]}")
print("done")