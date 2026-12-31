#!/usr/bin/env python3
"""Pick MU_J and P8_MIN from the tuning runs (seeds 201-210) by the rule in docs/PHASE2_PLAN.md ("Tuning").
  tune_select.py [--root v2/results/tune2]   -> <root>/chosen.json and <root>/tuning.md
"""
import argparse, csv, glob, json, math, os, re, subprocess, sys
from collections import defaultdict
from statistics import median
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phase2_matrix as M

ap = argparse.ArgumentParser(); ap.add_argument("--root", default=M.V2 + "/results/tune2"); ap.add_argument("--jobs", type=int, default=4)
a = ap.parse_args()
py, S = sys.executable, M.V2 + "/scripts"
subprocess.run([py, S + "/energy_model.py", "runs", "--logs", a.root + "/logs", "--sims", M.V2 + "/sims/tune2", "--out", a.root + "/energy.csv",
                "--jobs", str(a.jobs)], check=True, stdout=subprocess.DEVNULL)
subprocess.run([py, S + "/analyze.py", "--all", "--no-fig", "--jobs", str(a.jobs), "--logs", a.root + "/logs", "--out", a.root + "/analysis"],
               check=True, stdout=subprocess.DEVNULL)
E = {(r["scenario"], int(r["seed"])): float(r["life_days"]) for r in csv.DictReader(open(a.root + "/energy.csv")) if r["params"] == "default"}
P = {}
for r in csv.DictReader(open(a.root + "/analysis/per_seed.csv")):
    if r["window"] == "all" and r["PDR"]:
        P[(r["scenario"], int(r["seed"]))] = float(r["PDR"])
chosen, L = {}, ["# Phase 2 tuning (seeds 201-210)", "", "| parameter | value | arm | median log lifetime ratio vs base | median PDR change (points) | n |", "|---|---|---|---|---|---|"]
for par, (arm, vals) in M.TUNE.items():
    best = None
    for v in vals:
        lr, dp = [], []
        for c in M.TUNE_CELLS:
            for s in M.TUNE_SEEDS:
                k, b = (f"{c}_{arm}-{par}{v}", s), (f"{c}_base", s)
                if k in E and b in E:
                    lr.append(math.log(E[k] / E[b]))
                if k in P and b in P:
                    dp.append(P[k] - P[b])
        ml, md = median(lr), median(dp)
        L.append(f"| {par} | {v} | {arm} | {ml:+.4f} | {md:+.2f} | {len(lr)} |")
        if md >= -1 and (best is None or ml > best[1] + 1e-12):
            best = (v, ml)
    chosen[par] = best[0] if best else min(vals)
L += ["", f"Chosen: {json.dumps(chosen)}"]
json.dump(chosen, open(a.root + "/chosen.json", "w"))
open(a.root + "/tuning.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
