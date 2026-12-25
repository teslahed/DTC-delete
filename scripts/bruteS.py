BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S = 0xce742
codes = [0x0402,0x0401,0x0545,0x0546,0x14a4,0x14a5,0x1490,0x2455,0x2454,0x2453]
vis = [53,54,104,121,123,124,270,271]
visset = set(vis)

# locate absolute positions of each code (base==out scan already known); recompute from base
def find_all(code):
    res=[]
    for off in range(0, len(BASE)-1, 2):
        if BASE[off]==(code>>8) and BASE[off+1]==(code&0xff):
            res.append(off)
    return res

positions = {}
for c in codes:
    positions[c]=find_all(c)
    print(f"code {c:04x}: positions {[hex(p) for p in positions[c]]}")

# brute force over stride, offset, S: check that all selected codes have matching status
# and all visible offsets hit, and hidden writes land on base-zero or hidden.
solutions=[]
for stride in range(1,16):
    for off in range(0,2*stride):
        # status offset for code at p: o = (p-off)//stride, require p>=off and (p-off)%stride==0
        ok=True
        covered=set()
        for c in codes:
            for p in positions[c]:
                if p<off or (p-off)%stride!=0:
                    ok=False;break
                o=(p-off)//stride
                covered.add(o)
                if o>=len(BASE)-S: ok=False;break
            if not ok:break
        if not ok: continue
        # all visible offsets must be covered
        if not visset.issubset(covered): continue
        # every covered offset that is NOT visible must be base-zero (hidden) OR... actually must be zero in output.
        # base-zero => writing zero no diff. Non-zero base => would produce diff, so must be visible.
        hidden_ok=True
        for o in covered:
            if o in visset: continue
            addr=S+o
            if addr>=len(BASE) or BASE[addr]!=0:
                hidden_ok=False;break
        if not hidden_ok: continue
        solutions.append((stride,off,sorted(covered)))
        print(f"SOLUTION stride={stride} off={off} covered={sorted(covered)}")

if not solutions:
    print("no solutions")
else:
    print(f"{len(solutions)} solutions")