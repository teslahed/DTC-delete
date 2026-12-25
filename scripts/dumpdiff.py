BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
YK   = open('/home/christopher/Documents/Mini R56/remaps/stage1--YK10KMXorig.bin','rb').read()
YO   = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPFOFF_EGROFF_YK10KMXorig.bin','rb').read()

def diffs(a,b):
    return [i for i in range(len(a)) if a[i]!=b[i]]

dB = diffs(BASE,OUT)
dY = diffs(YK,YO)
print("BASE->OUT total diffs:", len(dB))
print("YK->YO total diffs:", len(dY))
print("\nBASE->OUT diffs in 0xcd000..0xcf000 (with YK context):")
for i in dB:
    if 0xcd000 <= i < 0xcf000:
        print(f"  {i:#08x}: {BASE[i]:02x}->{OUT[i]:02x}  | YK {YK[i]:02x}->YO {YO[i]:02x}")

print("\nStamp region 0xfdff0..0xfdffc:")
for i in range(0xfdff0, 0xfdffc):
    print(f"  {i:#08x}: BASE {BASE[i]:02x} OUT {OUT[i]:02x} YK {YK[i]:02x} YO {YO[i]:02x}")