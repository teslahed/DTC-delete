BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()

def hd(data, start, end, label, mark=None):
    print(f"=== {label} [{start:#x}..{end:#x}) ===")
    for b in range(start, end, 16):
        chunk = data[b:b+16]
        hexs = ' '.join(f'{x:02x}' for x in chunk)
        print(f"{b:#08x}: {hexs}")

# gaps between clusters
hd(BASE, 0xcd760, 0xcdcf0, "gap cluster1->cluster2")
hd(BASE, 0xcdd50, 0xcdfE0, "gap cluster3->cluster4")
hd(BASE, 0xce710, 0xce760, "dense->status transition")
print()
# status region with BASE values
hd(BASE, 0xce742, 0xce860, "STATUS region BASE values")
print()
# mark which status bytes were zeroed
zeroed = [i for i in range(len(BASE)) if BASE[i]!=OUT[i] and 0xce742<=i<0xcfa00]
print("zeroed status idx:", [i-0xce742 for i in zeroed])