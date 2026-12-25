BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S=0xce742
vis=[53,54,104,121,123,124,270,271]
visset=set(vis)
# sparse code positions
codes=[0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28]
# status offsets relative to S for the sparse codes, under stride st and table base B
for st in range(1,16):
    for B in range(0xc0000,0xcdd29,2):
        offs=[]
        for p in codes:
            d=p-B
            if d>=0 and d%2==0:
                offs.append(d//st)
        if not offs: continue
        offsset=set(offs)
        # check visset reachable
        if visset.issubset(offsset):
            print(f"st={st} B={hex(B)} offsets={sorted(offsset)}")
print("done")