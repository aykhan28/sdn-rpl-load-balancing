#!/usr/bin/env python3
"""Odev 1 analizi: results/logs/<senaryo>_s<seed>.log -> tablo (CSV/MD) + grafikler (PNG).
Kullanim: python3 analyze.py [--logs DIR] [--out DIR]
"""
import argparse, csv, glob, math, os, re
from collections import defaultdict
from statistics import mean, median, stdev
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

V2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Enerji modeli (CC2420 + MSP430 veri sayfasi degerleri varsayimi; raporda kaynak goster)
V, I_CPU, I_TX, I_RX = 3.0, 1.8e-3, 17.4e-3, 18.8e-3     # volt, amper
BATT_J = 2500e-3 * 3600 * V                               # 2xAA ~2500 mAh @ 3 V -> joule
JOK, BIN = 0.90, 60.0                                     # denge esigi, Jain kutu genisligi (sn)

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

def parse(path):
    R = dict(tel=[], stat=defaultdict(list), rstat=defaultdict(list), ctl=[], dec=[], pin=[], ev=[], summ={}, tend=0.0)
    for line in open(path, errors="ignore"):
        p = line.rstrip("\n").split("\t", 2)
        if len(p) < 3 or not re.match(r"\d+:\d+\.\d+", p[0]):
            continue
        t, msg = tsec(p[0]), p[2]
        R["tend"] = max(R["tend"], t)
        if msg.startswith("TEL "):
            d = kv(msg); d["t"] = t; R["tel"].append(d)
        elif msg.startswith("STAT "):
            d = kv(msg); d["t"] = t; R["stat"][d["src"]].append(d)
        elif msg.startswith("RSTAT "):
            d = kv(msg); d["t"] = t; R["rstat"][d["root"]].append(d)
        elif msg.startswith("CTL "):
            d = kv(msg); d["t"] = t; R["ctl"].append(d)
        elif msg.startswith("DEC "):
            R["dec"].append(t)
        elif msg.startswith("TX ") and "cmd=PIN" in msg:
            R["pin"].append(t)
        elif msg.startswith("EVENT "):
            R["ev"].append((t, msg.split()[1]))
        elif msg.startswith("SUMMARY "):
            R["summ"] = kv(msg)
    R["by_src"] = defaultdict(list)
    for d in R["tel"]:
        R["by_src"][d["src"]].append(d)
    return R

def jain(a, b):
    q = a * a + b * b
    return (a + b) ** 2 / (2 * q) if q > 0 else float("nan")

def ev_time(R, name):
    for t, n in R["ev"]:
        if n == name:
            return t
    return None

def windows(scen, R):
    dur = R["tend"]
    if scen.startswith("s3"):
        f = ev_time(R, "flip") or 600
        return [("pre", 150, f), ("post", f + 90, dur)]
    if scen.startswith("s4"):
        k = ev_time(R, "kill") or 400
        return [("pre", 150, k), ("post", k + 120, dur)]
    return [("all", 150, dur)]

def jain_bins(R, t_start, t_end):
    out, t = [], t_start
    while t + BIN <= t_end + 1e-9:
        c = [0, 0]
        for d in R["tel"]:
            if t <= d["t"] < t + BIN and d["root"] in (1, 2):
                c[d["root"] - 1] += 1
        out.append((t, jain(c[0], c[1])))
        t += BIN
    return out

def conv_time(R, t_ev, t_end, need_drop=True):
    """t_ev'den sonra (need_drop ise once J<JOK olup) ardisik 2 kutu J>=JOK olana kadar gecen sure (s)."""
    jb = [(t, j) for t, j in jain_bins(R, t_ev, t_end) if not math.isnan(j)]
    i = 0 if not need_drop else next((k for k, (_, j) in enumerate(jb) if j < JOK), None)
    if i is None:
        return 0.0 if jb else None
    for k in range(i, len(jb) - 1):
        if jb[k][1] >= JOK and jb[k + 1][1] >= JOK:
            return jb[k][0] + BIN - t_ev
    return None

def delta(ss, key, t0, t1):
    a = [s for s in ss if s["t"] >= t0]
    b = [s for s in ss if s["t"] <= t1]
    if not a or not b or b[-1]["t"] <= a[0]["t"]:
        return None
    return b[-1][key] - a[0][key], a[0]["t"], b[-1]["t"]

def window_metrics(R, t0, t1):
    M = {}
    T = t1 - t0
    tel = [d for d in R["tel"] if t0 <= d["t"] <= t1]
    x = [sum(1 for d in tel if d["root"] == r) / T for r in (1, 2)]
    M.update(x1=x[0], x2=x[1], J=jain(x[0], x[1]))
    # PDR: alinan / sunulan (stx + miss)
    off = rec = 0
    for n, ss in R["stat"].items():
        pts = [dict(t=s["t"], v=s["stx"] + s["miss"]) for s in ss]
        r = delta(pts, "v", t0, t1)
        if r:
            dv, ta, tb = r
            off += dv
            rec += sum(1 for d in R["by_src"][n] if ta < d["t"] <= tb)
    M["PDR"] = min(100.0, 100.0 * rec / off) if off > 0 else float("nan")
    ok = [d["dly"] for d in tel if d["dly"] >= 0]
    M["delay_ms"] = mean(ok) if ok else float("nan")
    M["hop"] = mean(d["hop"] for d in tel) if tel else float("nan")
    # kuyruk tasmasi + kontrol yuku
    qd = ic = 0
    for n, ss in R["stat"].items():
        r = delta(ss, "qdrop", t0, t1)
        qd += r[0] if r else 0
        r = delta(ss, "icmp_s", t0, t1)
        ic += r[0] if r else 0
    for r_, ss in R["rstat"].items():
        r = delta(ss, "icmp_s", t0, t1)
        ic += r[0] if r else 0
    pins = sum(1 for t in R["pin"] if t0 <= t <= t1)
    M.update(qdrop=qd, icmp_pm=ic / T * 60, sdn_pm=pins / T * 60, ctrl_pm=(ic + pins) / T * 60)
    # en cok yuklenen 1-hop dugum: enerji
    best, bf = None, -1
    for n, ds in R["by_src"].items():
        h = [d["hop"] for d in ds if t0 <= d["t"] <= t1]
        if h and median(h) == 1 and n in R["stat"]:
            r = delta(R["stat"][n], "fwd", t0, t1)
            if r and r[0] > bf:
                best, bf = n, r[0]
    if best is not None:
        ss = R["stat"][best]
        dc, ta, tb = delta(ss, "cpu", t0, t1)
        dt, _, _ = delta(ss, "etx", t0, t1)
        dr, _, _ = delta(ss, "erx", t0, t1)
        es = ss[-1]["es"]
        W = tb - ta
        tcpu, ttx, trx = dc / es, dt / es, dr / es
        E = V * (I_CPU * tcpu + I_TX * ttx + I_RX * trx)
        M.update(hot=best, E_mJ=E * 1000, P_mW=E / W * 1000, duty=100 * (ttx + trx) / W, txduty=100 * ttx / W,
                 life_d=BATT_J / (E / W) / 86400)
    else:
        M.update(hot=float("nan"), E_mJ=float("nan"), P_mW=float("nan"), duty=float("nan"), txduty=float("nan"), life_d=float("nan"))
    return M

def run_metrics(scen, R):
    out = {}
    sw = 0
    for n, ds in R["by_src"].items():
        seq = [(d["dag"], d["par"]) for d in ds]
        sw += sum(1 for a, b in zip(seq, seq[1:]) if a != b)
    extra = dict(switches=sw, sdn_moves=len(R["dec"]), pins=len(R["pin"]),
                 conv_init=conv_time(R, 150, ev_time(R, "flip") or ev_time(R, "kill") or R["tend"], need_drop=False))
    f = ev_time(R, "flip")
    extra["conv_flip"] = conv_time(R, f, R["tend"]) if f else None
    k = ev_time(R, "kill")
    if k:
        pre = {}
        for n, ds in R["by_src"].items():
            p = [d for d in ds if d["t"] < k]
            if p and p[-1]["root"] == 2:
                pre[n] = True
        tm = []
        for n in pre:
            first = next((d["t"] for d in R["by_src"][n] if d["t"] > k and d["root"] == 1), None)
            tm.append(first - k if first is not None else None)
        got = [v for v in tm if v is not None]
        extra["mig_n"] = len(got)
        extra["mig_all"] = len(pre)
        extra["mig_max"] = max(got) if got else None
        extra["mig_frac"] = 100.0 * len(got) / len(pre) if pre else None
        extra["mig_med"] = median(got) if got else None
        extra["fail_detect"] = R["summ"].get("fail_detect") if R["summ"].get("fail_detect", -1) != -1 else None
    for lab, t0, t1 in windows(scen, R):
        out[lab] = dict(window_metrics(R, t0, t1), **extra)
    return out

def agg(vals):
    v = [x for x in vals if x is not None and not (isinstance(x, float) and math.isnan(x))]
    if not v:
        return None, None, 0
    return mean(v), (stdev(v) if len(v) > 1 else 0.0), len(v)

WCOLS = [("x1", "R1 yuk (pkt/s)", 2), ("x2", "R2 yuk (pkt/s)", 2), ("J", "Jain", 3), ("PDR", "PDR (%)", 1),
         ("delay_ms", "gecikme (ms)", 0), ("hop", "hop", 2), ("qdrop", "kuyruk kaybi", 1),
         ("ctrl_pm", "kontrol (pkt/dk)", 1), ("E_mJ", "E sicak dugum (mJ)", 0), ("P_mW", "guc (mW)", 1),
         ("txduty", "TX gorev (%)", 3), ("duty", "radyo gorev (%)", 1), ("life_d", "omur (gun)", 0)]
RCOLS = [("switches", "ebeveyn degisimi", 1), ("sdn_moves", "SDN tasima karari", 1), ("pins", "PIN komutu (kira dahil)", 1),
         ("conv_init", "denge-baslangic (s)", 0), ("conv_flip", "denge-flip (s)", 0),
         ("mig_frac", "R1'e gecen dugum (%)", 0), ("mig_max", "son gecen dugum (s)", 0), ("mig_med", "medyan gecis (s)", 0)]
COLS = WCOLS + RCOLS
KNOWN = {"s1_base", "s2_sdn", "s3_base_flip", "s3_sdn_flip", "s4_base_kill", "s4_sdn_kill"}

def fmt(m, s, n, nd, N):
    if m is None:
        return "-"
    base = f"{m:.{nd}f}" + (f" ± {s:.{nd}f}" if N > 1 else "")
    return base + (f" ({n}/{N})" if n < N else "")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--logs", default=V2 + "/results/logs")
    ap.add_argument("--out", default=V2 + "/results/analysis")
    ap.add_argument("--all", action="store_true", help="etiketli/diger senaryo adlarini da dahil et")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    runs = defaultdict(dict)
    for f in sorted(glob.glob(a.logs + "/s[1-4]_*_s[0-9]*.log")):
        m = re.match(r"(.+)_s(\d+)\.log$", os.path.basename(f))
        if not a.all and m.group(1) not in KNOWN:
            print("DISLANDI (bilinen senaryo degil):", os.path.basename(f))
            continue
        R = parse(f)
        if not R["summ"]:
            print("ATLANDI (SUMMARY yok, kosu bitmemis):", os.path.basename(f))
            continue
        runs[m.group(1)][int(m.group(2))] = (R, run_metrics(m.group(1), R))
    if not runs:
        raise SystemExit("log bulunamadi: " + a.logs)

    # --- tablo ---
    ORDER = {"all": 0, "pre": 1, "post": 2}
    rows, table, rtable = [], {}, {}
    for scen in sorted(runs):
        labs = sorted({l for s_ in runs[scen].values() for l in s_[1]}, key=lambda l: ORDER.get(l, 9))
        for lab in labs:
            per = {s_: runs[scen][s_][1][lab] for s_ in sorted(runs[scen]) if lab in runs[scen][s_][1]}
            table[f"{scen}:{lab}"] = {c: agg([per[s_].get(c) for s_ in per]) for c, _, _ in WCOLS}
            if scen not in rtable:
                rtable[scen] = {c: agg([per[s_].get(c) for s_ in per]) for c, _, _ in RCOLS}
            for s_ in per:
                rows.append(dict(scenario=scen, window=lab, seed=s_, **{c: per[s_].get(c) for c, _, _ in COLS}))
    with open(a.out + "/per_seed.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["scenario", "window", "seed"] + [c for c, _, _ in COLS])
        w.writeheader(); w.writerows(rows)
    N = max(len(v) for v in runs.values())
    def md(cols, tab, first):
        L = [f"| {first} | " + " | ".join(t for _, t, _ in cols) + " |", "|" + "---|" * (len(cols) + 1)]
        for key, d in tab.items():
            L.append(f"| {key} | " + " | ".join(fmt(*d[c], nd, N) for c, _, nd in cols) + " |")
        return L
    lines = md(WCOLS, table, "senaryo:pencere") + [""] + md(RCOLS, rtable, "senaryo (kosu duzeyi)")
    note = ("\n\nHucre: ortalama ± std (n/N: gecerli seed sayisi). '-': hesaplanamadi/yok (ornegin denge hic saglanmadi). "
            "E, omur, TX gorev: en cok forward eden 1-hop dugum. 'R1'e gecen dugum': kok arizasindan once R2'de olan dugumlerin "
            "R1'e ulasabilenlerinin orani; 'son gecen dugum' yalniz gecenler uzerinden.\n")
    open(a.out + "/summary.md", "w").write("\n".join(lines) + note)
    print("\n".join(lines))
    print(f"\nyazildi: {a.out}/per_seed.csv, summary.md")

    # --- grafik 1: Jain(t) ---
    groups = [("Statik 3x dengesizlik", ["s1_base", "s2_sdn"], None), ("Yuk tersine (600. sn)", ["s3_base_flip", "s3_sdn_flip"], "flip"),
              ("R2 kok ariza", ["s4_base_kill", "s4_sdn_kill"], "kill")]
    fig, axs = plt.subplots(1, 3, figsize=(16, 4), sharey=True)
    for ax, (title, names, evn) in zip(axs, groups):
        for nm in names:
            if nm not in runs:
                continue
            series = []
            for s, (R, _) in runs[nm].items():
                series.append([j for _, j in jain_bins(R, 0, R["tend"])])
            L = min(len(x) for x in series)
            xs = [BIN * (i + 1) / 60 for i in range(L)]
            mu = [mean(x[i] for x in series if not math.isnan(x[i])) if any(not math.isnan(x[i]) for x in series) else float("nan") for i in range(L)]
            sd = [stdev([x[i] for x in series if not math.isnan(x[i])]) if len([x[i] for x in series if not math.isnan(x[i])]) > 1 else 0 for i in range(L)]
            ax.plot(xs, mu, label=nm)
            ax.fill_between(xs, [m - s_ for m, s_ in zip(mu, sd)], [min(1.0, m + s_) for m, s_ in zip(mu, sd)], alpha=0.2)
        if evn:
            t = next((ev_time(runs[n][min(runs[n])][0], evn) for n in names if n in runs), None)
            if t:
                ax.axvline(t / 60, color="k", ls=":", label=evn)
        ax.axhline(JOK, color="gray", ls="--", lw=0.8)
        ax.set_title(title); ax.set_xlabel("zaman (dk)"); ax.grid(alpha=0.3); ax.legend(fontsize=8)
    axs[0].set_ylabel("Jain adalet indeksi"); axs[0].set_ylim(0.45, 1.02)
    fig.tight_layout(); fig.savefig(a.out + "/fig_jain_time.png", dpi=150); plt.close(fig)

    # --- grafik 2/3/4: cubuk grafikleri ---
    def bars(cols, tab, fname, ncols):
        keys = list(tab)
        n = len(cols); nr = math.ceil(n / ncols)
        fig, axs = plt.subplots(nr, ncols, figsize=(5 * ncols, 3.4 * nr))
        axs = axs.flatten() if n > 1 else [axs]
        for ax, (c, title, _) in zip(axs, cols):
            ms = [tab[k][c][0] if tab[k][c][0] is not None else 0 for k in keys]
            ss = [tab[k][c][1] or 0 for k in keys]
            ax.bar(range(len(keys)), ms, yerr=ss, capsize=3, color="#4c78a8")
            ax.set_ylim(bottom=0)
            ax.set_xticks(range(len(keys))); ax.set_xticklabels(keys, rotation=70, ha="right", fontsize=7)
            ax.set_title(title, fontsize=10); ax.grid(axis="y", alpha=0.3)
        for ax in axs[n:]:
            ax.axis("off")
        fig.tight_layout(); fig.savefig(a.out + "/" + fname, dpi=150); plt.close(fig)
    cw = {c: (c, t, nd) for c, t, nd in WCOLS}
    cr = {c: (c, t, nd) for c, t, nd in RCOLS}
    bars([cw[c] for c in ("x1", "x2", "J")], table, "fig_root_load.png", 3)
    bars([cw[c] for c in ("PDR", "delay_ms", "hop", "qdrop", "ctrl_pm", "txduty", "life_d")], table, "fig_metrics.png", 4)
    bars([cr[c] for c in ("conv_init", "conv_flip", "mig_frac", "mig_max", "switches", "pins")], rtable, "fig_convergence.png", 3)
    print("grafikler: fig_jain_time.png, fig_root_load.png, fig_metrics.png, fig_convergence.png")

if __name__ == "__main__":
    main()
