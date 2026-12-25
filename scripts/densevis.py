BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S=0xce742
vis=[53,54,104,121,123,124,270,271]
visset=set(vis)
# dense run code positions (2-byte aligned starts)
dense=[0xce01a,0xce024,0xce1b2,0xce23a,0xce24a,0xce5d2,0xce66a,0xce6e2]
# sparse positions
sparse=[0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28]
allpos=dense+sparse
# stride 2, status offset=(p-B)//2. Find B such that vis subset reachable
for st in [2]:
    for B in range(0xc0000,0xf0000,2):
        offs=set()
        for p in allpos:
            d=p-B
            if d>=0 and d%st==0:
                offs.add(d//st)
        if visset.issubset(offs):
            print(f"B={hex(B)} hits={sorted(offs&visset)}")
print("done")