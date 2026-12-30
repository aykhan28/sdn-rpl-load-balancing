#!/usr/bin/env python3
"""Nihai ozet tablosu (SIU 2027 taslagi icin).
Girdi: results/analysis_x/per_seed.csv (analyze.py --all --out results/analysis_x) ve results/analysis/fix6.csv.
Cikti: results/analysis/final_summary.md
"""
import csv, os
from statistics import mean, stdev
from scipy import stats

V2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PS = V2 + "/results/analysis_x/per_seed.csv"
OUT = V2 + "/results/analysis/final_summary.md"

R = {}
for r in csv.DictReader(open(PS)):
    R.setdefault((r["scenario"], r["window"]), []).append(r)


def vals(sc, c, w="all"):
    return [float(x[c]) for x in R.get((sc, w), []) if x[c] not in ("", "nan")]


def cell(sc, c, nd, w="all", ref=None):
    v = vals(sc, c, w)
    if not v:
        return "-"
    s = f"{mean(v):.{nd}f}" + (f" ± {stdev(v):.{nd}f}" if len(v) > 1 else "")
    if ref:
        b = vals(ref, c, w)
        if len(v) > 1 and len(b) > 1 and (stdev(v) > 0 or stdev(b) > 0):
            s += f" (p={stats.ttest_ind(v, b, equal_var=False).pvalue:.2f})"
    return s


def n(sc, w="all"):
    return len(R.get((sc, w), []))


def table(head, rows):
    o = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    o += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(o)


L = ["# Nihai ozet: SDN destekli iki koklu RPL yuk dengeleme", "",
     "Hucre: ortalama ± std (seed); p: Welch t-testi, ayni K'deki taban cizgiye gore. "
     "Jain-SDN = POLICY=jain; DNH-SDN = POLICY=bn + zarar verme (DR_TH=0.2, Q_TH=8; nihai denetleyici).", ""]

# 1) hafif yuk
L += ["## 1. Hafif yuk (K=1, 0.93 pkt/s). DNH-SDN burada Jain-SDN ile sayisal olarak ozdes (sicak nokta hic yok)", ""]
M1 = [("J", "Jain", 3), ("PDR", "PDR %", 1), ("delay_ms", "gecikme ms", 0), ("hop", "hop", 2), ("ctrl_pm", "kontrol pkt/dk", 1)]
rows = []
for nm, sc, w in (("taban (s1)", "s1_base", "all"), ("SDN (s2)", "s2_sdn", "all"),
                  ("taban flip-sonrasi (s3)", "s3_base_flip", "post"), ("SDN flip-sonrasi (s3)", "s3_sdn_flip", "post"),
                  ("taban kok arizasi sonrasi (s4)", "s4_base_kill", "post"), ("SDN kok arizasi sonrasi (s4)", "s4_sdn_kill", "post")):
    rows.append([nm, str(n(sc, w))] + [cell(sc, c, nd, w) for c, _, nd in M1])
L += [table(["kosul", "n"] + [h for _, h, _ in M1], rows), ""]

# 2) tikanik rejim
L += ["## 2. Tikanik rejim (INT=100 m)", ""]
M2 = [("PDR", "PDR %", 1), ("delay_ms", "gecikme ms", 0), ("qdrop", "kuyruk kaybi", 0), ("ctrl_pm", "kontrol pkt/dk", 1),
      ("hop", "hop", 2), ("J", "Jain", 3)]
rows = []
for K in (45, 50, 60):
    b = f"s1_base_x{K}"
    for nm, sc in (("taban", b), ("Jain-SDN", f"s2_sdn_x{K}"), ("DNH-SDN", f"s2_sdn_x{K}dnh3")):
        rows.append([f"K={K} ({0.9333 * K:.0f} pkt/s)", nm, str(n(sc))] +
                    [cell(sc, c, nd, ref=None if sc == b else b) for c, _, nd in M2])
L += [table(["yuk", "denetleyici", "n"] + [h for _, h, _ in M2], rows), ""]

# 3) ablasyon
L += ["## 3. Ablasyon: sicak nokta esigi (DNH-SDN)", ""]
rows = []
for K in (45, 50):
    b = f"s1_base_x{K}"
    for nm, tag in (("DR_TH=0.2, Q_TH=8 (varsayilan)", "dnh3"), ("DR_TH=0.5, Q_TH=8", "dr05"),
                    ("DR_TH=1.0, Q_TH=8", "dr10"), ("DR_TH=1.0, kuyruk kosulu kapali", "dr10q0")):
        sc = f"s2_sdn_x{K}{tag}"
        rows.append([f"K={K}", nm, str(n(sc))] + [cell(sc, c, nd, ref=b) for c, _, nd in M2[:4]])
L += [table(["yuk", "esik", "n"] + [h for _, h, _ in M2[:4]], rows), ""]

# 4) girisim menzili
L += ["## 4. Tani: girisim menzili (K=50)", ""]
rows = []
for nm, sc, ref in (("taban INT=100 m", "s1_base_x50", None), ("Jain-SDN INT=100 m", "s2_sdn_x50", "s1_base_x50"),
                    ("taban INT=50 m", "s1_base_x50i50", None), ("Jain-SDN INT=50 m", "s2_sdn_x50i50", "s1_base_x50i50")):
    rows.append([nm, str(n(sc))] + [cell(sc, c, nd, ref=ref) for c, _, nd in M2[:4]])
L += [table(["kosul", "n"] + [h for _, h, _ in M2[:4]], rows), ""]

# 5) nedensellik deneyi: INT=50 m, K=80 (DNH parametreleri dondurulmus)
L += ["## 5. Nedensellik deneyi: INT=50 m, K=80 (75 pkt/s), DNH parametreleri INT=100 m'deki varsayilanlar (ayarlama yok)", ""]
rows = []
b = "s1_base_x80i50"
for nm, sc in (("taban", b), ("Jain-SDN", "s2_sdn_x80i50"), ("DNH-SDN", "s2_sdn_x80i50dnh")):
    rows.append([nm, str(n(sc))] + [cell(sc, c, nd, ref=None if sc == b else b) for c, _, nd in M2])
L += [table(["denetleyici", "n"] + [h for _, h, _ in M2], rows), ""]

CORR = V2 + "/results/analysis/corrections_s6.md"
if os.path.exists(CORR):
    L.append(open(CORR).read())
open(OUT, "w").write("\n".join(L) + "\n")
print("\n".join(L))
print("\nyazildi:", OUT)
