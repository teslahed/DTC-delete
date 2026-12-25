import os
d='/home/christopher/Documents/Mini R56/remaps'
a=open(os.path.join(d,'stage1--YK10KMXorig.bin'),'rb').read()
b=open(os.path.join(d,'SVEDIT_DPFOFF_EGROFF_YK10KMXorig.bin'),'rb').read()
n=len(a)
runs=[];i=0
while i<n:
    if a[i]!=b[i]:
        j=i
        while j<n and a[j]!=b[j]:j+=1
        runs.append((i,j));i=j
    else:i+=1
print(f"runs {len(runs)} bytes {sum(y-x for x,y in runs)}")
for x,y in runs:
    print(f"  {x:07x}..{y-1:07x} len={y-x}  base[{a[x]:02x}] out[{b[x]:02x}]")