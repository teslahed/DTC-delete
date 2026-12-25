BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
S = 0xce742

codes = {0x0402:0xcd74a, 0x0401:0xcd754, 0x0545:0xcdcfa, 0x0546:0xcdcfc,
         0x14a4:0xcdd1a, 0x14a5:0xcdd1c, 0x1490:0xcdd1e,
         0x2455:0xcdd22, 0x2454:0xcdd24, 0x2453:0xcdd28}
VIS = {53,54,104,121,123,124,270,271}
HID = {16,107} | set(range(171,261))
W = VIS | HID

# observed sparse diff runs (offset, len) in sparse region
obs_runs = [(0xcd74a,2),(0xcd754,2),(0xcdcfa,4),(0xcdd1a,6),(0xcdd22,4),(0xcdd28,2)]

def predict_sparse_diff(assign_map, strides, bases):
    """assign_map[code]=1/2/3 (A only/B only/both); zero stride bytes at aligned start per table."""
    diff = bytearray(len(BASE))
    for code,pos in codes.items():
        for t in range(2):
            if assign_map[code] & (1<<t):
                s = strides[t]; b = bases[t]
                start = b + ((pos-b)//s)*s
                for i in range(start, start+s):
                    diff[i] = 1
    return diff

def runs_from(diff, lo, hi):
    runs=[]; i=lo
    while i<hi:
        if diff[i]:
            j=i
            while j<hi and diff[j]: j+=1
            runs.append((i,j-i)); i=j
        else: i+=1
    return runs

sols=[]
import itertools
code_list = list(codes.keys())
for assign_tuple in itertools.product([1,2,3], repeat=10):
    assign_map = dict(zip(code_list, assign_tuple))
    for sA in range(1,16):
        for sB in range(1,16):
            Acodes=[(c,assign_map[c]) for c in code_list if assign_map[c] & 1]
            Bcodes=[(c,assign_map[c]) for c in code_list if assign_map[c] & 2]
            bases=[None,None]
            ok=True
            if Acodes:
                for c,p in Acodes:
                    found=False
                    for o in sorted(W):
                        b = p - sA*o
                        if all((p2-b)//sA in W for c2,p2 in Acodes):
                            bases[0]=b; found=True; break
                    if found: break
                if bases[0] is None: ok=False
            if Bcodes:
                for c,p in Bcodes:
                    found=False
                    for o in sorted(W):
                        b = p - sB*o
                        if all((p2-b)//sB in W for c2,p2 in Bcodes):
                            bases[1]=b; found=True; break
                    if found: break
                if bases[1] is None: ok=False
            if not ok: continue
            d = predict_sparse_diff(assign_map, [sA,sB], bases)
            r = runs_from(d, 0xcd700, 0xcde00)
            if r == obs_runs:
                visw=set()
                for ci,c in enumerate(code_list):
                    for t in range(2):
                        if assign_tuple[ci] & (1<<t):
                            off=(codes[c]-bases[t])//([sA,sB][t])
                            if off in VIS: visw.add(off)
                if visw == VIS:
                    sols.append((assign_tuple, sA, sB, bases[0], bases[1]))
                    if len(sols)<=10:
                        print("SOLUTION", [hex(c) for c in code_list], assign_tuple, "sA",sA,"sB",sB,"bA",hex(bases[0]) if bases[0] is not None else None,"bB",hex(bases[1]) if bases[1] is not None else None)
print("total solutions:", len(sols))