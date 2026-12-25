BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S=0xce742
vis=[53,54,104,121,123,124,270,271]
visset=set(vis)
codes=[0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28]
# try stride 1..15, base B even in wide range, offset o, status off = (p-B)//st + o
for st in range(1,16):
    for B in range(0xc0000,0xcdd29,2):
        base_offs={}
        for p in codes:
            d=p-B
            if d>=0 and d%2==0:
                base_offs[(p-B)//st]=p
        if not base_offs: continue
        for o in range(-0x2000,0x2000):
            hits=set()
            for off in base_offs:
                w=off+o
                if w in visset: hits.add(w)
            if hits==visset:
                print(f"st={st} B={hex(B)} o={o} baseoffs={sorted(base_offs)}")
print("done")