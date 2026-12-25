BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S=0xce742
vis=[53,54,104,121,123,124,270,271]
visset=set(vis)
codes=[0xcd74a,0xcd754,0xcdcfa,0xcdcfc,0xcdd1a,0xcdd1c,0xcdd1e,0xcdd22,0xcdd24,0xcdd28]
st=2
for B in range(0xc0000, 0xcdd29, 2):
    offs={}
    ok=True
    for p in codes:
        d=p-B
        if d<0 or d%st: ok=False;break
        offs[p]=d//st
    if not ok: continue
    hits=set(offs[p] for p in codes if offs[p] in visset)
    if hits==visset:
        print(f"B={hex(B)} offs={ {hex(p):offs[p] for p in codes} }")
        print(f"  status addr = S+off: { {hex(p):hex(S+offs[p]) for p in codes} }")