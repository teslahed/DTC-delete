BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()

def diffs(a,b):
    return [i for i in range(len(a)) if a[i]!=b[i]]

dB = diffs(BASE,OUT)

# Code region: zeroed DTC codes are 2-byte BE. Collect all diff offsets in 0xcd000..0xcf000.
code_diffs = [i for i in dB if 0xcd000 <= i < 0xcf000]
# Group contiguous diff bytes into runs
runs = []
i = 0
while i < len(code_diffs):
    j = i
    while j+1 < len(code_diffs) and code_diffs[j+1] == code_diffs[j]+1:
        j += 1
    runs.append((code_diffs[i], code_diffs[j]))  # inclusive
    i = j+1

print("=== Code diff runs in 0xcd000..0xcf000 (BASE->OUT) ===")
codes = []
for (s,e) in runs:
    # read 2-byte codes across the run from BASE
    val = []
    p = s
    while p <= e:
        v = (BASE[p]<<8)|BASE[p+1]
        val.append(v)
        p += 2
    codes.append((s,e,val))
    print(f"  {s:#07x}..{e:#07x} len {e-s+1:2d}  codes: {[f'{v:04x}' for v in val]}")

# Status region diffs
stat_diffs = [i for i in dB if 0xce700 <= i < 0xcfa00]
print("\n=== Status region diffs (0xce700..0xcfa00) ===")
for i in stat_diffs:
    print(f"  {i:#07x}: {BASE[i]:02x}->{OUT[i]:02x}  idx={i-0xce742}")

# Other diffs (outside code+status)
other = [i for i in dB if not (0xcd000 <= i < 0xcf000) and not (0xce700 <= i < 0xcfa00)]
print(f"\n=== Other diffs: {len(other)} ===")
for i in other:
    print(f"  {i:#07x}: {BASE[i]:02x}->{OUT[i]:02x}")

print(f"\nTotal code codes: {sum(len(v) for _,_,v in codes)}")
print(f"Status diffs: {len(stat_diffs)}")