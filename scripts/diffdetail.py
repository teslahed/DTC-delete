BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
assert len(BASE)==len(OUT)
# all diff runs
runs=[]
i=0
n=len(BASE)
while i<n:
    if BASE[i]!=OUT[i]:
        j=i
        while j<n and BASE[j]!=OUT[j]: j+=1
        runs.append((i,j))
        i=j
    else: i+=1
print(f"total runs: {len(runs)}, total bytes: {sum(b-a for a,b in runs)}")
for (a,b) in runs:
    print(f"  {a:07x}..{b-1:07x} len={b-a:3d}  base[{BASE[a]:02x}..] out[{OUT[a]:02x}..]")
print("\n=== sparse region runs (cd700-cdd40) detail ===")
for (a,b) in runs:
    if 0xcd700 <= a < 0xcdd40:
        print(f"run {a:07x}..{b-1:07x} len={b-a}")
        print("  base:", ' '.join(f'{x:02x}' for x in BASE[a:b]))
        print("  out :", ' '.join(f'{x:02x}' for x in OUT[a:b]))