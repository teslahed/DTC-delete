BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S=0xce742
# visible status offsets rel S
vis=[53,54,104,121,123,124,270,271]
# sparse code positions
codes=[0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28]
# Hypothesis: status offset = (p - base)//st with base even, st in 1..15, and base can be ANY even offset.
# For each st, compute (p-B)//st for B in a range; check if visset subset reachable.
for st in range(1,16):
    # For each code p, (p-B)//st must be integer => B ≡ p (mod st). 
    # Collect all (B, offs) pairs where offs = (p-B)//st for all codes.
    reach={}
    for B in range(0xc0000, 0xcdd29, 2):
        offs=[]
        for p in codes:
            d=p-B
            if d>=0 and d%st==0:
                offs.append(d//st)
        if len(offs)<10: continue
        # status offsets = offs (if base=S). check subset
        for o in offs:
            reach.setdefault(o,0)
    # check if visset subset of reachable offsets
    if set(vis).issubset(reach):
        print(f"st={st}: vis reachable, offsets sample {sorted(set(vis)&set(reach))}")
    else:
        miss=set(vis)-set(reach)
        print(f"st={st}: missing {sorted(miss)}")