BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S=0xce742
vis=[53,54,104,121,123,124,270,271]
visset=set(vis)
# code positions (even), use the known matched set
pos=[0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28]
# candidate status base S2 (S and nearby)
for S2 in range(S-0x200, S+0x200, 2):
    for m in range(1,16):
        # stride-1 table: oi = p - B, B even, codes even => oi even
        sols=[]
        for B in range(0xc0000, pos[0]+1, 2):
            oi=[p-B for p in pos if p>=B and (p-B)%2==0]
            if len(oi)<10: continue
            # status offsets = oi*m ; must be visset relative to S2
            offs=set(o*m for o in oi)
            if offs & set(vis): 
                pass
            if visset.issubset(offs) and all(o*m < 0x300 for o in oi):
                sols.append((B,sorted(offs)))
        for B,offs in sols[:3]:
            print(f"S2={hex(S2)} m={m} B={hex(B)} offs={offs}")