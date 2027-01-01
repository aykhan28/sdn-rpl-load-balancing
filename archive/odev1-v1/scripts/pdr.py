import re, sys
from collections import defaultdict
T0 = 300  # ilk 5 dk atılır (sn)
first, last = {}, {}
for l in open(sys.argv[1]):
    m = re.match(r"(\d+):(\d+)\.\d+\s+ID:(\d+)\s.*Tx/Rx/MissedTx: (\d+)/(\d+)", l)
    if not m: continue
    t = int(m.group(1))*60 + int(m.group(2)); n = int(m.group(3))
    tx, rx = int(m.group(4)), int(m.group(5))
    if t >= T0:
        first.setdefault(n, (tx, rx)); last[n] = (tx, rx)
tot_tx = tot_rx = 0
for n in sorted(last):
    dt = last[n][0]-first[n][0]; dr = last[n][1]-first[n][1]
    if dt > 0:
        tot_tx += dt; tot_rx += dr
        print(f"ID {n:2d}: PDR={100*dr/dt:5.1f}%  ({dr}/{dt})")
print(f"TOPLAM: {100*tot_rx/tot_tx:.1f}%")
