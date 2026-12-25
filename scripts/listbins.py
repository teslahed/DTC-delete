import glob,os
d='/home/christopher/Documents/Mini R56/remaps'
for f in sorted(os.listdir(d)):
    if f.lower().endswith('.bin'):
        p=os.path.join(d,f)
        data=open(p,'rb').read()
        print(f"{len(data):8d}  {f}")
        # stamp
        print(f"   stamp@fdff8={data[0xfdff8:0xfdffc].hex()}  last-nonFF check")