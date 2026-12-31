#!/usr/bin/env python3
"""Arm-vs-base comparison of the count-based energy model (docs/ENERGY_MODEL.md, decision rule there).

  energy_compare.py --energy energy.csv --phase1 v2/results/phase1 --out report.md [--params default]
"""
import argparse, csv, math, os, sys
from collections import defaultdict
from itertools import product
from statistics import median
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phase1_matrix as M
from paired_stats import boot_ci, holm, wilcoxon_exact

DELTA = math.log(1.05)
WIN = {"SA": "all", "SX": "all", "SB": "all", "SC": "all", "SE": "fail", "SF": "late", "SD": "flips"}


def w_onesided(d, greater):
    """Exact one-sided Wilcoxon signed-rank p (zeros dropped); greater=True tests median > 0."""
    from scipy import stats
    d = [x for x in d if x != 0]
    n = len(d)
    if n == 0:
        return 1.0
    r = stats.rankdata([abs(x) for x in d])
    w = sum(a for a, x in zip(r, d) if x > 0)
    cnt = 0
    for signs in product((0, 1), repeat=n):
        ws = sum(a for a, s in zip(r, signs) if s)
        if (ws >= w - 1e-9) if greater else (ws <= w + 1e-9):
            cnt += 1
    return cnt / 2 ** n


def load(path, params):
    D = defaultdict(dict)
    for r in csv.DictReader(open(path)):
        if r["params"] == params:
            D[r["scenario"]][int(r["seed"])] = r
    return D


def load_pdr(root):
    P = defaultdict(dict)
    for g, w in WIN.items():
        f = f"{root}/{g}/per_seed.csv"
        if not os.path.exists(f):
            continue
        for r in csv.DictReader(open(f)):
            if r["window"] == w and r["PDR"]:
                P[r["scenario"]][int(r["seed"])] = float(r["PDR"])
    return P


def compare(D, P, g, arm):
    cells = [c["name"] for c in M.CELLS if c["group"] == g and "base" in c["arms"] and arm in c["arms"]]
    rows = []
    for c in cells:
        b, a = D.get(f"{c}_base", {}), D.get(f"{c}_{arm}", {})
        seeds = sorted(set(b) & set(a))
        if len(seeds) < 5:
            continue
        r = [math.log(float(a[s]["life_days"]) / float(b[s]["life_days"])) for s in seeds]
        p2, _ = wilcoxon_exact(r)
        pt = max(w_onesided([x + DELTA for x in r], True), w_onesided([x - DELTA for x in r], False))
        pb, pa = P.get(f"{c}_base", {}), P.get(f"{c}_{arm}", {})
        dp = [pa[s] - pb[s] for s in seeds if s in pa and s in pb]
        lo = boot_ci(dp)[0] if len(dp) >= 5 else None
        nsat = sum(int(b[s]["sat"]) for s in seeds)
        rows.append(dict(cell=c, n=len(seeds), Lb=median(float(b[s]["life_days"]) for s in seeds),
                         La=median(float(a[s]["life_days"]) for s in seeds), gain=100 * (math.exp(median(r)) - 1),
                         ci=[100 * (math.exp(x) - 1) for x in boot_ci(r)], p=p2, pt=pt, pdr_lo=lo,
                         valid=nsat <= 2, nsat=nsat,
                         epk=(median(float(b[s]["e_per_pkt_mJ"] or "nan") for s in seeds),
                              median(float(a[s]["e_per_pkt_mJ"] or "nan") for s in seeds)),
                         je=(median(float(b[s]["jain_E"]) for s in seeds), median(float(a[s]["jain_E"]) for s in seeds)),
                         imean=(median(float(b[s]["i_mean"]) for s in seeds), median(float(a[s]["i_mean"]) for s in seeds))))
    if not rows:
        return rows
    for k, src in (("ph", "p"), ("pth", "pt")):
        hs = holm([x[src] for x in rows])
        for x, h in zip(rows, hs):
            x[k] = h
    for x in rows:
        if x["ph"] < 0.05 and x["gain"] >= 10 and (x["pdr_lo"] is None or x["pdr_lo"] > -1):
            x["verdict"] = "SDN wins"
        elif x["ph"] < 0.05 and x["gain"] <= -10:
            x["verdict"] = "SDN loses"
        elif x["pth"] < 0.05:
            x["verdict"] = "equivalent"
        else:
            x["verdict"] = "not demonstrated"
        if not x["valid"]:
            x["verdict"] += " (saturated)"
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--energy", required=True); ap.add_argument("--phase1", required=True)
    ap.add_argument("--out", required=True); ap.add_argument("--params", default="default")
    ap.add_argument("--csv", default=None, help="also write the verdict rows as CSV")
    a = ap.parse_args()
    D, P = load(a.energy, a.params), load_pdr(a.phase1)
    L = [f"# Energy model: arm vs base (parameters `{a.params}`)", "",
         "Lifetime to the first client battery; seed-paired; Holm within group and arm. Rule: docs/ENERGY_MODEL.md.", ""]
    allrows = []
    for g in ("SA", "SX", "SB", "SC", "SE", "SF", "SD"):
        for arm in ("jain", "dnh"):
            rows = compare(D, P, g, arm)
            if g == "SC":
                rows = [x for x in rows if not x["cell"].startswith("sa_")]
            if not rows:
                continue
            L += [f"## {g}: {arm} vs base (window `{WIN[g]}`)", "",
                  "| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |",
                  "|---|---|---|---|---|---|---|---|---|---|---|"]
            for x in rows:
                guard = "-" if x["pdr_lo"] is None else f"{x['pdr_lo']:+.2f}"
                L.append(f"| {x['cell']} | {x['Lb']:.0f} | {x['La']:.0f} | {x['gain']:+.1f} % [{x['ci'][0]:+.1f}, {x['ci'][1]:+.1f}] | {x['ph']:.4f} | "
                         f"{x['pth']:.4f} | {guard} | {x['nsat']}/{x['n']} | "
                         f"{x['epk'][0]:.2f} -> {x['epk'][1]:.2f} | {x['je'][0]:.3f} -> {x['je'][1]:.3f} | {x['verdict']} |")
                allrows.append(dict(params=a.params, group=g, arm=arm, **{k: v for k, v in x.items() if k not in ("ci", "epk", "je", "imean")},
                                    ci_lo=x["ci"][0], ci_hi=x["ci"][1]))
            L.append("")
    open(a.out, "w").write("\n".join(L) + "\n")
    if a.csv:
        with open(a.csv, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(allrows[0])); w.writeheader(); w.writerows(allrows)
    print("\n".join(L[:3]), f"... {len(allrows)} rows")


if __name__ == "__main__":
    main()
