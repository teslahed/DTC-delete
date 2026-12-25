#!/usr/bin/env python3
import struct
d=open('/tmp/svedit_unpacked_raw.bin','rb').read()
# candidate values: status base 0xce742, and some table-base guesses
targets={'ce742':0xce742,'ce740':0xce740,'cdfe0':0xcdfe0,'cd000':0xcd000,'cd700':0xcd700,
         'ce000':0xce000,'cdca0':0xcdca0,'ce5a0':0xce5a0,'ce640':0xce640,'ce6b0':0xce6b0}
for name,v in targets.items():
    pat=struct.pack('<I',v)
    offs=[]
    i=d.find(pat)
    while i!=-1 and len(offs)<12:
        offs.append(i); i=d.find(pat,i+1)
    if offs:
        print(f"{name} ({v:#x}): {len(offs)} hits at {[hex(o) for o in offs[:12]]}")
# Also search for the 4 stride/len combos? too many. Instead search for runs of the status region pattern.