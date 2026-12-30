#!/usr/bin/env python3
"""Phase-1 experiment matrix as code, and its parallel headless runner.

  phase1_matrix.py list                       cells, run counts, estimated time
  phase1_matrix.py run --pilot [--jobs 4]     pilot cells only, seed 101 (never part of the analysis seeds)
  phase1_matrix.py write --groups SA             (re)create the scenario files without running them
  phase1_matrix.py run --groups SA SB [--jobs 4] [--seeds 1 2 ...]     full matrix (needs approval)
Finished runs (SUMMARY in the log) are skipped. Logs: v2/results/<phase1|pilot1>/logs.
"""
import argparse, os, re, signal, subprocess, sys, time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_scenarios as ms
import make_topology as mt

V2 = ms.V2
REPO = os.path.dirname(V2)
CNG = REPO + "/third_party/contiki-ng"
T14 = V2 + "/sims/tr_tpl.csc"
ARMS = {"base": dict(SDN=0), "jain": dict(SDN=1, POLICY="jain"), "dnh": dict(SDN=1, POLICY="bn")}
SEEDS = list(range(11, 21))      # seeds 1-10 were already seen in Assignment 1; runs are deterministic
PILOT_SEED = 101


def cell(group, name, K, pilot=False, suffix="", env=None, topo=None, intr=100, rx=1.0, dur=900, arms=tuple(ARMS), **cfg):
    return dict(group=group, name=name, K=K, pilot=pilot, suffix=suffix, env=env or {}, topo=topo, int=intr, rx=rx, dur=dur,
                arms=arms, cfg=cfg)


def kill_at(seed):
    """The kill time is spread over one controller epoch (30 s) so that its phase is not a hidden constant."""
    return 390 + (seed * 7) % 30


CELLS = []
for i in (100, 75, 50):                                                                  # S-A collision-domain separation
    for k in (30, 45, 60, 80):
        CELLS.append(cell("SA", f"sa_i{i}_x{k}", k, pilot=(i, k) in ((75, 45), (50, 80)), intr=i))
for kd, ks in (("grid25", (10, 25)), ("rand25lo", (10, 25)), ("rand25hi", (10, 25)), ("rand50hi", (5, 12))):   # S-B topology
    for k in ks:
        CELLS.append(cell("SB", f"sb_{kd}_x{k}", k, pilot=k == ks[1] or kd == "rand50hi", suffix="big", env=dict(BIG="1"), topo=kd))
for i in (100, 50):                                                                      # S-X robustness of S-A without the root echo
    for k in (45, 80):
        CELLS.append(cell("SX", f"sx_i{i}_x{k}", k, suffix="e0", env=dict(ECHO="0"), intr=i))
for k in (10, 45):                                                                       # S-C lossy links (rx 1.0, K=45 is S-A)
    for rx in (1.0, 0.9, 0.7):
        if (k, rx) != (45, 1.0):
            CELLS.append(cell("SC", f"sc_r{int(rx * 100)}_x{k}", k, pilot=k == 45, rx=rx))
for i, k in ((100, 45), (100, 60), (50, 80)):                                            # S-D load reversal, congested
    CELLS.append(cell("SD", f"sd_once_i{i}_x{k}", k, pilot=k == 45, suffix="f1", intr=i, dur=1500,
                      env=dict(FLIP_AT="600", FLIP_EVERY="100000"), FLIP_AT=600, FLIP_EVERY=100000, FLIP_LOCAL=1))
    CELLS.append(cell("SD", f"sd_rep_i{i}_x{k}", k, pilot=k == 45, suffix="f5", intr=i, dur=1500,
                      env=dict(FLIP_AT="300", FLIP_EVERY="240"), FLIP_AT=300, FLIP_EVERY=240, FLIP_LOCAL=1))
for k in (1, 45):                                                                        # S-E root failure
    for r in (1, 2):
        CELLS.append(cell("SE", f"se_kill{r}_x{k}", k, pilot=True, KILL_AT="phase", KILL_ROOT=r))
for k in (1, 45):                                                                        # S-F controller failure
    CELLS.append(cell("SF", f"sf_ctrl_x{k}", k, pilot=True, arms=("jain", "dnh"), CTRL_FAIL_AT=450))
CELLS.append(cell("SF", "sf_ref_x1", 1, pilot=True))                                      # K=45 reference is S-A


def src_dir(c):
    return V2 + ("/src" if c["K"] == 1 and not c["suffix"] else f"/src_x{c['K']}{c['suffix']}")


def write_run(c, arm, seed, simdir, logdir):
    name = f"{c['name']}_{arm}_s{seed}"
    cfg = {**ms.DEFAULTS, "FLIP_AT": 0, "KILL_AT": 0, **ARMS[arm], **c["cfg"]}
    if cfg["KILL_AT"] == "phase":
        cfg["KILL_AT"] = kill_at(seed)
    tpl = T14
    if c["topo"]:
        tpl = f"{V2}/sims/topo/{c['topo']}_t{seed}.csc"
        cfg["CLIENTS"] = mt.write(c["topo"], seed, tpl)[0]
    cfg.update(NAME=f"{c['name']}_{arm}", DURATION=c["dur"], LOG=f"{logdir}/{name}.log")
    ms.write_csc(tpl, f"{simdir}/{name}.csc", cfg, seed, src_dir(c), c["int"], None, c["rx"])
    return name


def cooja_cmd():
    """Java command that runs Cooja without a Gradle JVM per run (about 500 MB each).
    Gradle is asked once for the run task's JVM, arguments and classpath, so the launch is the same."""
    ini = REPO + "/logs/print_run.gradle"
    os.makedirs(os.path.dirname(ini), exist_ok=True)
    with open(ini, "w") as f:
        f.write("""allprojects { afterEvaluate { p -> if (p.tasks.findByName('run')) { p.tasks.register('printRun') { doLast {
  def r = p.tasks.getByName('run')
  println 'JAVA=' + r.javaLauncher.get().executablePath
  r.allJvmArgs.each { println 'ARG=' + it }
  println 'CP=' + r.classpath.asPath
} } } } }
""")
    o = subprocess.run(["./gradlew", "--no-daemon", "-q", "--no-configuration-cache", "-I", ini, "classes", "printRun"],
                       cwd=CNG + "/tools/cooja", check=True, capture_output=True, text=True).stdout.splitlines()
    g = lambda k: [l[len(k) + 1:] for l in o if l.startswith(k + "=")]
    return [g("JAVA")[0], *g("ARG"), "-cp", g("CP")[0], "org.contikios.cooja.Main"]


def finished(log):
    try:
        with open(log, "rb") as f:
            f.seek(0, 2); f.seek(max(0, f.tell() - 4096))
            return b"SUMMARY" in f.read()
    except OSError:
        return False


def run_one(cmd, name, simdir, logdir, tmo, stall):
    log, out = f"{logdir}/{name}.log", f"{logdir}/{name}.out"
    if finished(log):
        return name, "skipped", 0.0, 0
    t0 = last = time.time(); size = -1; why = "exited without SUMMARY"
    with open(out, "w") as fh:
        p = subprocess.Popen(cmd + ["--no-gui", f"--contiki={CNG}", f"{simdir}/{name}.csc", "--cooja", CNG + "/tools/cooja"],
                             cwd=CNG + "/tools/cooja", stdout=fh, stderr=subprocess.STDOUT, start_new_session=True)
        while p.poll() is None:
            time.sleep(1)
            now = time.time(); sz = os.path.getsize(log) if os.path.exists(log) else 0
            if sz != size:
                size, last = sz, now
            if finished(log) and now - last > 5:
                break
            if now - last > stall or now - t0 > tmo:
                why = "stalled" if now - last > stall else "timeout"; break
        if p.poll() is None:
            os.killpg(p.pid, signal.SIGTERM)          # only the process group started above
            try:
                p.wait(10)
            except subprocess.TimeoutExpired:
                os.killpg(p.pid, signal.SIGKILL)
    ok = finished(log)
    return name, "ok" if ok else "FAILED: " + why, time.time() - t0, os.path.getsize(log) if os.path.exists(log) else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["list", "run", "write"]); ap.add_argument("--pilot", action="store_true")
    ap.add_argument("--groups", nargs="+"); ap.add_argument("--cells", help="regular expression on cell names")
    ap.add_argument("--seeds", type=int, nargs="+"); ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    cells = [c for c in CELLS if (not a.groups or c["group"] in a.groups) and (not a.pilot or c["pilot"])
             and (not a.cells or re.search(a.cells, c["name"]))]
    if a.cmd == "list":
        tot = defaultdict(lambda: [0, 0, 0.0])
        for c in cells:
            n = len(c["arms"]) * (1 if a.pilot else len(a.seeds or SEEDS))
            print(f"{c['group']} {c['name']:22s} K={c['K']:<3d} INT={c['int']:<4d} rx={c['rx']} dur={c['dur']} arms={','.join(c['arms'])} runs={n}{'  [pilot]' if c['pilot'] else ''}")
            t = tot[c["group"]]; t[0] += 1; t[1] += n; t[2] += n * c["dur"]
        for g, (x, n, s) in tot.items():
            print(f"{g}: {x} cells, {n} runs, {s / 3600:.0f} simulated hours")
        print("total runs:", sum(t[1] for t in tot.values()))
        return
    if not a.pilot and not a.groups:
        ap.error("run/write needs --pilot or --groups")
    tag = "pilot1" if a.pilot else "phase1"
    simdir, logdir = f"{V2}/sims/{tag}", f"{V2}/results/{tag}/logs"
    os.makedirs(simdir, exist_ok=True); os.makedirs(logdir, exist_ok=True)
    seeds = a.seeds or ([PILOT_SEED] if a.pilot else SEEDS)
    if a.cmd == "write":        # scenario files only (they are not tracked for the full matrix)
        print(sum(1 for s in seeds for c in cells for arm in c["arms"] if write_run(c, arm, s, simdir, logdir)), "files in", simdir)
        return
    # Firmware is built once per source directory before any parallel start: concurrent first builds would race.
    for d, c in {src_dir(c): c for c in cells}.items():
        if not os.path.isdir(d):
            subprocess.run([V2 + "/scripts/make_regime.sh", str(c["K"])], check=True, stdout=subprocess.DEVNULL,
                           env={**os.environ, **c["env"], "SUFFIX": c["suffix"]})
        subprocess.run(["make", "-C", d, "-j8", "TARGET=cooja", "udp-client.cooja", "udp-server.cooja"], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    jobs = [write_run(c, arm, s, simdir, logdir) for s in seeds for c in cells for arm in c["arms"]]
    dur = {c["name"]: c["dur"] for c in cells}
    cmd = cooja_cmd()
    t0 = time.time(); bad = 0
    print(f"{len(jobs)} runs, {a.jobs} parallel", flush=True)
    with open(f"{V2}/results/{tag}/runtimes.csv", "a") as rt, ThreadPoolExecutor(a.jobs) as ex:
        for name, st, sec, size in ex.map(lambda n: run_one(cmd, n, simdir, logdir, 2400, 240), jobs):
            bad += st.startswith("FAILED")
            print(f"{st:10s} {name} {sec:.0f} s {size / 1e6:.1f} MB", flush=True)
            if st == "ok":
                rt.write(f"{name},{dur[re.sub(r'_(base|jain|dnh)_s[0-9]+$', '', name)]},{a.jobs},{sec:.1f},{size}\n")
    print(f"done in {time.time() - t0:.0f} s, failed: {bad}")
    sys.exit(bad > 0)


if __name__ == "__main__":
    main()
