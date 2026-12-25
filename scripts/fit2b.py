BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S=0xce742
codes=[0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28]
vis=[53,54,104,121,123,124,270,271]
visset=set(vis)
for B in [0xcd74a,0xcd748,0xcd746,0xcdd18,0xcdd1a,0xcdcfa]:
    offs={p:(p-B)//2 for p in codes if p>=B and (p-B)%2==0}
    hits=set(offs[p] for p in offs if offs[p] in visset)
    print(f"B={hex(B)}: offs={ {hex(p):offs[p] for p in sorted(offs)} }  hits={sorted(hits)}")