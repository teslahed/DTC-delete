BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()

# Print hex dump of the DTC code region and status region with BASE->OUT marking
def hexdump(data, start, end, label):
    print(f"=== {label} [{start:#x}..{end:#x}) ===")
    for base in range(start, end, 16):
        chunk = data[base:base+16]
        hexs = ' '.join(f'{b:02x}' for b in chunk)
        asc = ''.join(chr(b) if 32<=b<127 else '.' for b in chunk)
        print(f"{base:#08x}: {hexs:<47}  {asc}")

hexdump(BASE, 0xcd740, 0xcd760, "BASE code cluster1")
hexdump(OUT,  0xcd740, 0xcd760, "OUT  code cluster1")
hexdump(BASE, 0xcdd10, 0xcdd30, "BASE code cluster3")
hexdump(OUT,  0xcdd10, 0xcdd30, "OUT  code cluster3")
hexdump(BASE, 0xce010, 0xce030, "BASE code cluster4")
hexdump(OUT,  0xce010, 0xce030, "OUT  code cluster4")
hexdump(BASE, 0xce740, 0xce860, "BASE status region")
hexdump(OUT,  0xce740, 0xce860, "OUT  status region")