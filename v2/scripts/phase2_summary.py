#!/usr/bin/env python3
"""Cross-group summary of the Phase-2 verdicts (default parameters + robustness over phase-locked sets)."""
import csv, glob, os, sys
from collections import Counter, defaultdict
R = os.path.dirname(os.path.abspath(__file__)) + "/../results/phase2/verdicts"
V = {os.path.basename(f)[9:-4]: list(csv.DictReader(open(f))) for f in glob.glob(R + "/verdicts_*.csv")}
d = V["default"]
groups = ["EA", "EB", "EB2", "EC", "ED", "EE", "EF", "EX"]
out = ["| arm | " + " | ".join(groups) + " | total |", "|---" * (len(groups) + 2) + "|"]
for arm in ("jain", "dnh", "fixed", "energy"):
    cells = []; tot = Counter()
    for g in groups:
        c = Counter(r["verdict"].replace(" (saturated)", "*") for r in d if r["group"] == g and r["arm"] == arm)
        tot += c
        cells.append(f"{c['SDN wins']}W {c['SDN loses']}L {c['equivalent']}E {c['not demonstrated']}N")
    out.append(f"| {arm} | " + " | ".join(cells) + f" | {tot['SDN wins']}W {tot['SDN loses']}L {tot['equivalent']}E {tot['not demonstrated']}N |")
rob = defaultdict(list)
for p, rows in V.items():
    for r in rows:
        rob[(r["group"], r["arm"], r["cell"])].append((p, r["verdict"]))
wins = [k for k, v in rob.items() if dict(v).get("default") == "SDN wins"]
robust = [k for k in wins if all(x == "SDN wins" for p, x in rob[k] if p not in ("default", "nophaselock"))]
out += ["", f"wins (default): {len(wins)}; robust in every phase-locked set: {len(robust)}"]
for arm in ("fixed", "energy"):
    w = [k for k in wins if k[1] == arm]; rr = [k for k in robust if k[1] == arm]
    gains = sorted(float(r["gain"]) for r in d if r["arm"] == arm and r["verdict"] == "SDN wins")
    out.append(f"  {arm}: {len(w)} wins, {len(rr)} robust, gain range {gains[0]:+.1f}..{gains[-1]:+.1f} %" if gains else f"  {arm}: none")
ab = [r for r in d if r["group"] == "AB"]
if ab:
    out += ["", "| ablation arm | " + " | ".join(sorted({r['cell'] for r in ab})) + " |", "|---" * (1 + len({r['cell'] for r in ab})) + "|"]
    for arm in sorted({r["arm"] for r in ab}):
        m = {r["cell"]: f"{float(r['gain']):+.1f} % {r['verdict'][:4]}" for r in ab if r["arm"] == arm}
        out.append(f"| {arm} | " + " | ".join(m.get(c, "-") for c in sorted(m)) + " |")
print("\n".join(out))
