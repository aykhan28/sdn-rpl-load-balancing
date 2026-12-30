import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "analyze.py")
s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, ("anchor", old[:60], s.count(old))
    s = s.replace(old, new, 1)
a = s.index("COLS = [("); b = s.index("def fmt(")
s = s[:a] + '''WCOLS = [("x1", "R1 yuk (pkt/s)", 2), ("x2", "R2 yuk (pkt/s)", 2), ("J", "Jain", 3), ("PDR", "PDR (%)", 1),
         ("delay_ms", "gecikme (ms)", 0), ("hop", "hop", 2), ("qdrop", "kuyruk kaybi", 1),
         ("ctrl_pm", "kontrol (pkt/dk)", 1), ("E_mJ", "E sicak dugum (mJ)", 0), ("P_mW", "guc (mW)", 1),
         ("txduty", "TX gorev (%)", 3), ("duty", "radyo gorev (%)", 1), ("life_d", "omur (gun)", 0)]
RCOLS = [("switches", "ebeveyn degisimi", 1), ("sdn_moves", "SDN tasima karari", 1), ("pins", "PIN komutu (kira dahil)", 1),
         ("conv_init", "denge-baslangic (s)", 0), ("conv_flip", "denge-flip (s)", 0),
         ("mig_frac", "R1'e gecen dugum (%)", 0), ("mig_max", "son gecen dugum (s)", 0), ("mig_med", "medyan gecis (s)", 0)]
COLS = WCOLS + RCOLS
KNOWN = {"s1_base", "s2_sdn", "s3_base_flip", "s3_sdn_flip", "s4_base_kill", "s4_sdn_kill"}

''' + s[b:]
rep('extra["mig_max"] = max(got) if len(got) == len(pre) and got else None',
    'extra["mig_max"] = max(got) if got else None\n        extra["mig_frac"] = 100.0 * len(got) / len(pre) if pre else None')
rep('ap.add_argument("--out", default=HOME + "/sdn-rpl/v2/results/analysis")',
    'ap.add_argument("--out", default=HOME + "/sdn-rpl/v2/results/analysis")\n    ap.add_argument("--all", action="store_true", help="etiketli/diger senaryo adlarini da dahil et")')
rep('        R = parse(f)\n        if not R["summ"]:',
    '        if not a.all and m.group(1) not in KNOWN:\n            print("DISLANDI (bilinen senaryo degil):", os.path.basename(f))\n            continue\n        R = parse(f)\n        if not R["summ"]:')
a = s.index("    # --- tablo ---"); b = s.index("    # --- grafik 1: Jain(t) ---")
s = s[:a] + '''    # --- tablo ---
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
    note = ("\\n\\nHucre: ortalama ± std (n/N: gecerli seed sayisi). '-': hesaplanamadi/yok (ornegin denge hic saglanmadi). "
            "E, omur, TX gorev: en cok forward eden 1-hop dugum. 'R1'e gecen dugum': kok arizasindan once R2'de olan dugumlerin "
            "R1'e ulasabilenlerinin orani; 'son gecen dugum' yalniz gecenler uzerinden.\\n")
    open(a.out + "/summary.md", "w").write("\\n".join(lines) + note)
    print("\\n".join(lines))
    print(f"\\nyazildi: {a.out}/per_seed.csv, summary.md")

''' + s[b:]
a = s.index("    # --- grafik 2/3/4: cubuk grafikleri ---"); b = s.index('if __name__ == "__main__":')
s = s[:a] + '''    # --- grafik 2/3/4: cubuk grafikleri ---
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

''' + s[b:]
open(p, "w").write(s)
print("analyze.py yamasi uygulandi")
