import re, sys
from collections import defaultdict
f = sys.argv[1]; T0 = int(sys.argv[2]) if len(sys.argv) > 2 else 300
IV = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5   # ortalama gönderim aralığı (sn)
N = 15
def ts(l):
    m = re.match(r"(\d+):(\d+)\.(\d+)", l)
    return int(m.group(1))*60 + int(m.group(2)) + int(m.group(3))/1000 if m else None
recv = defaultdict(int); tend = 0
blocks = []; cur = None
for l in open(f):
    t = ts(l)
    if t is None: continue
    tend = max(tend, t)
    if t < T0: continue
    m = re.search(r"ID:1\s.*Received request '.*' from fd00::\w+:\w+:\w+:(\w+)", l)
    if m: recv[int(m.group(1), 16)] += 1
    if "routing links in total" in l: cur = {}; blocks.append(cur); continue
    m = re.search(r"links: fd00::\w+:\w+:\w+:(\w+)\s+to fd00::\w+:\w+:\w+:(\w+)\s", l)
    if m and cur is not None: cur[int(m.group(1), 16)] = int(m.group(2), 16)
dur = tend - T0
exp = dur / IV
print(f"pencere: {T0}-{tend:.0f} sn ({dur:.0f} sn), düğüm başına beklenen ≈ {exp:.0f} paket")
per = {n: min(100.0, 100*recv.get(n, 0)/exp) for n in range(2, N+2)}
print("düğüm başına teslim %:", " ".join(f"{n}:{per[n]:.0f}" for n in sorted(per)))
print(f"AĞ GOODPUT (kopuk=0): {sum(per.values())/N:.1f}%   en kötü düğüm: {min(per.values()):.0f}%   <%50 olan düğüm: {sum(1 for v in per.values() if v < 50)}")
def depth(n, par):
    d = 0
    while n in par and d < 20: n = par[n]; d += 1
    return d
ms, md = [], []
for b in blocks:
    if len(b) < N - 2: continue
    kids = defaultdict(int)
    for c in b:
        x = c
        while x in b and b[x] != 1: x = b[x]; kids[x] += 1
    ms.append(max(kids.values()) if kids else 0); md.append(max(depth(c, b) for c in b))
if ms: print(f"ağaç ({len(ms)} anlık görüntü): en büyük alt-ağaç ort={sum(ms)/len(ms):.1f} maks={max(ms)} | derinlik ort={sum(md)/len(md):.1f} maks={max(md)}")
