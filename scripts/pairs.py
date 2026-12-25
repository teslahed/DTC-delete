codes = {
    'c1': 0xcd74a, 'c2': 0xcd754,
    'c3': 0xcdcfa, 'c4': 0xcdcfc,
    'c5': 0xcdd1a, 'c6': 0xcdd1c, 'c7': 0xcdd1e,
    'c8': 0xcdd22, 'c9': 0xcdd24,
    'c10': 0xcdd28,
}
addrs = {
    'a1': 0xce777, 'a2': 0xce778, 'a3': 0xce7aa, 'a4': 0xce7bb,
    'a5': 0xce7bd, 'a6': 0xce7be, 'a7': 0xce850, 'a8': 0xce851,
}
ck = list(codes)
ak = list(addrs)

print("feasible (code pair, addr pair, stride):")
combos = []
for i in range(len(ck)):
    for j in range(i + 1, len(ck)):
        n1, n2 = ck[i], ck[j]
        dp = codes[n2] - codes[n1]
        for m in range(len(ak)):
            for n in range(m + 1, len(ak)):
                m1, m2 = ak[m], ak[n]
                dq = addrs[m2] - addrs[m1]
                if dp % dq == 0:
                    s = dp // dq
                    if 1 <= s <= 15:
                        combos.append((n1, n2, m1, m2, s, dp, dq))

for c in combos:
    n1, n2, m1, m2, s, dp, dq = c
    print(f"  {n1:>4},{n2:<4} dp={dp:3d} -> {m1},{m2} dq={dq:3d}  s={s}")
print(f"total: {len(combos)}")

from collections import Counter
cnt = Counter(c[4] for c in combos)
print("stride counts:", dict(sorted(cnt.items())))