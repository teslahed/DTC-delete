BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
print("len", len(BASE), len(OUT))
assert len(BASE)==len(OUT)
runs=[]
i=0
n=len(BASE)
while i<n:
    if BASE[i]!=OUT[i]:
        j=i
        while j<n and BASE[j]!=OUT[j]:
            j+=1
        runs.append((i,j))
        i=j
    else:
        i+=1
print("num runs", len(runs), "total bytes", sum(b-a for a,b in runs))
def be16(b,o): return (b[o]<<8)|b[o+1]
for a,b in runs:
    L=b-a
    codes=[]
    if L>=2:
        # try to show as codes
        seg=BASE[a:b]
        codes=[f"{seg[k]:02x}{seg[k+1]:02x}" for k in range(0,L-1,2)]
    print(f"{a:07x}-{b:07x} len={L:3d} base={BASE[a:b].hex()} out={OUT[a:b].hex()} codes={codes}")