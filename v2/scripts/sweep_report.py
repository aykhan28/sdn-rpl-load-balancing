#!/usr/bin/env python3
"""Yuk taramasi raporu (tikanik rejim bulma).
Kullanim: python3 sweep_report.py [--logs DIR] [--glob 's1_base_x*_s*.log'] [--t0 150]
"""
import argparse, csv, glob, math, os, re
from collections import defaultdict
from statistics import mean, stdev

V2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAN = float("nan")

def tsec(s):
    m = re.match(r"(\d+):(\d+)\.(\d+)", s)
    return int(m.group(1)) * 60 + int(m.group(2)) + int(m.group(3)) / 1000.0

def kv(s):
    o = {}
    for w in s.split()[1:]:
        if "=" in w:
            k, v = w.split("=", 1)
            o[k] = int(v) if re.fullmatch(r"-?\d+", v) else v
    return o

def run(path, t0):
    tel, stat, rst, tend, summ = [], defaultdict(list), defaultdict(list), 0.0, False
    for line in open(path, errors="ignore"):
        p = line.rstrip("\n").split("\t", 2)
        if len(p) < 3 or not re.match(r"\d+:\d+\.\d+", p[0]):
            continue
        t, m = tsec(p[0]), p[2]
        tend = max(tend, t)
        if m.startswith("TEL "):
            d = kv(m); d["t"] = t; tel.append(d)
        elif m.startswith("STAT "):
            d = kv(m); d["t"] = t; stat[d["src"]].append(d)
        elif m.startswith("RSTAT "):
            d = kv(m); d["t"] = t; rst[d["root"]].append(d)
        elif m.startswith("SUMMARY "):
            summ = True
    if not summ:
        return None
    t1 = tend; T = t1 - t0
    win = [d for d in tel if t0 <= d["t"] <= t1]
    by = defaultdict(list)
    for d in tel:
        by[d["src"]].append(d["t"])
    def dl(ss, key):
        a = [s for s in ss if s["t"] >= t0]
        b = [s for s in ss if s["t"] <= t1]
        if not a or not b or b[-1]["t"] <= a[0]["t"]:
            return None
        return b[-1][key] - a[0][key], a[0]["t"], b[-1]["t"]
    off = rec = qd = ic = 0
    offr = 0.0
    npdr = []
    for n, ss in stat.items():
        r = dl([dict(t=s["t"], v=s["stx"] + s["miss"]) for s in ss], "v")
        if r:
            dv, ta, tb = r
            got = sum(1 for x in by[n] if ta < x <= tb)
            off += dv; rec += got; offr += dv / (tb - ta)
            if dv > 0:
                npdr.append(min(100.0, 100.0 * got / dv))
        r = dl(ss, "qdrop"); qd += r[0] if r else 0
        r = dl(ss, "icmp_s"); ic += r[0] if r else 0
    for ss in rst.values():
        r = dl(ss, "icmp_s"); ic += r[0] if r else 0
    dly = sorted(d["dly"] for d in win if d["dly"] >= 0)
    x = [sum(1 for d in win if d["root"] == r) / T for r in (1, 2)]
    q2 = x[0] ** 2 + x[1] ** 2
    return dict(sunulan=offr, alinan=len(win) / T,
                PDR=min(100.0, 100.0 * rec / off) if off else NAN, PDRmin=min(npdr) if npdr else NAN,
                gecikme=mean(dly) if dly else NAN, p95=dly[int(0.95 * (len(dly) - 1))] if dly else NAN,
                hop=mean(d["hop"] for d in win) if win else NAN,
                qort=mean(d["q"] for d in win) if win else NAN, qmax=max((d["q"] for d in win), default=NAN),
                kuyruk_kaybi=qd, kontrol_pm=ic / T * 60, x1=x[0], x2=x[1],
                J=(x[0] + x[1]) ** 2 / (2 * q2) if q2 > 0 else NAN)

COLS = [("sunulan", "sunulan pkt/s", 2), ("alinan", "alinan pkt/s", 2), ("PDR", "PDR %", 1), ("PDRmin", "en kotu dugum PDR %", 1),
        ("gecikme", "gecikme ms", 0), ("p95", "gecikme p95 ms", 0), ("hop", "hop", 2), ("qort", "kuyruk ort", 1),
        ("qmax", "kuyruk maks", 0), ("kuyruk_kaybi", "kuyruk kaybi", 0), ("kontrol_pm", "kontrol pkt/dk", 1),
        ("x1", "R1 pkt/s", 2), ("x2", "R2 pkt/s", 2), ("J", "Jain", 3)]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--logs", default=V2 + "/results/logs")
    ap.add_argument("--glob", default="s1_base_x*_s*.log")
    ap.add_argument("--t0", type=float, default=150.0)
    ap.add_argument("--out", default=V2 + "/results/analysis")
    a = ap.parse_args()
    groups = defaultdict(list)
    for f in sorted(glob.glob(os.path.join(a.logs, a.glob))):
        m = re.search(r"_x(\d+)_s(\d+)\.log$", f)
        if not m:
            continue
        r = run(f, a.t0)
        if r is None:
            print("ATLANDI (SUMMARY yok):", os.path.basename(f)); continue
        groups[int(m.group(1))].append(r)
    if not groups:
        raise SystemExit("log bulunamadi: " + os.path.join(a.logs, a.glob))
    os.makedirs(a.out, exist_ok=True)
    head = ["K", "n"] + [t for _, t, _ in COLS]
    rows = []
    print(" | ".join(head))
    for K in sorted(groups):
        rs, cells = groups[K], [str(K), str(len(groups[K]))]
        row = dict(K=K, n=len(rs))
        for c, _, nd in COLS:
            v = [r[c] for r in rs if not (isinstance(r[c], float) and math.isnan(r[c]))]
            m_ = mean(v) if v else NAN
            row[c] = m_
            cells.append("-" if not v else f"{m_:.{nd}f}" + (f" ± {stdev(v):.{nd}f}" if len(v) > 1 else ""))
        print(" | ".join(cells)); rows.append(row)
    with open(a.out + "/sweep.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["K", "n"] + [c for c, _, _ in COLS]); w.writeheader(); w.writerows(rows)
    print("\nyazildi:", a.out + "/sweep.csv")

if __name__ == "__main__":
    main()
