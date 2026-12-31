#!/usr/bin/env python3
"""Phase-2 decision rule on the count-based energy model (docs/PHASE2_PLAN.md, "Karar kurali").

  energy_compare2.py --energy energy2.csv --analysis v2/results/phase2 --out report.md [--params default] [--csv rows.csv]

Lifetime to the first client battery (energy_model.py), seed-paired against base of the same cell
(E-F: base of ea_i100_xK; ablation cells: base of the main cell). Holm within group x arm.
  SDN wins      Holm p < 0.05, median change >= +10 %, PDR guard: lower 95 % CI of the PDR difference > -1 point
  SDN loses     Holm p < 0.05, median change <= -10 %
  equivalent    TOST with +-5 % on the log ratio, Holm on the larger one-sided p < 0.05
  not demonstrated  otherwise; a cell whose base saturates in more than 20 % of the seeds is reported, not interpreted.
"""
import argparse, csv, glob, math, os, sys
from collections import defaultdict
from statistics import median
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phase2_matrix as M
from paired_stats import boot_ci, holm, wilcoxon_exact

DELTA = math.log(1.05)
WIN = {"EA": "all", "EB": "all", "EB2": "all", "EC": "all", "ED": "flips", "EE": "fail", "EF": "late", "EX": "all", "AB": "all"}
GROUPS = ("EA", "EB", "EB2", "EC", "ED", "EE", "EF", "EX", "AB")
MAIN_ARMS = ("jain", "dnh", "fixed", "energy")


def w_onesided(d, greater):
    """Exact one-sided Wilcoxon signed-rank p (zeros dropped, ties by mid-ranks), by the sign distribution."""
    d = [x for x in d if x != 0]
    if not d:
        return 1.0
    r = [2 * x for x in stats.rankdata([abs(x) for x in d])]          # doubled: integers with mid-ranks
    w = sum(a for a, x in zip(r, d) if x > 0)
    dist = {0: 1}
    for a in r:
        nd = defaultdict(int)
        for s, c in dist.items():
            nd[s] += c; nd[s + int(a)] += c
        dist = nd
    tot = 2 ** len(d)
    return sum(c for s, c in dist.items() if (s >= w - 1e-9 if greater else s <= w + 1e-9)) / tot


def load(path, params):
    D = defaultdict(dict)
    for r in csv.DictReader(open(path)):
        if r["params"] == params:
            D[r["scenario"]][int(r["seed"])] = r
    return D


def load_pdr(root):
    P = defaultdict(dict)
    for g, w in WIN.items():
        for f in glob.glob(f"{root}/{g}/per_seed.csv"):
            for r in csv.DictReader(open(f)):
                if r["window"] == w and r["PDR"]:
                    P[r["scenario"]][int(r["seed"])] = float(r["PDR"])
    return P


def pairs(g, arm):
    out = []
    for c in M.CELLS:
        if c["group"] != g or arm not in c["arms"]:
            continue
        if g == "EF":
            ref = f"ea_i100_x{c['K']}_base"
        elif g == "AB":
            ref = c["name"][3:] + "_base"
        else:
            ref = c["name"] + "_base"
        out.append((c["name"], ref, f"{c['name']}_{arm}"))
    return out


def compare(D, P, g, arm, ref_arm="base"):
    rows = []
    for cell, bref, asc in pairs(g, arm):
        if ref_arm != "base":
            bref = bref[: -len("_base")] + "_" + ref_arm
            if g == "AB":
                bref = bref  # fixed of the main cell
        b, a = D.get(bref, {}), D.get(asc, {})
        seeds = sorted(set(b) & set(a))
        if len(seeds) < 5:
            continue
        r = [math.log(float(a[s]["life_days"]) / float(b[s]["life_days"])) for s in seeds]
        p2, _ = wilcoxon_exact(r)
        pt = max(w_onesided([x + DELTA for x in r], True), w_onesided([x - DELTA for x in r], False))
        pb, pa = P.get(bref, {}), P.get(asc, {})
        dp = [pa[s] - pb[s] for s in seeds if s in pa and s in pb]
        lo = boot_ci(dp)[0] if len(dp) >= 5 else None
        nsat = sum(int(b[s]["sat"]) for s in seeds)
        f = lambda X, k: median(float(X[s][k]) for s in seeds if X[s][k] not in ("", "nan"))
        rows.append(dict(cell=cell, ref=bref, n=len(seeds), Lb=f(b, "life_days"), La=f(a, "life_days"),
                         gain=100 * (math.exp(median(r)) - 1), ci=[100 * (math.exp(x) - 1) for x in boot_ci(r)],
                         p=p2, pt=pt, pdr_lo=lo, nsat=nsat, valid=nsat <= 0.2 * len(seeds),
                         epk=(f(b, "e_per_pkt_mJ"), f(a, "e_per_pkt_mJ")), je=(f(b, "jain_E"), f(a, "jain_E"))))
    if not rows:
        return rows
    for k, src in (("ph", "p"), ("pth", "pt")):
        for x, h in zip(rows, holm([x[src] for x in rows])):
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
    ap.add_argument("--energy", required=True); ap.add_argument("--analysis", required=True)
    ap.add_argument("--out", required=True); ap.add_argument("--params", default="default")
    ap.add_argument("--csv", default=None)
    a = ap.parse_args()
    D, P = load(a.energy, a.params), load_pdr(a.analysis)
    L = [f"# Phase 2 energy: arm vs base (parameters `{a.params}`)", "",
         "Lifetime to the first client battery; seed-paired; Holm within group and arm. Rule: docs/PHASE2_PLAN.md.", ""]
    allrows = []
    for g in GROUPS:
        arms = M.ABL if g == "AB" else MAIN_ARMS
        for arm in arms:
            rows = compare(D, P, g, arm)
            if not rows:
                continue
            L += [f"## {g}: {arm} vs base (window `{WIN[g]}`)", "",
                  "| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |",
                  "|---|---|---|---|---|---|---|---|---|---|---|"]
            for x in rows:
                guard = "-" if x["pdr_lo"] is None else f"{x['pdr_lo']:+.2f}"
                L.append(f"| {x['cell']} | {x['Lb']:.0f} | {x['La']:.0f} | {x['gain']:+.1f} % [{x['ci'][0]:+.1f}, {x['ci'][1]:+.1f}] | {x['ph']:.4f} | "
                         f"{x['pth']:.4f} | {guard} | {x['nsat']}/{x['n']} | {x['epk'][0]:.2f} -> {x['epk'][1]:.2f} | "
                         f"{x['je'][0]:.3f} -> {x['je'][1]:.3f} | {x['verdict']} |")
                allrows.append(dict(params=a.params, group=g, arm=arm, **{k: v for k, v in x.items() if k not in ("ci", "epk", "je")},
                                    ci_lo=x["ci"][0], ci_hi=x["ci"][1]))
            L.append("")
    open(a.out, "w").write("\n".join(L) + "\n")
    if a.csv and allrows:
        with open(a.csv, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(allrows[0])); w.writeheader(); w.writerows(allrows)
    print(f"{len(allrows)} rows -> {a.out}")


if __name__ == "__main__":
    main()
