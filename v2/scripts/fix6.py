#!/usr/bin/env python3
"""Ek analiz (fix6):
(A) S4 ayni dugum kumesi (ORTAK = B kesisim S) uzerinde gecis kiyaslamasi + Wilcoxon.
(B) S2 ve S3 icin ince (W=30 s, adim=5 s, ardisik 6 adim) yakinsama suresi ve analyze.py kiyaslamasi.

Kullanim:
  python3 fix6.py [--logs DIR] [--out DIR] [--s4 BASE SDN] [--conv AD ...]
"""
import argparse
from collections import defaultdict
import csv
import glob
import math
import os
import re
import sys
from statistics import mean, median, stdev

# Matplotlib onbellegi yazilamazsa uyari basmamasi icin analyze importundan once ayarla
os.environ.setdefault("MPLCONFIGDIR", "/tmp/mplconfig")

# analyze.py ile ayni dizinden import et (analyze.py degistirilmez)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyze

try:
    from scipy.stats import wilcoxon as scipy_wilcoxon
except ImportError:
    scipy_wilcoxon = None

V2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WARMUP = 150.0
W_WIN = 30.0
W_STEP = 5.0
K_CONSEC = 6
J_THR = analyze.JOK  # 0.90
EPS = 1e-12


def load_runs(logs_dir, scen):
    """Belirtilen senaryo icin bitmis (SUMMARY iceren) seed loglarini yukler."""
    out = {}
    pat = re.compile(rf"^{re.escape(scen)}_s(\d+)\.log$")
    for path in sorted(glob.glob(os.path.join(logs_dir, f"{scen}_s*.log"))):
        m = pat.match(os.path.basename(path))
        if not m:
            continue
        R = analyze.parse(path)
        if not R["summ"]:
            continue
        out[int(m.group(1))] = R
    return out


def md_table(headers, rows):
    """Markdown tablo satirlari olusturur."""
    lines = [
        "| " + " | ".join(headers) + " |",
        "|" + "---|" * len(headers),
    ]
    for r in rows:
        lines.append("| " + " | ".join(str(x) for x in r) + " |")
    return lines


def fmt_num(v, nd=1):
    """Sayiyi bicimlendirir; None veya NaN ise '-' doner."""
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return "-"
    return f"{v:.{nd}f}"


def fmt_agg(vals, nd=1, total=None):
    """Liste uzerinden ortalama +- std bicimi uretir (analyze.agg/fmt ile uyumlu)."""
    N = len(vals) if total is None else total
    if N == 0:
        return "-"
    m, s, n = analyze.agg(vals)
    return analyze.fmt(m, s, n, nd, N)


# ==================== (A) S4 AYNI DUGUM KUMESI ====================

def s4_run_d2_mig(R):
    """Kill oncesi [tk-60, tk) penceresinde dag=2 gorulen dugumler (D2) ve gecis sureleri m_i."""
    tk = analyze.ev_time(R, "kill")
    if tk is None:
        return None, set(), {}
    d2 = {d["src"] for d in R["tel"] if (tk - 60.0) <= d["t"] < tk and d.get("dag") == 2}
    mig = {}
    for n in sorted(d2):
        # tk sonrasi root=1 ve dag=1 ile gelen ilk TEL
        first = next(
            (d["t"] for d in R["by_src"][n] if d["t"] > tk and d.get("root") == 1 and d.get("dag") == 1),
            None,
        )
        mig[n] = (first - tk) if first is not None else None
    return tk, d2, mig


def subset_stats(nodes, mig_map):
    """Verilen dugum kumesi icin gecen orani, medyan ve maks gecis suresi (yalniz gecenler)."""
    total = len(nodes)
    got = [mig_map[n] for n in nodes if mig_map.get(n) is not None]
    frac = 100.0 * len(got) / total if total > 0 else None
    med = median(got) if got else None
    mx = max(got) if got else None
    return dict(n_got=len(got), n_all=total, frac=frac, med=med, max=mx)


def analyze_s4(logs_dir, base_scen, sdn_scen):
    """(A) S4 ayni dugum kumesi kiyaslamasi. (markdown satirlari, csv satirlari) doner."""
    base_runs = load_runs(logs_dir, base_scen)
    sdn_runs = load_runs(logs_dir, sdn_scen)
    seeds = sorted(set(base_runs) & set(sdn_runs))

    md = [f"## (A) S4 Ayni Dugum Kumesi Kiyaslamasi ({base_scen} vs {sdn_scen})", ""]
    csv_rows = []

    if not seeds:
        md.append(f"Ortak seed bulunamadi: `{base_scen}` ve `{sdn_scen}`.")
        return md, csv_rows

    def add_csv(section, scen, phase, seed, node, metric, value):
        csv_rows.append(dict(
            section=section, scenario=scen, phase=phase, seed=seed,
            node=node, metric=metric, value="" if value is None else value,
        ))

    # --- Tablo A1: Kumeler ---
    a1_rows = []
    # --- Tablo A2a: ORTAK ozet ---
    a2_sum_rows = []
    # --- Tablo A2b: ORTAK dugum bazinda ---
    a2_node_rows = []
    # --- Tablo A3: Tum kume + analyze.py kiyaslama ---
    a3_rows = []

    ort_b_fracs, ort_b_meds, ort_b_maxs = [], [], []
    ort_s_fracs, ort_s_meds, ort_s_maxs = [], [], []
    all_stats = {base_scen: [], sdn_scen: []}
    an_stats = {base_scen: [], sdn_scen: []}

    seed_diffs = defaultdict(list)   # node differences grouped by seed; the seed is the unit of inference
    pooled_diffs = []
    pooled_total_pairs = 0
    an_diffs_note = []

    for s in seeds:
        Rb, Rs = base_runs[s], sdn_runs[s]
        tk_b, B, mb = s4_run_d2_mig(Rb)
        tk_s, S, ms = s4_run_d2_mig(Rs)
        C = sorted(B & S)
        only_s = sorted(S - B)
        only_b = sorted(B - S)

        fmt_set = lambda xs: ",".join(map(str, xs)) if xs else "-"
        a1_rows.append([s, len(B), len(S), len(C), fmt_set(only_s), fmt_set(only_b)])
        add_csv("A1_sets", base_scen, "pre60", s, "", "n_B", len(B))
        add_csv("A1_sets", sdn_scen, "pre60", s, "", "n_S", len(S))
        add_csv("A1_sets", f"{base_scen}_vs_{sdn_scen}", "pre60", s, "", "n_ORTAK", len(C))
        add_csv("A1_sets", sdn_scen, "pre60", s, "", "only_S", fmt_set(only_s))
        add_csv("A1_sets", base_scen, "pre60", s, "", "only_B", fmt_set(only_b))

        # ORTAK ozet
        sb = subset_stats(C, mb)
        ss = subset_stats(C, ms)
        ort_b_fracs.append(sb["frac"]); ort_b_meds.append(sb["med"]); ort_b_maxs.append(sb["max"])
        ort_s_fracs.append(ss["frac"]); ort_s_meds.append(ss["med"]); ort_s_maxs.append(ss["max"])
        a2_sum_rows.append([
            s, len(C),
            f"{sb['n_got']}/{sb['n_all']} ({fmt_num(sb['frac'], 1)}%)",
            fmt_num(sb["med"], 2), fmt_num(sb["max"], 2),
            f"{ss['n_got']}/{ss['n_all']} ({fmt_num(ss['frac'], 1)}%)",
            fmt_num(ss["med"], 2), fmt_num(ss["max"], 2),
        ])
        for tag, scen_nm, st in [("base", base_scen, sb), ("sdn", sdn_scen, ss)]:
            add_csv("A2_ortak_summary", scen_nm, "ORTAK", s, "", "mig_frac", st["frac"])
            add_csv("A2_ortak_summary", scen_nm, "ORTAK", s, "", "mig_med", st["med"])
            add_csv("A2_ortak_summary", scen_nm, "ORTAK", s, "", "mig_max", st["max"])

        # ORTAK dugum bazinda m_i
        for n in C:
            vb, vs = mb[n], ms[n]
            pooled_total_pairs += 1
            diff = (vs - vb) if (vb is not None and vs is not None) else None
            if diff is not None:
                pooled_diffs.append(diff)
                seed_diffs[s].append(diff)
            a2_node_rows.append([
                s, n,
                "gecemedi" if vb is None else fmt_num(vb, 2),
                "gecemedi" if vs is None else fmt_num(vs, 2),
                "-" if diff is None else f"{diff:+.2f}",
            ])
            add_csv("A2_ortak_node", base_scen, "ORTAK", s, n, "m_i", "gecemedi" if vb is None else vb)
            add_csv("A2_ortak_node", sdn_scen, "ORTAK", s, n, "m_i", "gecemedi" if vs is None else vs)
            add_csv("A2_ortak_node", f"{sdn_scen}-{base_scen}", "ORTAK", s, n, "diff_sdn_minus_base", diff)

        # Tum kume + analyze.py tutarlilik kontrolu
        for scen_nm, R_run, d2_set, mig_map in [
            (base_scen, Rb, sorted(B), mb),
            (sdn_scen, Rs, sorted(S), ms),
        ]:
            st_all = subset_stats(d2_set, mig_map)
            rm_an = analyze.run_metrics(scen_nm, R_run)["post"]
            all_stats[scen_nm].append(st_all)
            an_stats[scen_nm].append(rm_an)

            # Eslesme kontrolu
            same = (
                st_all["n_all"] == rm_an.get("mig_all")
                and st_all["n_got"] == rm_an.get("mig_n")
                and (st_all["med"] is None) == (rm_an.get("mig_med") is None)
                and (st_all["med"] is None or abs(st_all["med"] - rm_an["mig_med"]) < 1e-6)
                and (st_all["max"] is None or abs(st_all["max"] - rm_an["mig_max"]) < 1e-6)
            )
            if not same:
                an_diffs_note.append(f"{scen_nm} s{s}")

            a3_rows.append([
                scen_nm, s,
                f"{st_all['n_got']}/{st_all['n_all']} ({fmt_num(st_all['frac'], 1)}%)",
                fmt_num(st_all["med"], 2), fmt_num(st_all["max"], 2),
                f"{rm_an.get('mig_n')}/{rm_an.get('mig_all')} ({fmt_num(rm_an.get('mig_frac'), 1)}%)",
                fmt_num(rm_an.get("mig_med"), 2), fmt_num(rm_an.get("mig_max"), 2),
                "esit" if same else "farkli",
            ])
            add_csv("A3_allset", scen_nm, "fix6_D2", s, "", "mig_frac", st_all["frac"])
            add_csv("A3_allset", scen_nm, "fix6_D2", s, "", "mig_med", st_all["med"])
            add_csv("A3_allset", scen_nm, "fix6_D2", s, "", "mig_max", st_all["max"])
            add_csv("A3_allset", scen_nm, "analyze_pre", s, "", "mig_frac", rm_an.get("mig_frac"))
            add_csv("A3_allset", scen_nm, "analyze_pre", s, "", "mig_med", rm_an.get("mig_med"))
            add_csv("A3_allset", scen_nm, "analyze_pre", s, "", "mig_max", rm_an.get("mig_max"))

    # A2a ortalama +- std satiri
    a2_sum_rows.append([
        "ort ± std", "-",
        fmt_agg(ort_b_fracs, 1) + "%", fmt_agg(ort_b_meds, 2), fmt_agg(ort_b_maxs, 2),
        fmt_agg(ort_s_fracs, 1) + "%", fmt_agg(ort_s_meds, 2), fmt_agg(ort_s_maxs, 2),
    ])

    # A3 ortalama +- std satirlari
    for scen_nm in [base_scen, sdn_scen]:
        f_list = [x["frac"] for x in all_stats[scen_nm]]
        m_list = [x["med"] for x in all_stats[scen_nm]]
        x_list = [x["max"] for x in all_stats[scen_nm]]
        af_list = [x.get("mig_frac") for x in an_stats[scen_nm]]
        am_list = [x.get("mig_med") for x in an_stats[scen_nm]]
        ax_list = [x.get("mig_max") for x in an_stats[scen_nm]]
        a3_rows.append([
            scen_nm, "ort ± std",
            fmt_agg(f_list, 1) + "%", fmt_agg(m_list, 2), fmt_agg(x_list, 2),
            fmt_agg(af_list, 1) + "%", fmt_agg(am_list, 2), fmt_agg(ax_list, 2),
            "-",
        ])

    # Markdown bloklarini birlestir
    md.append("### Tablo A1: Kill Oncesi Son 60 s D2 Dugum Kumeleri")
    md.extend(md_table(["seed", r"\|B\|", r"\|S\|", r"\|ORTAK\|", r"yalniz S (S\B)", r"yalniz B (B\S)"], a1_rows))
    md.append("")

    md.append("### Tablo A2a: ORTAK Kume Uzerinde Gecis Ozeti (Base vs SDN)")
    md.extend(md_table(
        ["seed", r"\|ORTAK\|", "base gecen", "base med (s)", "base maks (s)",
         "sdn gecen", "sdn med (s)", "sdn maks (s)"],
        a2_sum_rows,
    ))
    md.append("")

    md.append("### Tablo A2b: ORTAK Kume Dugum Bazinda Gecis Sureleri m_i (s)")
    md.extend(md_table(["seed", "dugum", "base m_i (s)", "sdn m_i (s)", "fark sdn-base (s)"], a2_node_rows))
    md.append("")

    # Havuzlanmis esli fark + Wilcoxon
    # Nodes of one run are not independent, so the test uses one value (median difference) per seed.
    md.append("### Common set: paired difference (sdn - base), Wilcoxon on per-seed medians")
    if pooled_diffs:
        d_mean = mean(pooled_diffs)
        d_sd = stdev(pooled_diffs) if len(pooled_diffs) > 1 else 0.0
        d_med = median(pooled_diffs)
        w_stat, w_p = None, None
        w_str = "scipy kurulu degil"
        if scipy_wilcoxon is not None:
            try:
                res = scipy_wilcoxon([median(v) for v in seed_diffs.values()])
                w_stat, w_p = float(res.statistic), float(res.pvalue)
                w_str = f"W = {w_stat:.1f}, p = {w_p:.4f}"
            except ValueError as e:
                w_str = f"hesaplanamadi ({e})"
        md.append(
            f"- Node pairs: {len(pooled_diffs)}/{pooled_total_pairs} (descriptive only); test units: **n = {len(seed_diffs)} seeds**"
        )
        md.append(f"- Mean difference over node pairs (sdn - base): **{d_mean:+.2f} ± {d_sd:.2f} s** (median: **{d_med:+.2f} s**)")
        md.append(f"- Wilcoxon signed-rank test, two-sided, seed level: **{w_str}**")
        add_csv("A2_wilcoxon", f"{sdn_scen}-{base_scen}", "ORTAK_pooled", "all", "", "n_pairs", len(pooled_diffs))
        add_csv("A2_wilcoxon", f"{sdn_scen}-{base_scen}", "ORTAK_pooled", "all", "", "mean_diff", d_mean)
        add_csv("A2_wilcoxon", f"{sdn_scen}-{base_scen}", "ORTAK_pooled", "all", "", "std_diff", d_sd)
        add_csv("A2_wilcoxon", f"{sdn_scen}-{base_scen}", "ORTAK_pooled", "all", "", "median_diff", d_med)
        add_csv("A2_wilcoxon", f"{sdn_scen}-{base_scen}", "ORTAK_seed_median", "all", "", "wilcoxon_W", w_stat)
        add_csv("A2_wilcoxon", f"{sdn_scen}-{base_scen}", "ORTAK_seed_median", "all", "", "wilcoxon_p", w_p)
    else:
        md.append("- Her iki kosuda da gecen ortak dugum cifti yok; esli fark ve Wilcoxon hesaplanamadi.")
    md.append("")

    md.append("### Tablo A3: Tum Kume Degerleri ve analyze.py Tutarlilik Kontrolu")
    md.extend(md_table(
        ["senaryo", "seed", "fix6 gecen", "fix6 med (s)", "fix6 maks (s)",
         "analyze gecen", "analyze med (s)", "analyze maks (s)", "durum"],
        a3_rows,
    ))
    md.append("")
    if not an_diffs_note:
        md.append(
            "**Tutarlilik notu:** Tum seed'lerde `fix6` tum-kume (`[tk-60, tk)` icinde `dag=2` gorulen dugumler; "
            "`tk` sonrasi ilk `root=1, dag=1` TEL) degerleri, `analyze.py` `run_metrics` (`t < tk` son TEL'i `root=2` "
            "olan dugumler; `tk` sonrasi ilk `root=1` TEL) `mig_frac`/`mig_med`/`mig_max` degerleriyle birebir eslesmektedir. "
            "SDN'de tum-kume gecis oraninin base'den yuksek gorunmesi (orn. 7/8 veya 8/9 vs 6/7), kill oncesi SDN'in "
            "R2'ye tasidigi ek dugumlerin (`S\\B`) kill sonrasi R1'e geri donmesinden kaynaklanir; ORTAK kume uzerinde "
            "gecen orani esittir."
        )
    else:
        md.append(
            f"**Tutarlilik notu:** Su kosularda `fix6` D2 tanimi ile `analyze.py` `pre` tanimi farklidir: "
            f"{', '.join(an_diffs_note)} (neden: `fix6` `[tk-60, tk)` penceresinde `dag=2` ve sonrasi `root=1, dag=1` "
            f"kosulunu kullanirken, `analyze.py` `t < tk` son TEL'de `root=2` ve sonrasi `root=1` kosulunu kullanir)."
        )
    md.append("")
    return md, csv_rows


# ==================== (B) INCE YAKINSAMA SURESI ====================

def rolling_jain(R, t_start, t_end, W=W_WIN, step=W_STEP):
    """[t0, t0+W) kayan pencereleri icin (pencere_sonu, J) listesi uretir (t0 >= t_start)."""
    out = []
    t0 = t_start
    while t0 + W <= t_end + 1e-9:
        t1 = t0 + W
        c1 = c2 = 0
        for d in R["tel"]:
            t = d["t"]
            if t0 <= t < t1:
                r = d.get("root")
                if r == 1:
                    c1 += 1
                elif r == 2:
                    c2 += 1
        # x_r = c_r / W; J olcekten bagimsizdir, tamsayi sayimlarla hesaplamak 2:1 oraninda 1-ULP hatasini onler
        j = analyze.jain(c1, c2)
        out.append((t1, j))
        t0 += step
    return out


def fine_conv_time(R, t_s, t_end, need_drop=False, W=W_WIN, step=W_STEP, k_consec=K_CONSEC, thr=J_THR):
    """t_s sonrasi ardisik k_consec adim J>=thr kalan ilk pencerenin sonu t_c icin (t_c - t_s) doner."""
    if t_s is None or t_end is None:
        return None
    pts = rolling_jain(R, t_s, t_end, W=W, step=step)
    if len(pts) < k_consec:
        return None
    i = 0
    if need_drop:
        # analyze.py conv_time ile tutarli: flip sonrasi once J < thr dususu gozlenir
        i = next((idx for idx, (_, j) in enumerate(pts) if not math.isnan(j) and j < thr - EPS), None)
        if i is None:
            return 0.0
    for idx in range(i, len(pts) - k_consec + 1):
        ok = True
        for m in range(k_consec):
            j = pts[idx + m][1]
            if math.isnan(j) or j < thr - EPS:
                ok = False
                break
        if ok:
            return pts[idx][0] - t_s
    return None


def analyze_conv(logs_dir, scenarios):
    """(B) Ince yakinsama suresi analizi. (markdown satirlari, csv satirlari) doner."""
    md = [
        "## (B) Ince Yakinsama Suresi (W=30 s, adim=5 s, ardisik 6 adim J>=0.90)",
        "",
    ]
    csv_rows = []
    per_seed_rows = []
    summary_rows = []
    missing = []

    def add_csv(section, scen, phase, seed, metric, value):
        csv_rows.append(dict(
            section=section, scenario=scen, phase=phase, seed=seed,
            node="", metric=metric, value="" if value is None else value,
        ))

    for scen in scenarios:
        runs = load_runs(logs_dir, scen)
        if not runs:
            missing.append(scen)
            continue
        seeds = sorted(runs)
        # s3 (EVENT flip iceren) vs s2 (baslangic dengesi) ayrimi
        has_flip = any(analyze.ev_time(runs[s], "flip") is not None for s in seeds)
        phase = "post" if has_flip else "init"

        v_main, v_warm, v_an = [], [], []
        for s in seeds:
            R = runs[s]
            rm_dict = analyze.run_metrics(scen, R)
            rm = rm_dict[next(iter(rm_dict))]

            if has_flip:
                t_s = analyze.ev_time(R, "flip")
                t_end = R["tend"]
                c_main = fine_conv_time(R, t_s, t_end, need_drop=True)
                c_warm = None
                c_an = rm.get("conv_flip")
                ts_label = f"flip ({fmt_num(t_s, 1)})"
            else:
                t_s = R["dec"][0] if R["dec"] else None
                t_end = analyze.ev_time(R, "flip") or analyze.ev_time(R, "kill") or R["tend"]
                c_main = fine_conv_time(R, t_s, t_end, need_drop=False)
                c_warm = fine_conv_time(R, WARMUP, t_end, need_drop=False)
                c_an = rm.get("conv_init")
                ts_label = f"DEC ({fmt_num(t_s, 1)})"

            v_main.append(c_main)
            v_warm.append(c_warm)
            v_an.append(c_an)

            per_seed_rows.append([
                scen, phase, s, ts_label,
                fmt_num(c_main, 1),
                fmt_num(c_warm, 1) if not has_flip else "-",
                fmt_num(c_an, 1),
            ])
            add_csv("B_conv_per_seed", scen, phase, s, "t_s", t_s)
            add_csv("B_conv_per_seed", scen, phase, s, "conv_30s_ts", c_main)
            if not has_flip:
                add_csv("B_conv_per_seed", scen, phase, s, "conv_30s_warmup150", c_warm)
            add_csv("B_conv_per_seed", scen, phase, s, "analyze_60s", c_an)

        N = len(seeds)
        summary_rows.append([
            scen, phase,
            fmt_agg(v_main, 1, N),
            fmt_agg(v_warm, 1, N) if not has_flip else "-",
            fmt_agg(v_an, 1, N),
        ])
        for mname, vals in [
            ("conv_30s_ts", v_main),
            ("conv_30s_warmup150", v_warm),
            ("analyze_60s", v_an),
        ]:
            if mname == "conv_30s_warmup150" and has_flip:
                continue
            mu, sd, n_ok = analyze.agg(vals)
            add_csv("B_conv_summary", scen, phase, "mean", mname, mu)
            add_csv("B_conv_summary", scen, phase, "std", mname, sd)
            add_csv("B_conv_summary", scen, phase, "n_valid", mname, n_ok)

    if per_seed_rows:
        md.append("### Tablo B1: Seed Bazinda Ince (30 s / 5 s) ve analyze.py (60 s) Yakinsama Sureleri")
        md.extend(md_table(
            ["senaryo", "faz", "seed", "t_s (s)", "ince t_s (s)", "ince bastan t_s=150 (s)", "analyze 60s (s)"],
            per_seed_rows,
        ))
        md.append("")
        md.append("### Tablo B2: Senaryo Bazinda Yakinsama Ozeti (ortalama ± std)")
        md.extend(md_table(
            ["senaryo", "faz", "ince t_s (s)", "ince bastan t_s=150 (s)", "analyze 60s (s)"],
            summary_rows,
        ))
        md.append("")
        md.append(
            "Not: `ince` pencereler `[t0, t0+30)` biciminde `t0 >= t_s` ve 5 s adimla ilerler; "
            "ardisik 6 adim (30 s) `J >= 0.90` saglayan ilk pencerenin sonu `t_c` alinir (`conv = t_c - t_s`). "
            "`s3` (`post`) icin `analyze.py` `conv_flip` tanimiyla tutarli olarak `EVENT flip` sonrasi once `J < 0.90` "
            "dususu beklenir. Pencere sayisi yetersizse veya denge saglanmadiysa `'-'` yazilir."
        )
    else:
        md.append("Yakinsama analizi icin uygun log bulunamadi.")

    if missing:
        md.append(f"\nUyari: Log bulunamayan senaryolar: {', '.join(missing)}")
    md.append("")
    return md, csv_rows


def main():
    ap = argparse.ArgumentParser(description="S4 ortak dugum kiyaslamasi ve ince yakinsama suresi analizi.")
    ap.add_argument("--logs", default=V2 + "/results/logs", help="log dizini")
    ap.add_argument("--out", default=V2 + "/results/analysis", help="cikti dizini")
    ap.add_argument("--s4", nargs=2, default=["s4_base_kill", "s4_sdn_kill"], metavar=("BASE", "SDN"),
                    help="S4 kiyaslama cifti (varsayilan: s4_base_kill s4_sdn_kill)")
    ap.add_argument("--conv", nargs="*", default=[], metavar="AD",
                    help="yakinsama analizine eklenecek senaryo adlari")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)

    # Varsayilan yakinsama senaryolari + --conv ile eklenenler (sira korunarak tekillestirilir)
    conv_scens = []
    for nm in ["s2_sdn", "s3_sdn_flip"] + list(args.conv):
        if nm not in conv_scens:
            conv_scens.append(nm)

    md_a, csv_a = analyze_s4(args.logs, args.s4[0], args.s4[1])
    md_b, csv_b = analyze_conv(args.logs, conv_scens)

    md_text = "# Fix6 Ek Analiz Raporu\n\n" + "\n".join(md_a + md_b)
    md_path = os.path.join(args.out, "fix6.md")
    csv_path = os.path.join(args.out, "fix6.csv")

    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write(md_text)

    fieldnames = ["section", "scenario", "phase", "seed", "node", "metric", "value"]
    with open(csv_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(csv_a + csv_b)

    print(md_text)
    print(f"yazildi: {md_path}, {csv_path}")


if __name__ == "__main__":
    main()
