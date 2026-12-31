#!/usr/bin/env python3
"""Phase-2 experiment matrix (CSMA + count-based energy model) and its runner. See docs/PHASE2_PLAN.md.

  phase2_matrix.py list [--groups EA ...]            cells, run counts
  phase2_matrix.py run --pilot [--jobs 4]             every cell, seed 101 (never analysed)
  phase2_matrix.py run --tune [--jobs 4]              tuning cells and values, seeds 201-210 (never analysed)
  phase2_matrix.py run --groups EA EB ... [--jobs 4]  evaluation seeds 21-40
  phase2_matrix.py repro                              Phase-1 runs again on the Phase-2 firmware/controller,
                                                      switches off; logs must match Phase 1 (STAT tail aside)
Finished runs (SUMMARY in the log) are skipped. Logs: v2/results/<phase2|pilot2|tune2|repro2>/logs.
Firmware: v2/src2 (Phase 1 firmware + receive counters + in-band PIN ACK), variants v2/src2_xK<suffix>.
"""
import argparse, os, re, subprocess, sys, time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_scenarios as ms
import make_topology as mt
import phase1_matrix as p1

V2 = ms.V2
T14 = p1.T14
SEEDS = list(range(21, 41))       # not used in Assignment 1 (1-10) or Phase 1 (11-20)
PILOT_SEED = 101
TUNE_SEEDS = list(range(201, 211))

FIX = dict(P1=1, P2=1, P3=1, P4=1, P5=1, P6=1)
ARMS = {
    "base": dict(SDN=0),
    "jain": dict(SDN=1, POLICY="jain"),
    "dnh": dict(SDN=1, POLICY="bn"),
    "fixed": dict(SDN=1, POLICY="bn", **FIX),
    "energy": dict(SDN=1, POLICY="energy", P2=1, P3=1, P4=1, P6=1, P8=1),
}
MAIN = ("base", "jain", "dnh", "fixed", "energy")
# Ablation (13 arms): fixed with one switch off, DNH with one switch on, the energy policy without guards
for i in range(1, 7):
    ARMS[f"fixedno{i}"] = dict(ARMS["fixed"], **{f"P{i}": 0})
    ARMS[f"dnhp{i}"] = dict(ARMS["dnh"], **{f"P{i}": 1})
ARMS["energyraw"] = dict(SDN=1, POLICY="energy", P8=1)
ABL = tuple([f"fixedno{i}" for i in range(1, 7)] + [f"dnhp{i}" for i in range(1, 7)] + ["energyraw"])
COMMON = dict(SAFE_KILL=1)
ARM_RE = "|".join(sorted(ARMS, key=len, reverse=True))


def cell(group, name, K, suffix="e0", env=None, topo=None, intr=100, rx=1.0, dur=900, arms=MAIN, **cfg):
    return dict(group=group, name=name, K=K, suffix=suffix, env=env if env is not None else dict(ECHO="0"),
                topo=topo, int=intr, rx=rx, dur=dur, arms=arms, cfg=cfg)


BIG = dict(ECHO="0", BIG="1")
CELLS = []
for i in (100, 75, 50):                                                       # E-A collision domain x load
    for k in (1, 5, 10, 20, 30):
        CELLS.append(cell("EA", f"ea_i{i}_x{k}", k, intr=i))
for kd in ("grid25", "rand25lo", "rand25hi", "rand50hi"):                       # E-B topology x load
    for k in (2, 5, 10):
        CELLS.append(cell("EB", f"eb_{kd}_x{k}", k, suffix="e0big", env=BIG, topo=kd))
for kd in ("rand50sp", "rand50dn"):                                            # E-B2 density (rand50hi is the middle)
    for k in (2, 5, 10):
        CELLS.append(cell("EB2", f"eb2_{kd}_x{k}", k, suffix="e0big", env=BIG, topo=kd))
for rx in (0.9, 0.7):                                                          # E-C link quality
    for k in (5, 10):
        CELLS.append(cell("EC", f"ec_r{int(rx * 100)}_x{k}", k, rx=rx))
for k in (10, 20):                                                             # E-D dynamic load
    CELLS.append(cell("ED", f"ed_once_x{k}", k, suffix="e0f1", env=dict(ECHO="0", FLIP_AT="600", FLIP_EVERY="100000"),
                      dur=1500, FLIP_AT=600, FLIP_EVERY=100000, FLIP_LOCAL=1))
    CELLS.append(cell("ED", f"ed_rep_x{k}", k, suffix="e0f5", env=dict(ECHO="0", FLIP_AT="300", FLIP_EVERY="240"),
                      dur=1500, FLIP_AT=300, FLIP_EVERY=240, FLIP_LOCAL=1))
for r in (1, 2):                                                               # E-E root failure (safe removal)
    for k in (1, 10):
        CELLS.append(cell("EE", f"ee_kill{r}_x{k}", k, KILL_AT="phase", KILL_ROOT=r))
for k in (1, 10):                                                              # E-F controller failure (base = E-A)
    CELLS.append(cell("EF", f"ef_ctrl_x{k}", k, arms=("jain", "dnh", "fixed", "energy"), CTRL_FAIL_AT=450))
for i in (100, 50):                                                            # E-X echo on
    for k in (10, 30):
        CELLS.append(cell("EX", f"ex_i{i}_x{k}", k, suffix="", env={}, intr=i))
ABL_CELLS = ("ea_i100_x10", "ea_i100_x30", "eb_rand25hi_x5", "ec_r70_x10")     # ablation: base/fixed come from the main cell
for c in list(CELLS):
    if c["name"] in ABL_CELLS:
        CELLS.append(dict(c, group="AB", name="ab_" + c["name"], arms=ABL))
BYNAME = {c["name"]: c for c in CELLS}

# Tuning (seeds 201-210): one switch value per run; chosen before any evaluation run (docs/PHASE2_PLAN.md)
TUNE_CELLS = ("ea_i100_x10", "ea_i100_x30", "eb_rand25hi_x5", "eb_rand50hi_x5")
TUNE = {"MU_J": ("fixed", (0.02, 0.05, 0.1)), "P8_MIN": ("energy", (0.03, 0.05, 0.1))}


def src_dir(c):
    return f"{V2}/src2_x{c['K']}{c['suffix']}"


def build(cells):
    """Firmware is built once per directory before any parallel start (concurrent first builds would race)."""
    for d, c in {src_dir(c): c for c in cells}.items():
        if not os.path.isdir(d):
            subprocess.run([V2 + "/scripts/make_regime.sh", str(c["K"])], check=True, stdout=subprocess.DEVNULL,
                           env={**os.environ, **c["env"], "SUFFIX": c["suffix"] or "", "SRC": V2 + "/src2", "DEST": d})
        subprocess.run(["make", "-C", d, "-j8", "TARGET=cooja", "udp-client.cooja", "udp-server.cooja"], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def write_run(c, arm, seed, simdir, logdir, extra=None, tag=""):
    name = f"{c['name']}_{arm}{tag}_s{seed}"
    cfg = {**ms.DEFAULTS, "FLIP_AT": 0, "KILL_AT": 0, **COMMON, **ARMS[arm], **c["cfg"], **(extra or {})}
    if cfg["KILL_AT"] == "phase":
        cfg["KILL_AT"] = p1.kill_at(seed)
    tpl = T14
    if c["topo"]:
        tpl = f"{V2}/sims/topo/{c['topo']}_t{seed}.csc"
        cfg["CLIENTS"] = mt.write(c["topo"], seed, tpl)[0]
    cfg.update(NAME=f"{c['name']}_{arm}{tag}", DURATION=c["dur"], LOG=f"{logdir}/{name}.log")
    ms.write_csc(tpl, f"{simdir}/{name}.csc", cfg, seed, src_dir(c), c["int"], None, c["rx"])
    return name


def run_jobs(jobs, simdir, logdir, tag, durs, n):
    cmd = p1.cooja_cmd()
    t0 = time.time(); bad = 0
    print(f"{len(jobs)} runs, {n} parallel", flush=True)
    with open(f"{V2}/results/{tag}/runtimes.csv", "a") as rt, ThreadPoolExecutor(n) as ex:
        for name, st, sec, size in ex.map(lambda j: p1.run_one(cmd, j, simdir, logdir, 3600, 300), jobs):
            bad += st.startswith("FAILED")
            print(f"{st:10s} {name} {sec:.0f} s {size / 1e6:.1f} MB", flush=True)
            if st == "ok":
                rt.write(f"{name},{durs.get(name, 0)},{n},{sec:.1f},{size}\n")
    print(f"done in {time.time() - t0:.0f} s, failed: {bad}", flush=True)
    return bad


def tuned():
    """Values fixed by the tuning step (docs/PHASE2_PLAN.md, 'Ayar'); empty until then."""
    f = f"{V2}/results/tune2/chosen.json"
    if os.path.exists(f):
        import json
        return json.load(open(f))
    return {}


REPRO = [("sa_i100_x45", ("base", "jain", "dnh")), ("sb_rand25hi_x10", ("base", "dnh")), ("se_kill1_x45", ("jain", "dnh")),
         ("sd_once_i100_x45", ("jain",)), ("sx_i100_x45", ("dnh",)), ("sc_r70_x10", ("jain",)), ("sf_ctrl_x1", ("dnh",))]


def repro(n):
    """Phase-1 runs (seed 11) on the Phase-2 firmware and controller with every Phase-2 switch off."""
    tag = "repro2"; simdir, logdir = f"{V2}/sims/{tag}", f"{V2}/results/{tag}/logs"
    os.makedirs(simdir, exist_ok=True); os.makedirs(logdir, exist_ok=True)
    cells = {c["name"]: c for c in p1.CELLS}
    todo = []
    for nm, arms in REPRO:
        c = dict(cells[nm]); c["suffix"] = "p1" + c["suffix"]
        todo.append((c, arms))
    build([c for c, _ in todo])
    jobs = []
    for c, arms in todo:
        for arm in arms:
            name = f"{c['name']}_{arm}_s11"
            cfg = {**ms.DEFAULTS, "FLIP_AT": 0, "KILL_AT": 0, **p1.ARMS[arm], **c["cfg"]}
            if cfg["KILL_AT"] == "phase":
                cfg["KILL_AT"] = p1.kill_at(11)
            tpl = T14
            if c["topo"]:
                tpl = f"{V2}/sims/topo/{c['topo']}_t11.csc"
                cfg["CLIENTS"] = mt.write(c["topo"], 11, tpl)[0]
            cfg.update(NAME=f"{c['name']}_{arm}", DURATION=c["dur"], LOG=f"{logdir}/{name}.log")
            ms.write_csc(tpl, f"{simdir}/{name}.csc", cfg, 11, src_dir(c), c["int"], None, c["rx"])
            jobs.append(name)
    run_jobs(jobs, simdir, logdir, tag, {}, n)
    strip = lambda l: re.sub(rb" ru=[0-9,]+ rb=[0-9,]+ ro=[0-9,]+$", b"", l.rstrip(b"\n"))
    ok = 0
    for j in jobs:
        a = [strip(l) for l in open(f"{logdir}/{j}.log", "rb")]
        b = [l.rstrip(b"\n") for l in open(f"{V2}/results/phase1/logs/{j}.log", "rb")]
        same = a == b
        ok += same
        if not same:
            k = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
            print(f"DIFF {j}: line {k + 1} of {len(a)}/{len(b)}")
        else:
            print(f"SAME {j} ({len(a)} lines)")
    print(f"identical: {ok}/{len(jobs)}")
    return ok == len(jobs)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["list", "run", "write", "repro"])
    ap.add_argument("--pilot", action="store_true"); ap.add_argument("--tune", action="store_true")
    ap.add_argument("--groups", nargs="+"); ap.add_argument("--cells", help="regular expression on cell names")
    ap.add_argument("--seeds", type=int, nargs="+"); ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--reverse", action="store_true", help="run the job list from the end")
    a = ap.parse_args()
    if a.cmd == "repro":
        sys.exit(0 if repro(a.jobs) else 1)
    cells = [c for c in CELLS if (not a.groups or c["group"] in a.groups) and (not a.cells or re.search(a.cells, c["name"]))]
    if a.cmd == "list":
        tot = defaultdict(lambda: [0, 0])
        for c in cells:
            nr = len(c["arms"]) * len(a.seeds or SEEDS)
            print(f"{c['group']:3s} {c['name']:22s} K={c['K']:<3d} INT={c['int']:<4d} rx={c['rx']} dur={c['dur']} fw={os.path.basename(src_dir(c))} arms={len(c['arms'])} runs={nr}")
            tot[c["group"]][0] += 1; tot[c["group"]][1] += nr
        for g, (x, nr) in tot.items():
            print(f"{g}: {x} cells, {nr} runs")
        print("total runs:", sum(t[1] for t in tot.values()))
        return
    over = tuned()
    if a.tune:
        tag = "tune2"
    elif a.pilot:
        tag = "pilot2"
    else:
        if not a.groups:
            ap.error("run/write needs --pilot, --tune or --groups")
        if not over and a.cmd == "run":
            ap.error("tuning not done: v2/results/tune2/chosen.json is missing")
        tag = "phase2"
    simdir, logdir = f"{V2}/sims/{tag}", f"{V2}/results/{tag}/logs"
    os.makedirs(simdir, exist_ok=True); os.makedirs(logdir, exist_ok=True)
    jobs, durs = [], {}
    if a.tune:
        tcells = [BYNAME[n] for n in TUNE_CELLS]
        build(tcells)
        for s in a.seeds or TUNE_SEEDS:
            for c in tcells:
                jobs.append(write_run(c, "base", s, simdir, logdir))
                for par, (arm, vals) in TUNE.items():
                    for v in vals:
                        jobs.append(write_run(c, arm, s, simdir, logdir, {par: v}, tag=f"-{par}{v}"))
        durs = {j: 900 for j in jobs}
    else:
        build(cells)
        seeds = a.seeds or ([PILOT_SEED] if a.pilot else SEEDS)
        for s in seeds:
            for c in cells:
                for arm in c["arms"]:
                    j = write_run(c, arm, s, simdir, logdir, over)
                    jobs.append(j); durs[j] = c["dur"]
    if a.cmd == "write":
        print(len(jobs), "files in", simdir)
        return
    if a.reverse:
        jobs.reverse()
    sys.exit(run_jobs(jobs, simdir, logdir, tag, durs, a.jobs) > 0)


if __name__ == "__main__":
    main()
