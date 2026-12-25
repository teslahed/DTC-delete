BASE = '/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin'
data = open(BASE, 'rb').read()
S = 0xce742
# status region: scan a wide window, list offsets where base byte == 0
lo, hi = S, S + 0x300
zeros = [i - S for i in range(lo, hi) if data[i] == 0]
print("zero status offsets rel S (ce742..ceA42):")
# compress to ranges
ranges = []
for o in zeros:
    if ranges and o == ranges[-1][1] + 1:
        ranges[-1][1] = o
    else:
        ranges.append([o, o])
for a, b in ranges:
    print(f"  {a}..{b}" + ("" if a == b else f" (len {b-a+1})"))
print("visible offsets base bytes:")
for o in [53, 54, 104, 121, 123, 124, 270, 271]:
    print(f"  off {o}: addr 0x{S+o:x} base=0x{data[S+o]:02x}")