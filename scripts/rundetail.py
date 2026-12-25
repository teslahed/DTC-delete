BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
S=0xce742
n=len(BASE)
runs=[]; i=0
while i<n:
    if BASE[i]!=OUT[i]:
        j=i
        while j<n and BASE[j]!=OUT[j]: j+=1
        runs.append((i,j)); i=j
    else: i+=1
for (a,b) in runs:
    z = [k for k in range(a,b) if S<=k<S+0x300]
    rel = [k-S for k in z]
    print(f"run {a:07x}..{b-1:07x} len={b-a:3d}  status-region offsets rel S: {rel if rel else '-'}")