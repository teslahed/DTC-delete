BASE = open('/home/christopher/Documents/Mini R56/remaps/DPF OFF EGR OFF STAGE 1 -Rework low fuel nohardcut.bin','rb').read()
OUT  = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin','rb').read()
YB   = open('/home/christopher/Documents/Mini R56/remaps/stage1--YK10KMXorig.bin','rb').read()
YO   = open('/home/christopher/Documents/Mini R56/remaps/SVEDIT_DPFOFF_EGROFF_YK10KMXorig.bin','rb').read()

S = 0xce742
N = len(BASE)
dBO = [i for i in range(N) if BASE[i] != OUT[i]]

# code starts = even offsets below status region
code_pos = sorted(p for p in dBO if p % 2 == 0 and p < S)
sparse = [p for p in code_pos if p < 0xcde70]
dense  = [p for p in code_pos if p >= 0xcde70]
print("code starts:", len(code_pos), " sparse:", len(sparse), " dense:", len(dense))
assert len(code_pos) == 50, code_pos

# status diffs in BASE->OUT must be exactly V8
status_diffs = sorted(p for p in dBO if S <= p < S + 0x400)
V8 = status_diffs
print("status diffs BASE->OUT:", [hex(p) for p in status_diffs])
obs = sorted(set(p - S for p in V8) | {0xce82d-S,0xce82e-S,0xce831-S,0xce832-S,0xce841-S})
V8i = set(p - S for p in V8)
Y5i = {0xce82d-S,0xce82e-S,0xce831-S,0xce832-S,0xce841-S}
print("observed idx:", obs)

def cands(positions):
    c = set()
    for p in positions:
        for I in obs:
            t = p - 2*I
            if 0 <= t <= p:
                c.add(t)
    return sorted(c)

Ta_c = cands(dense)
Tb_c = cands(sparse)
print("Ta candidates:", len(Ta_c), "Tb candidates:", len(Tb_c))

sols = []
for Ta in Ta_c:
    idxA = {(p - Ta)//2 for p in dense}
    for Tb in Tb_c:
        idxB = {(p - Tb)//2 for p in sparse}
        U = idxA | idxB
        if not set(obs) <= U: continue
        ok = all(BASE[S+i] == 0 for i in U - set(obs))
        if not ok: continue
        if any(BASE[S+i] == 0 for i in V8i): continue
        sols.append((Ta, Tb))

print(f"\n{len(sols)} solutions:")
for Ta, Tb in sols:
    idxA = sorted((p-Ta)//2 for p in dense)
    idxB = sorted((p-Tb)//2 for p in sparse)
    print(f"  Ta={Ta:#x} ({Ta}), Tb={Tb:#x} ({Tb})")
    print(f"    idxA={idxA}")
    print(f"    idxB={idxB}")