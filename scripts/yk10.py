YK10  = open('/home/christopher/Documents/Mini R56/remaps/stage1--YK10KMXorig.bin','rb').read()
YOUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPFOFF_EGROFF_YK10KMXorig.bin','rb').read()
BASE  = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT   = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()

# YK10 diff runs
runs=[]
i=0;n=len(YK10)
while i<n:
    if YK10[i]!=YOUT[i]:
        j=i
        while j<n and YK10[j]!=YOUT[j]: j+=1
        runs.append((i,j)); i=j
    else: i+=1
print("YK10 diff runs:", len(runs), "total bytes:", sum(b-a for a,b in runs))
for a,b in runs:
    print(f"  {a:07x}..{b-1:07x} len={b-a:3d}  YK10={' '.join(f'{x:02x}' for x in YK10[a:b][:16])}")

# status region of YK10: where are the nonzero bytes near 0xce742?
S=0xce742
print("\nYK10 status region nonzero runs rel S:")
nz=[]
i=S
while i<S+0x400:
    if YK10[i]!=0:
        j=i
        while j<S+0x400 and YK10[j]!=0: j+=1
        nz.append((i-S,j-S)); i=j
    else: i+=1
print(" nonzero idx runs:", nz)

# BASE→OUT visible status (already known) vs YK10: which status offsets differ in OUT?
# The summary says YK10 adds {235,236,239,240,255}
print("\nBASE status nonzero idx (rel S) over 0x400:")
nzB=[]
i=S
while i<S+0x400:
    if BASE[i]!=0:
        j=i
        while j<S+0x400 and BASE[j]!=0: j+=1
        nzB.append((i-S,j-S)); i=j
    else: i+=1
print(" BASE nonzero idx runs:", nzB)