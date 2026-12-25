BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S=0xce742
vis=[53,54,104,121,123,124,270,271]
visset=set(vis)
codes=[0x0402,0x0401,0x0545,0x0546,0x14a4,0x14a5,0x1490,0x2455,0x2454,0x2453]
# all even positions of each code
pos={}
for c in codes:
    ps=[]
    for off in range(0,len(BASE)-1,2):
        if BASE[off]==(c>>8) and BASE[off+1]==(c&0xff):
            ps.append(off)
    pos[c]=ps
# For each (stride st, base B) check if a subset of positions maps to exactly visset
sols=[]
for st in range(1,16):
    for B in range(0xc0000,0xd0000,2):
        # collect oi for all positions of all codes with (p-B)>=0 and (p-B)%2==0
        oi=[]
        for c in codes:
            for p in pos[c]:
                d=p-B
                if d>=0 and d%2==0:
                    oi.append(d//st)
        if not oi: continue
        offs=set(oi)
        # require visset subset and no offs produce a visible-write that's wrong... 
        if visset.issubset(offs):
            sols.append((st,B,sorted(offs&visset)))
print("sols:",len(sols))
for st,B,ov in sols[:30]:
    print(f"  st={st} B={hex(B)} visible-hit offsets={ov}")