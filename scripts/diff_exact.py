BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
assert len(BASE)==len(OUT)

# diff runs = maximal ranges where BASE != OUT
runs=[]
i=0; n=len(BASE)
while i<n:
    if BASE[i]!=OUT[i]:
        j=i
        while j<n and BASE[j]!=OUT[j]:
            j+=1
        runs.append((i,j))
        i=j
    else:
        i+=1

tot=sum(b-a for a,b in runs)
print(f"total diff bytes: {tot}  runs: {len(runs)}")
for a,b in runs:
    codes = BASE[a:b]
    print(f"{a:07x}..{b-1:07x} len={b-a:3d} parity={'odd' if (b-a)%2 else 'even'}  BASE={' '.join(f'{x:02x}' for x in codes[:24])}{'...' if b-a>24 else ''}")

# sanity: every diff byte must be 0 in OUT
assert all(OUT[i]==0 for a,b in runs for i in range(a,b)), "non-zero OUT in diff!"
print("OK: all diff bytes are zero in OUT")