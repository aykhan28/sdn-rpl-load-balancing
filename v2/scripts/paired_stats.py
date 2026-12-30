#!/usr/bin/env python3
"""Seed-paired statistics on per_seed.csv (output of analyze.py).

For every (window, metric) of an arm against its baseline:
  exact two-sided Wilcoxon signed-rank test on the per-seed differences (never pooled over nodes),
  median difference with a percentile bootstrap 95 % CI, matched-pairs rank-biserial correlation,
  Holm correction inside a family, and Welch's t-test as an additional column.
A family is one --pair group: all metrics given with --metrics over all pairs that share the family name.

Usage: paired_stats.py --csv per_seed.csv --pair FAMILY:BASE:ARM[:WINDOW] ... --metrics PDR delay_ms J_off [--out stats.md]
"""
import argparse, csv, math, random
from collections import defaultdict
from itertools import product
from statistics import mean, median, stdev
from scipy import stats

BOOT = 10000


def wilcoxon_exact(d):
    """Exact two-sided p by enumerating the signs (valid with ties); zeros dropped. n > 20: scipy."""
    d = [x for x in d if x != 0]
    n = len(d)
    if n == 0:
        return 1.0, 0.0
    r = stats.rankdata([abs(x) for x in d])
    wp = sum(a for a, x in zip(r, d) if x > 0)
    tot = sum(r)
    rb = (2 * wp - tot) / tot
    if n > 20:
        return float(stats.wilcoxon(d).pvalue), rb
    dist = defaultdict(int)
    dist[0.0] = 1
    for a in r:
        nd = defaultdict(int)
        for k, v in dist.items():
            nd[k] += v; nd[k + a] += v
        dist = nd
    ext = sum(v for k, v in dist.items() if abs(k - tot / 2) >= abs(wp - tot / 2) - 1e-9)
    return ext / 2 ** n, rb


def boot_ci(d, seed=1):
    g = random.Random(seed)
    m = sorted(median(g.choices(d, k=len(d))) for _ in range(BOOT))
    return m[int(0.025 * BOOT)], m[int(0.975 * BOOT) - 1]


def holm(ps):
    o = sorted(range(len(ps)), key=lambda i: ps[i])
    out, run = [0.0] * len(ps), 0.0
    for k, i in enumerate(o):
        run = max(run, min(1.0, (len(ps) - k) * ps[i])); out[i] = run
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--csv", required=True); ap.add_argument("--out")
    ap.add_argument("--pair", nargs="+", default=[]);
    ap.add_argument("--dod", nargs="+", default=[], help="difference of differences FAMILY:BASE1:ARM1:BASE2:ARM2[:WINDOW] = (ARM2-BASE2)-(ARM1-BASE1)"); ap.add_argument("--metrics", nargs="+", required=True)
    a = ap.parse_args()
    D = defaultdict(dict)
    for r in csv.DictReader(open(a.csv)):
        D[(r["scenario"], r["window"])][int(r["seed"])] = r
    fam = defaultdict(list)
    for p in a.pair:
        f, b, s, *w = p.split(":")
        w = w[0] if w else "all"
        for m in a.metrics:
            def val(sc):
                return {k: float(r[m]) for k, r in D[(sc, w)].items() if r[m] not in ("", "nan")}
            x, y = val(b), val(s)
            cm = sorted(set(x) & set(y))
            if len(cm) < 3:
                print(f"SKIPPED {p} {m}: {len(cm)} paired seeds (3 required)")
                continue
            d = [y[k] - x[k] for k in cm]
            pw, rb = wilcoxon_exact(d)
            xs, ys = [x[k] for k in cm], [y[k] for k in cm]
            same = stdev(xs) == 0 and stdev(ys) == 0
            fam[f].append((b, s, w, m, xs, ys, median(d), boot_ci(d), pw, rb,
                           math.nan if same else float(stats.ttest_ind(ys, xs, equal_var=False).pvalue)))
    for p in a.dod:
        f, b1, s1, b2, s2, *w = p.split(":")
        w = w[0] if w else "all"
        for m in a.metrics:
            v = [{k: float(r[m]) for k, r in D[(sc, w)].items() if r[m] not in ("", "nan")} for sc in (b1, s1, b2, s2)]
            cm = sorted(set.intersection(*map(set, v)))
            if len(cm) < 3:
                print(f"SKIPPED {p} {m}: {len(cm)} paired seeds (3 required)")
                continue
            x, y = [v[1][k] - v[0][k] for k in cm], [v[3][k] - v[2][k] for k in cm]
            d = [q - r for q, r in zip(y, x)]
            pw, rb = wilcoxon_exact(d)
            fam[f].append((f"{s1} - {b1}", f"{s2} - {b2}", w, m, x, y, median(d), boot_ci(d), pw, rb, math.nan))
    L = []
    for f, rows in fam.items():
        h = holm([r[8] for r in rows])
        L += [f"### Family {f} ({len(rows)} tests)", "",
              "| base | arm | window | metric | n | base mean ± std | arm mean ± std | median diff [95 % CI] | rank-biserial | Wilcoxon p | Holm p | Welch p |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r, ph in zip(rows, h):
            b, s, w, m, xs, ys, md, ci, pw, rb, pt = r
            L.append(f"| {b} | {s} | {w} | {m} | {len(xs)} | {mean(xs):.4g} ± {stdev(xs):.2g} | {mean(ys):.4g} ± {stdev(ys):.2g} | "
                     f"{md:+.4g} [{ci[0]:+.4g}, {ci[1]:+.4g}] | {rb:+.2f} | {pw:.4f} | {ph:.4f} | {'-' if math.isnan(pt) else f'{pt:.4f}'} |")
        L.append("")
    txt = "\n".join(L)
    print(txt)
    if a.out:
        open(a.out, "w").write(txt + "\n")


if __name__ == "__main__":
    main()
