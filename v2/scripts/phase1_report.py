#!/usr/bin/env python3
"""Tables of one matrix group, following docs/PHASE1_EXPERIMENT_PLAN.md (families, decision rule, groupings).

Usage: phase1_report.py GROUP [--root v2/results/phase1] [--jobs 2] [--skip-analyze]
Runs analyze.py on the group's logs, then writes <root>/<GROUP>/report.md. Needs the S-A analysis for S-X, S-C and S-F.
"""
import argparse, csv, glob, math, os, re, subprocess, sys
from collections import defaultdict
from statistics import mean, median, stdev
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyze as A
import phase1_matrix as M
from paired_stats import boot_ci, holm, wilcoxon_exact

ROOT = M.V2 + "/results/phase1"
SEC = [("J_off", "offered Jain", 3), ("delay_ms", "delay (ms)", 0), ("B_ctl", "control on air (B/s)", 0), ("txair_max", "max TX airtime (%)", 2)]
DIAG = [("J", 3), ("hop", 2), ("qf_data", 0), ("na_data", 0), ("cl_data", 0), ("loss_res", 0), ("sw", 0), ("sdn_moves", 1), ("pin_deliv", 0), ("pin_etx", 2)]
WIN = {"SA": "all", "SX": "all", "SB": "all", "SC": "all", "SE": "fail", "SF": "late", "SD": "flips"}


def load(root):
    D = defaultdict(dict)
    for f in glob.glob(root + "/*/per_seed.csv"):
        for r in csv.DictReader(open(f)):
            D[(r["scenario"], r["window"])][int(r["seed"])] = r
    return D


def col(D, sc, w, m):
    return {k: float(r[m]) for k, r in D[(sc, w)].items() if r.get(m) not in (None, "", "nan")}


def test(x, y):
    """Paired comparison y - x on common seeds, or None below 3 pairs."""
    cm = sorted(set(x) & set(y))
    if len(cm) < 3:
        return None
    d = [y[k] - x[k] for k in cm]
    p, rb = wilcoxon_exact(d)
    xs, ys = [x[k] for k in cm], [y[k] for k in cm]
    pt = math.nan if stdev(xs) == 0 and stdev(ys) == 0 else float(stats.ttest_ind(ys, xs, equal_var=False).pvalue)
    return dict(n=len(cm), x=xs, y=ys, d=d, med=median(d), ci=boot_ci(d), p=p, rb=rb, welch=pt, zero=sum(v == 0 for v in d))


def ms(v, nd):
    return f"{mean(v):.{nd}f} ± {stdev(v):.{nd}f}" if len(v) > 1 else (f"{v[0]:.{nd}f}" if v else "-")


def family(D, pairs, w, m):
    """pairs: [(label, base, arm)] -> {label: result with Holm p}."""
    r = {l: test(col(D, b, w, m), col(D, s, w, m)) for l, b, s in pairs}
    ok = [l for l in r if r[l]]
    for l, h in zip(ok, holm([r[l]["p"] for l in ok])):
        r[l]["holm"] = h
    return r


def verdict(p, j):
    if p is None:
        return "not measured"
    if p["holm"] < 0.05 and p["med"] >= 1:
        return "**SDN wins**"
    if p["holm"] < 0.05 and p["med"] <= -1:
        return "**SDN loses**"
    if p["ci"][0] > -1 and j and j["holm"] < 0.05 and j["med"] > 0:
        return "balance-only gain"
    return "no demonstrated difference"


def compare(D, pairs, w, title):
    P, J = family(D, pairs, w, "PDR"), family(D, pairs, w, "J_off")
    L = [f"### {title}", "", f"Window `{w}`; family of {sum(v is not None for v in P.values())} tests per metric.", "",
         "| cell | n | PDR reference % | PDR arm % | median diff [95 % CI], points | rank-biserial | Wilcoxon p | Holm p | Welch p | zero diffs | verdict |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for l, _, _ in pairs:
        r = P[l]
        if r is None:
            L.append(f"| {l} | <3 | not measured |" + " |" * 8); continue
        L.append(f"| {l} | {r['n']} | {ms(r['x'], 2)} | {ms(r['y'], 2)} | {r['med']:+.2f} [{r['ci'][0]:+.2f}, {r['ci'][1]:+.2f}] | {r['rb']:+.2f} | "
                 f"{r['p']:.4f} | {r['holm']:.4f} | {'-' if math.isnan(r['welch']) else format(r['welch'], '.4f')} | {r['zero']} | {verdict(r, J[l])} |")
    L += ["", "Secondary metrics: reference -> arm, median difference (Holm p within the metric)", "",
          "| cell | " + " | ".join(t for _, t, _ in SEC) + " |", "|---|" + "---|" * len(SEC)]
    F = {m: family(D, pairs, w, m) for m, _, _ in SEC}
    for l, _, _ in pairs:
        L.append(f"| {l} | " + " | ".join("-" if F[m][l] is None else f"{mean(F[m][l]['x']):.{nd}f} -> {mean(F[m][l]['y']):.{nd}f}, {F[m][l]['med']:+.{nd}f} ({F[m][l]['holm']:.3f})"
                                          for m, _, nd in SEC) + " |")
    return L + [""]


def diag(D, scs, w):
    L = ["### Diagnostics (mean over seeds)", "", "| run group | " + " | ".join(m for m, _ in DIAG) + " |", "|---|" + "---|" * len(DIAG)]
    for sc in scs:
        v = [(list(col(D, sc, w, m).values()), nd) for m, nd in DIAG]
        L.append(f"| {sc} | " + " | ".join(f"{mean(x):.{nd}f}" if x else "-" for x, nd in v) + " |")
    return L + [""]


def dod(D, rows, w, title):
    """rows: [(label, base1, arm1, base2, arm2)]: (arm2 - base2) - (arm1 - base1) in PDR points."""
    r = {}
    for l, b1, s1, b2, s2 in rows:
        c = [col(D, z, w, "PDR") for z in (b1, s1, b2, s2)]
        cm = set.intersection(*map(set, c))
        r[l] = test({k: c[1][k] - c[0][k] for k in cm}, {k: c[3][k] - c[2][k] for k in cm})
    ok = [l for l in r if r[l]]
    for l, h in zip(ok, holm([r[l]["p"] for l in ok])):
        r[l]["holm"] = h
    L = [f"### {title}", "", "| contrast | n | SDN effect 1 (points) | SDN effect 2 (points) | median change [95 % CI] | Wilcoxon p | Holm p |", "|---|---|---|---|---|---|---|"]
    for l in r:
        q = r[l]
        L.append(f"| {l} | - |" + " |" * 5 if q is None else f"| {l} | {q['n']} | {ms(q['x'], 2)} | {ms(q['y'], 2)} | {q['med']:+.2f} [{q['ci'][0]:+.2f}, {q['ci'][1]:+.2f}] | {q['p']:.4f} | {q['holm']:.4f} |")
    return L + [""]


def eq_groups(D):
    eq = {(k, s): len(M.mt.generate(k, s)[1]["eq"]) for k in M.mt.KINDS for s in M.SEEDS}
    grp = lambda e: "low 1-2" if e <= 2 else "mid 5-7" if e <= 7 else "high 8-10"
    L = []
    for arm in ("jain", "dnh"):
        R = {}
        for lv in (0, 1):
            X, Y = defaultdict(dict), defaultdict(dict)
            for k, ks in (("grid25", (10, 25)), ("rand25lo", (10, 25)), ("rand25hi", (10, 25)), ("rand50hi", (5, 12))):
                b, y = col(D, f"sb_{k}_x{ks[lv]}_base", "all", "PDR"), col(D, f"sb_{k}_x{ks[lv]}_{arm}", "all", "PDR")
                for s in set(b) & set(y):
                    g = grp(eq[(k, s)]); X[g][(k, s)] = b[s]; Y[g][(k, s)] = y[s]
            for g in ("low 1-2", "mid 5-7", "high 8-10"):
                R[(("lower load", "higher load")[lv], g)] = test(X[g], Y[g])
        ok = [l for l in R if R[l]]
        for l, h in zip(ok, holm([R[l]["p"] for l in ok])):
            R[l]["holm"] = h
        L += [f"### By number of equal-hop alternatives: {arm} vs base (PDR)", "",
              "| load | equal-hop clients | n topologies | base % | arm % | median diff [95 % CI] | better / equal / worse | Wilcoxon p | Holm p |", "|---|---|---|---|---|---|---|---|---|"]
        for (a, g), r in R.items():
            if r:
                L.append(f"| {a} | {g} | {r['n']} | {ms(r['x'], 2)} | {ms(r['y'], 2)} | {r['med']:+.2f} [{r['ci'][0]:+.2f}, {r['ci'][1]:+.2f}] | "
                         f"{sum(v > 0 for v in r['d'])} / {r['zero']} / {sum(v < 0 for v in r['d'])} | {r['p']:.4f} | {r['holm']:.4f} |")
        L.append("")
    return L


def node_loss(R, n, t0, t1):
    ss = R["stat"].get(n)
    if not ss:
        return None
    a, b = math.ceil(A.at(ss, lambda s: s["stx"], t0)), math.floor(A.at(ss, lambda s: s["stx"], t1))
    miss = A.at(ss, lambda s: s["miss"], t1) - A.at(ss, lambda s: s["miss"], t0)
    got = len({d["seq"] for d in R["by_src"][n] if a <= d["seq"] < b})
    return (max(0, b - a) + miss, got)


def dead_root(D, logs):
    """Plan section 8.3."""
    L = ["### Moves towards the dead root (defect P6, not fixed)", "",
         "| cell | seeds with a new move | confirmed by the node (seeds) | first move after kill (s) | seeds with renewals towards the dead root | PDR diff, seeds with confirmed move: median (n) | seeds without: median (n) | packets of re-pinned nodes lost in the next 90 s: SDN | same nodes in base |",
         "|---|---|---|---|---|---|---|---|---|"]
    det = ["", "Per seed: " ]
    for c in [c for c in M.CELLS if c["group"] == "SE"]:
        kr = c["cfg"]["KILL_ROOT"]
        for arm in ("jain", "dnh"):
            sc = f"{c['name']}_{arm}"
            new, conf, ren, tm = [], [], [], []
            tot = [0.0, 0, 0.0, 0]
            files = sorted(glob.glob(f"{logs}/{sc}_s*.log"), key=lambda f: int(re.search(r"_s(\d+)\.log", f)[1]))
            for f in files:
                s = int(re.search(r"_s(\d+)\.log", f)[1])
                R = A.parse(f)
                k = A.ev_time(R, "kill")
                dec, dag, r_, prev = [], {}, False, set()
                for line in open(f, errors="ignore"):
                    q = line.rstrip("\n").split("\t", 2)
                    if len(q) < 3 or not re.match(r"\d+:\d+\.\d+$", q[0]):
                        continue
                    t, m = A.tsec(q[0]), q[2]
                    if m.startswith("TEL "):
                        d = A.kv(m); dag[d["src"]] = d["dag"]
                    elif m.startswith("DEC ") and t >= k and A.kv(m).get("to") == kr:
                        d = A.kv(m); dec.append((t, d["node"], d["via"])); prev.add(d["node"])
                    elif m.startswith("TX ") and "cmd=PIN" in m and t >= k:
                        n, tgt = map(int, m.split("cmd=PIN ")[1].split()[:2])
                        r_ |= n not in prev and (tgt == kr or dag.get(tgt) == kr)
                ok = [(t, n) for t, n, v in dec if any(t <= a[0] < t + 30 and a[1] == n and a[2] == v and a[4] >= 0 for a in R["pinact"])]
                if dec:
                    new.append(s); tm.append(dec[0][0] - k)
                if ok:
                    conf.append(s)
                    B = A.parse(f.replace(f"_{arm}_s", "_base_s"))
                    for t, n in ok:
                        x, y = node_loss(R, n, t, t + 90), node_loss(B, n, t, t + 90)
                        if x and y:
                            tot[0] += x[0]; tot[1] += x[1]; tot[2] += y[0]; tot[3] += y[1]
                if r_:
                    ren.append(s)
            b, y = col(D, f"{c['name']}_base", "fail", "PDR"), col(D, sc, "fail", "PDR")
            di = {s: y[s] - b[s] for s in set(b) & set(y)}
            w, wo = [di[s] for s in di if s in conf], [di[s] for s in di if s not in conf]
            f2 = lambda v: f"{median(v):+.2f} ({len(v)})" if v else "- (0)"
            ls = lambda o, g: f"{100 * (1 - g / o):.1f} % of {o:.0f}" if o else "-"
            L.append(f"| {sc} | {len(new)}/{len(files)} | {len(conf)}/{len(files)} | {median(tm):.0f} | {len(ren)}/{len(files)} | {f2(w)} | {f2(wo)} | {ls(tot[0], tot[1])} | {ls(tot[2], tot[3])} |"
                     if tm else f"| {sc} | 0/{len(files)} | 0/{len(files)} | - | {len(ren)}/{len(files)} | - (0) | {f2(wo)} | - | - |")
            det.append(f"- {sc}: new move in seeds {new or '-'}, confirmed {conf or '-'}, renewals {ren or '-'}; PDR diff " +
                       ", ".join(f"{s}: {di[s]:+.2f}" for s in sorted(di)))
    return L + det + [""]


def simple(D, scs, w, cols, title):
    L = [f"### {title}", "", "| run group | " + " | ".join(t for _, t, _ in cols) + " |", "|---|" + "---|" * len(cols)]
    for sc in scs:
        o = []
        for m, _, nd in cols:
            v = list(col(D, sc, w, m).values())
            o.append(f"{ms(v, nd)} (n={len(v)})" if v else "-")
        L.append(f"| {sc} | " + " | ".join(o) + " |")
    return L + [""]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("group"); ap.add_argument("--root", default=ROOT); ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--skip-analyze", action="store_true")
    a = ap.parse_args()
    g, out = a.group, f"{a.root}/{a.group}"
    if not a.skip_analyze:
        o = subprocess.run([sys.executable, M.V2 + "/scripts/analyze.py", "--all", "--no-fig", "--jobs", str(a.jobs), "--logs", a.root + "/logs", "--out", out,
                            "--match", f"^{g.lower()}_", "--window", "late:450:890"], check=True, capture_output=True, text=True).stdout
        sk = [l for l in o.splitlines() if l.startswith("SKIPPED")]
        print("\n".join(sk) or "no unfinished run")
    D, w = load(a.root), WIN[g]
    cells = [c["name"] for c in M.CELLS if c["group"] == g and "base" in c["arms"]]
    L = [f"## {g}", "", "Seeds 11-20, paired. Definitions and decision rule: `docs/PHASE1_EXPERIMENT_PLAN.md`; metrics: header of `v2/scripts/analyze.py`.", ""]
    extra = ["sa_i100_x45"] if g == "SC" else []
    if g != "SF":
        for arm in ("jain", "dnh"):
            L += compare(D, [(c, f"{c}_base", f"{c}_{arm}") for c in cells + extra], w, f"{arm} vs base")
    if g == "SA":
        for arm in ("jain", "dnh"):
            L += dod(D, [(f"K={k}: INT 100 -> 50", f"sa_i100_x{k}_base", f"sa_i100_x{k}_{arm}", f"sa_i50_x{k}_base", f"sa_i50_x{k}_{arm}") for k in (30, 45, 60, 80)], w,
                     f"Hypothesis A2, {arm}: does the SDN effect on PDR improve with separated collision domains?")
    if g == "SX":
        for arm in ("jain", "dnh"):
            L += dod(D, [(f"INT {i}, K={k}: echo -> no echo", f"sa_i{i}_x{k}_base", f"sa_i{i}_x{k}_{arm}", f"sx_i{i}_x{k}_base", f"sx_i{i}_x{k}_{arm}") for i in (100, 50) for k in (45, 80)], w,
                     f"Does removing the echo change the SDN effect? {arm}")
    if g == "SB":
        L += eq_groups(D)
    if g == "SE":
        L += dead_root(D, a.root + "/logs")
        L += simple(D, [f"{c}_{x}" for c in cells for x in M.ARMS], "fail", [("mig_frac", "nodes moved to the surviving root (%)", 1), ("mig_med", "median time to move (s)", 0), ("mig_max", "last node moved (s)", 0), ("pin_deliv", "PIN delivered, whole run (%)", 1)], "Recovery")
    if g == "SF":
        for arm in ("jain", "dnh"):
            L += compare(D, [("K=1", f"sf_ref_x1_{arm}", f"sf_ctrl_x1_{arm}"), ("K=45", f"sa_i100_x45_{arm}", f"sf_ctrl_x45_{arm}")], w, f"F2, {arm}: controller silent from 450 s (arm) vs live controller (reference)")
        L += compare(D, [("K=1 jain", "sf_ref_x1_base", "sf_ref_x1_jain"), ("K=1 dnh", "sf_ref_x1_base", "sf_ref_x1_dnh")], "all", "Reference: live controller vs base at K=1")
        sc = [f"sf_ctrl_x{k}_{x}" for k in (1, 45) for x in ("jain", "dnh")]
        L += simple(D, sc, "ctrl", [("pin_at_fail", "leases alive at failure", 1), ("pin_left", "left the pinned parent after expiry", 1), ("pin_left_med", "median time from expiry to leaving (s)", 0)], "F1: lease expiry")
        L += ["Per seed (alive/left/median s): " + "; ".join(f"{s}: " + ", ".join(f"{k}={int(float(r['pin_at_fail'] or 0))}/{int(float(r['pin_left'] or 0))}/{float(r['pin_left_med']):.0f}" if r['pin_left_med'] else f"{k}={int(float(r['pin_at_fail'] or 0))}/{int(float(r['pin_left'] or 0))}/-"
              for k, r in sorted(D[(s, 'ctrl')].items())) for s in sc), ""]
    L += diag(D, [f"{c}_{x}" for c in cells for x in M.ARMS], w)
    open(out + "/report.md", "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
