#!/usr/bin/env python3
"""Taban cizgi dogrulamasi: python3 base_check.py LOG [t0_sn] [t1_sn]"""
import re, sys
from collections import Counter, defaultdict
from statistics import median

f = sys.argv[1]
t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 120.0
t1 = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
rx = Counter()
nd = defaultdict(lambda: dict(dag=Counter(), par=Counter(), hop=[], dly=[], oth=0, same=0, n=0, seq=[], qd=0))
last = 0.0
for l in open(f, errors="ignore"):
    m = re.match(r"(\d+):(\d+)\.(\d+)\s+ID:(\d+)\s+TEL (.*)", l)
    if not m:
        continue
    t = int(m.group(1)) * 60 + int(m.group(2)) + int(m.group(3)) / 1000.0
    last = max(last, t)
    if t < t0 or t > t1:
        continue
    kv = dict(x.split("=") for x in m.group(5).split())
    s = int(kv["src"])
    d = nd[s]
    rx[int(kv["root"])] += 1
    d["n"] += 1
    d["dag"][int(kv["dag"])] += 1
    d["par"][int(kv["par"])] += 1
    d["hop"].append(int(kv["hop"]))
    d["dly"].append(int(kv["dly"]))
    d["oth"] += int(kv["alt"]) > 0
    d["same"] += int(kv["salt"]) > 0
    d["seq"].append(int(kv["seq"]))
    d["qd"] = max(d["qd"], int(kv["qd"]))
T = min(t1, last) - t0
print(f"pencere: {t0:.0f}-{min(t1, last):.0f} sn ({T:.0f} sn)\n")
print("dugum  kok  ebeveyn  hop  gecikme(ms,medyan)  PDR%   diger-DODAG-aday  ayni-DODAG-aday  kuyruk-dusen")
tot_n = tot_e = 0
for s in sorted(nd):
    d = nd[s]
    exp = max(d["seq"]) - min(d["seq"]) + 1
    pdr = 100.0 * d["n"] / exp
    tot_n += d["n"]; tot_e += exp
    print(f"{s:4d}   R{d['dag'].most_common(1)[0][0]}   {d['par'].most_common(1)[0][0]:5d}   {median(d['hop']):3.0f}   "
          f"{median(d['dly']):12.0f}      {pdr:5.1f}   {100.0*d['oth']/d['n']:10.0f}%      {100.0*d['same']/d['n']:10.0f}%   {d['qd']:6d}")
x1, x2 = rx[1] / T, rx[2] / T
print(f"\nkok yuku: R1={x1:.2f} paket/s  R2={x2:.2f} paket/s  oran={x1/max(x2,1e-9):.2f}")
print(f"Jain adalet indeksi J = {(x1+x2)**2/(2*(x1*x1+x2*x2)):.3f}   (1.0 = tam denge, 0.5 = tek koke yigilmis)")
print(f"ag PDR (kok tarafindan alinan / gonderilen) = {100.0*tot_n/tot_e:.1f}%")
A_ = [3, 7, 8, 10, 11, 13, 14]; a = [s for s in nd if s in A_]; b = [s for s in nd if s not in A_]
print("A grubu (R1 tarafi) R1'e bagli:", sum(nd[s]['dag'].most_common(1)[0][0] == 1 for s in a), "/", len(a),
      "| B grubu (R2 tarafi) R2'ye bagli:", sum(nd[s]['dag'].most_common(1)[0][0] == 2 for s in b), "/", len(b))
sw = [s for s in sorted(nd) if len(nd[s]['dag']) > 1]
print("pencerede DODAG degistiren dugumler:", sw if sw else "yok")
