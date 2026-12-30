#!/usr/bin/env python3
"""Rebuild the Assignment 1 scenarios with the current make_scenarios.py.

The configuration (controller parameters, seed, firmware variant, interference range, mote positions) is read
from the archived files in results/legacy-2026-12/sims, so nothing is guessed from the file names.
Parameters unknown to the archived revision take the current default, with one exception: archived POLICY=bn
files without a DNH key predate the do-no-harm logic and get DNH=0.
"""
import glob, json, os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_scenarios as ms

V2 = ms.V2
n, skipped, added = 0, [], {}
for f in sorted(glob.glob(V2 + "/results/legacy-2026-12/sims/*.csc")):
    b = os.path.basename(f)
    txt = open(f).read()
    m = re.search(r"var CFG = (\{.*?\});", txt)
    if not m:
        skipped.append(b); continue
    old = json.loads(m.group(1))
    sim = ET.parse(f).getroot().find("simulation")
    src = os.path.basename(os.path.dirname(sim.find("motetype/source").text))
    cfg = {**ms.DEFAULTS, **old, "LOG": f"{ms.LOGS}/{b[:-4]}.log"}
    if old.get("POLICY") == "bn" and "DNH" not in old:
        cfg["DNH"] = 0
    miss = tuple(sorted(set(ms.DEFAULTS) - set(old)))
    added.setdefault(miss, []).append(b)
    # the archived file is its own template: positions and radio settings are preserved
    ms.write_csc(f, f"{V2}/sims/{b}", cfg, int(sim.find("randomseed").text), f"{V2}/{src}")
    n += 1
print(f"regenerated {n}; without a controller configuration, left as they are: {skipped}")
for k, v in added.items():
    print(f"{len(v)} files, parameters taken from current defaults: {', '.join(k) or 'none'}; e.g. {v[0]}")
