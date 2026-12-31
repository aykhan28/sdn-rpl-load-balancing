#!/usr/bin/env python3
"""Log analysis: results/logs/<scenario>_s<seed>.log -> tables (CSV/MD) and figures (PNG).
Usage: python3 analyze.py [--logs DIR] [--out DIR] [--all] [--no-fig]

Metric definitions (Phase 1):
  J        Jain index of the DELIVERED root loads (the controller's view; biased towards 1 under loss)
  J_off    Jain index of the OFFERED root loads (packets sent, by the root of the DAG used). Logs older
           than Phase 1 have no per-root counter: a lost packet is then assigned to the root of the next
           delivered packet of the same node.
  PDR      distinct sequence numbers delivered / (sent + suppressed because no root was reachable), by send time, no
           clipping. Packets sent in the last DRAIN seconds of a run are excluded (may still be in flight).
  dup      deliveries beyond the first one of the same sequence number
  Energy is NOT reported: CSMA keeps the radio on, so the former power value was the constant
  3 V x (1.8 + 18.8) mA = 61.8 mW and carried no information. TX airtime is reported instead.
"""
import argparse, csv, glob, math, os, re
from collections import defaultdict
from multiprocessing import Pool
from statistics import mean, median, stdev
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

V2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOK, BIN = 0.90, 60.0     # balance threshold, Jain bin width (s)
DRAIN = 10.0              # s, see PDR above
TEL_BYTES = 12            # telemetry bytes in the 20-byte payload (the rest: sequence number, timestamp)
CLASSES = ("data", "echo", "rpl", "cmd", "other")
LISTS = ("st", "mq", "mn", "mc", "mf", "mb")

def tsec(s):
    m = re.match(r"(\d+):(\d+)\.(\d+)", s)
    return int(m.group(1)) * 60 + int(m.group(2)) + int(m.group(3)) / 1000.0

def kv(s):
    o = {}
    for w in s.split()[1:]:
        if "=" in w:
            k, v = w.split("=", 1)
            o[k] = int(v) if re.fullmatch(r"-?\d+", v) else v
            if k in LISTS and isinstance(o[k], str) and "," in v:
                o[k] = [int(z) for z in v.split(",")]
    return o

def parse(path):
    R = dict(tel=[], stat=defaultdict(list), rstat=defaultdict(list), ctl=[], dec=[], pin=[], ev=[], summ={}, tend=0.0, pintx=[], pinact=[], kill_root=2)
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
            w = re.search(r"cmd=PINA? (\d+) (\d+)", msg)     # PINA: Phase-2 PIN with in-band ACK
            R["pintx"].append((t, int(w.group(1)), int(w.group(2))))
        elif msg.startswith("ACT ") and "type=PIN" in msg:
            d = kv(msg)
            R["pinact"].append((t, d["src"], d["par"], d["hold"], d["res"]))
        elif msg.startswith("EVENT "):
            R["ev"].append((t, msg.split()[1]))
            if msg.startswith("EVENT kill"):
                R["kill_root"] = kv(msg)["root"]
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
    """Event-driven windows. 'post' starts after the transient, 'fail' includes it."""
    dur = R["tend"]
    k, f, c = ev_time(R, "kill"), ev_time(R, "flip"), ev_time(R, "ctrlfail")
    if k is not None:
        return [("pre", 150, k), ("post", k + 120, dur), ("fail", k, dur)]
    if c is not None:
        return [("pre", 150, c), ("ctrl", c, dur)]
    if f is not None:
        return [("pre", 150, f), ("post", f + 90, dur), ("flips", f, dur)]
    return [("all", 150, dur)]

def at(ss, get, t):
    """Counter value at time t: linear interpolation between STAT samples (0 at t = 0)."""
    t0, v0 = 0.0, 0.0
    for s in ss:
        if s["t"] >= t:
            v = get(s)
            return v0 + (v - v0) * (t - t0) / (s["t"] - t0) if s["t"] > t0 else v
        t0, v0 = s["t"], get(s)
    return v0

def pdr(R, t0, t1):
    """(PDR %, sent, distinct delivered, suppressed) for packets SENT in [t0, t1 - DRAIN if t1 is the end of the run)."""
    te = min(t1, R["tend"] - DRAIN)
    sent = got = miss = 0
    for n, ss in R["stat"].items():
        a, b = math.ceil(at(ss, lambda s: s["stx"], t0)), math.floor(at(ss, lambda s: s["stx"], te))
        seen = {d["seq"] for d in R["by_src"][n] if a <= d["seq"] < b}
        sent += max(0, b - a); got += len(seen)
        miss += at(ss, lambda s: s["miss"], te) - at(ss, lambda s: s["miss"], t0)
    return (100.0 * got / (sent + miss) if sent + miss > 0 else float("nan")), sent, got, miss

def offered(R, t0, t1):
    """Packets sent per root (1, 2) in the window."""
    o = [0.0, 0.0]
    for n, ss in R["stat"].items():
        if "st" in ss[0]:
            for i in (0, 1):
                o[i] += at(ss, lambda s: s["st"][i], t1) - at(ss, lambda s: s["st"][i], t0)
            continue
        a, b = math.ceil(at(ss, lambda s: s["stx"], t0)), math.floor(at(ss, lambda s: s["stx"], t1))
        cur = a
        ds = sorted({d["seq"]: d["root"] for d in R["by_src"][n] if a <= d["seq"] < b}.items())
        for q, root in ds:
            o[root - 1] += q + 1 - cur; cur = q + 1
        if ds:
            o[ds[-1][1] - 1] += b - cur
    return o

def mac_totals(R, key, t0, t1):
    """Per-class counter increase in the window, clients and roots; None for logs without the counters."""
    c, ro = [0.0] * 5, [0.0] * 5
    for grp, acc in ((R["stat"], c), (R["rstat"], ro)):
        for ss in grp.values():
            if key not in ss[0]:
                return None, None
            for i in range(5):
                acc[i] += at(ss, lambda s: s[key][i], t1) - at(ss, lambda s: s[key][i], t0)
    return c, ro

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
    M["PDR"], M["sent"], M["got"], M["miss"] = pdr(R, t0, t1)
    M["dup"] = len(tel) - len({(d["src"], d["seq"]) for d in tel})
    # counter-based rates end at the last STAT sample, not at the end of the run
    tc = max(min(t1, median(ss[-1]["t"] for ss in R["stat"].values())), t0 + 1)
    TC = tc - t0
    o = offered(R, t0, tc)
    M.update(o1=o[0] / TC, o2=o[1] / TC, J_off=jain(*o))
    ok = [d["dly"] for d in tel if d["dly"] >= 0]
    M["delay_ms"] = mean(ok) if ok else float("nan")
    M["hop"] = mean(d["hop"] for d in tel) if tel else float("nan")
    # queue drops at the clients (all classes, as carried in the telemetry) and control packets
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
    # per-class MAC counters: drops split by cause, bytes on air summed over all hops and retries
    nan = float("nan")
    cq, rq = mac_totals(R, "mq", t0, tc)
    if cq is not None:
        cn, rn = mac_totals(R, "mn", t0, tc); cc, rc = mac_totals(R, "mc", t0, tc)
        cf, rf = mac_totals(R, "mf", t0, tc); cb, rb = mac_totals(R, "mb", t0, tc)
        for i, nm in enumerate(CLASSES):
            M["qf_" + nm] = cq[i] + rq[i]
            M["na_" + nm] = cn[i] + rn[i]
            M["cl_" + nm] = cc[i] + rc[i]
            M["air_" + nm] = (cb[i] + rb[i]) / TC
        M["qf_root"] = sum(rq)
        # data packets lost without a MAC drop (e.g. forwarder without a route); negative: a frame was
        # delivered although its last ACK was lost
        M["loss_res"] = M["sent"] - M["got"] - sum(M[k + "_data"] for k in ("qf", "na", "cl"))
        M["B_tel"] = TEL_BYTES * (cf[0] + rf[0]) / TC
        M["B_ctl"] = M["air_rpl"] + M["air_cmd"] + M["B_tel"]
        M["sw"] = sum(at(ss, lambda s: s["sw"], t1) - at(ss, lambda s: s["sw"], t0) for ss in R["stat"].values())
    else:
        for nm in CLASSES:
            M.update({"qf_" + nm: nan, "na_" + nm: nan, "cl_" + nm: nan, "air_" + nm: nan})
        M.update(qf_root=nan, loss_res=nan, B_tel=nan, B_ctl=nan)
        M["sw"] = sum(at(ss, lambda s: s["sw"], t1) - at(ss, lambda s: s["sw"], t0) for ss in R["stat"].values())
    # radio: share of time transmitting (mean and maximum over the clients), share of time on
    tx, on = [], []
    for n, ss in R["stat"].items():
        e, l = delta(ss, "etx", t0, t1), delta(ss, "erx", t0, t1)
        if e:
            w = (e[2] - e[1]) * ss[-1]["es"]
            tx.append(100 * e[0] / w); on.append(100 * (e[0] + l[0]) / w)
    M.update(txair=mean(tx) if tx else nan, txair_max=max(tx) if tx else nan, radio_on=mean(on) if on else nan)
    return M

def run_metrics(scen, R, extra_win=()):
    out = {}
    sw = 0
    for n, ds in R["by_src"].items():
        # by sequence number: packets that overtake each other under congestion would fake extra changes
        seq = [(d["dag"], d["par"]) for d in sorted(ds, key=lambda d: d["seq"])]
        sw += sum(1 for a, b in zip(seq, seq[1:]) if a != b)
    tx = [p for p in R["pintx"] if p[0] <= R["tend"] - 5]
    ackd = 0
    for i, (t, c, a) in enumerate(tx):
        lim = min([u[0] for u in tx[i + 1:] if u[1] == c][:1] + [t + 30])
        ackd += any(t <= x[0] < lim and x[1] == c and x[2] == a for x in R["pinact"])
    # leases confirmed by the node: share of its TEL samples on the pinned parent with ETX > 8 (128 = MRHOF limit)
    n_on = n_over = 0
    seen = set()
    for t, c, par, hold, res in R["pinact"]:
        if res >= 0:
            for d in R["by_src"][c]:
                if t <= d["t"] < t + hold and d["par"] == par and (c, d["seq"]) not in seen:
                    seen.add((c, d["seq"])); n_on += 1; n_over += d["etx"] > 128
    extra = dict(pin_etx=100.0 * n_over / n_on if n_on else None, pin_deliv=100.0 * ackd / len(tx) if tx else None, switches=sw, sdn_moves=len(R["dec"]), pins=len(R["pin"]),
                 conv_init=conv_time(R, 150, ev_time(R, "flip") or ev_time(R, "kill") or R["tend"], need_drop=False))
    f = ev_time(R, "flip")
    extra["conv_flip"] = conv_time(R, f, R["tend"]) if f else None
    c = ev_time(R, "ctrlfail")
    if c:
        # Lease expiry: how long after it does a pinned node leave the pinned parent?
        last = {}
        for t, n, par, hold, res in R["pinact"]:
            if res >= 0:
                last[n] = (t + hold, par)
        act = {n: v for n, v in last.items() if v[0] > c}
        back = []
        for n, (te, par) in act.items():
            first = next((d["t"] for d in R["by_src"][n] if d["t"] >= te and d["par"] != par), None)
            if first is not None:
                back.append(first - te)
        extra.update(pin_at_fail=len(act), pin_left=len(back), pin_left_med=median(back) if back else None)
    k = ev_time(R, "kill")
    if k:
        KR, SR = R["kill_root"], 3 - R["kill_root"]
        pre = {}
        for n, ds in R["by_src"].items():
            p = [d for d in ds if d["t"] < k]
            if p and p[-1]["root"] == KR:
                pre[n] = True
        tm = []
        for n in pre:
            first = next((d["t"] for d in R["by_src"][n] if d["t"] > k and d["root"] == SR), None)
            tm.append(first - k if first is not None else None)
        got = [v for v in tm if v is not None]
        extra["mig_n"] = len(got)
        extra["mig_all"] = len(pre)
        extra["mig_max"] = max(got) if got else None
        extra["mig_frac"] = 100.0 * len(got) / len(pre) if pre else None
        extra["mig_med"] = median(got) if got else None
        extra["fail_detect"] = R["summ"].get("fail_detect") if R["summ"].get("fail_detect", -1) != -1 else None
    for lab, t0, t1 in windows(scen, R) + [(n, a, min(b, R["tend"])) for n, a, b in extra_win]:
        out[lab] = dict(window_metrics(R, t0, t1), **extra)
    return out

def agg(vals):
    v = [x for x in vals if x is not None and not (isinstance(x, float) and math.isnan(x))]
    if not v:
        return None, None, 0
    return mean(v), (stdev(v) if len(v) > 1 else 0.0), len(v)

WCOLS = [("x1", "R1 delivered (pkt/s)", 2), ("x2", "R2 delivered (pkt/s)", 2), ("J", "Jain delivered", 3),
         ("o1", "R1 offered (pkt/s)", 2), ("o2", "R2 offered (pkt/s)", 2), ("J_off", "Jain offered", 3),
         ("PDR", "PDR (%)", 2), ("dup", "duplicates", 1), ("delay_ms", "delay (ms)", 0), ("hop", "hop", 2),
         ("sw", "parent switches", 1), ("ctrl_pm", "control (pkt/min)", 1), ("B_ctl", "control on air (B/s)", 1),
         ("qdrop", "client queue drops", 1), ("txair", "TX airtime mean (%)", 3), ("txair_max", "TX airtime max (%)", 3),
         ("radio_on", "radio on (%)", 1)]
DCOLS = [("qf_data", "queue: data", 1), ("qf_echo", "queue: echo", 1), ("qf_rpl", "queue: RPL", 1), ("qf_cmd", "queue: cmd", 1),
         ("qf_other", "queue: other", 1), ("qf_root", "queue: at roots", 1), ("loss_res", "data lost outside the MAC", 0),
         ("na_data", "no ACK: data", 1), ("na_echo", "no ACK: echo", 1), ("na_rpl", "no ACK: RPL", 1), ("na_cmd", "no ACK: cmd", 1),
         ("cl_data", "busy channel: data", 1), ("cl_echo", "busy channel: echo", 1), ("cl_rpl", "busy channel: RPL", 1), ("cl_cmd", "busy channel: cmd", 1),
         ("air_data", "air data (B/s)", 1), ("air_echo", "air echo (B/s)", 1), ("air_rpl", "air RPL (B/s)", 1),
         ("air_cmd", "air cmd (B/s)", 2), ("air_other", "air other (B/s)", 2), ("B_tel", "air telemetry (B/s)", 1)]
RCOLS = [("switches", "parent changes seen in TEL", 1), ("sdn_moves", "SDN decisions", 1), ("pins", "PIN commands (renewals incl.)", 1),
         ("pin_deliv", "PIN delivered (%)", 1), ("pin_etx", "pinned samples with ETX > 8 (%)", 2),
         ("conv_init", "initial balance (s)", 0), ("conv_flip", "balance after flip (s)", 0),
         ("mig_frac", "nodes moved to surviving root (%)", 0), ("mig_max", "last node moved (s)", 0), ("mig_med", "median move (s)", 0),
         ("pin_at_fail", "leases alive at controller failure", 1), ("pin_left", "of these: left the pinned parent after expiry", 1),
         ("pin_left_med", "median time from expiry to leaving (s)", 0)]
ACOLS = WCOLS + DCOLS
COLS = ACOLS + RCOLS + [("sent", "sent", 0), ("got", "got", 0), ("miss", "miss", 0)]
KNOWN = {"s1_base", "s2_sdn", "s3_base_flip", "s3_sdn_flip", "s4_base_kill", "s4_sdn_kill"}

def fmt(m, s, n, nd, N):
    if m is None:
        return "-"
    base = f"{m:.{nd}f}" + (f" ± {s:.{nd}f}" if N > 1 else "")
    return base + (f" ({n}/{N})" if n < N else "")

def job(a):
    """One log -> metrics only (the parsed log is dropped, so large matrices fit into memory)."""
    f, scen, xw = a
    R = parse(f)
    return run_metrics(scen, R, xw) if R["summ"] else None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--logs", default=V2 + "/results/logs")
    ap.add_argument("--out", default=V2 + "/results/analysis")
    ap.add_argument("--all", action="store_true", help="include tagged and other scenario names")
    ap.add_argument("--no-fig", action="store_true", help="tables only")
    ap.add_argument("--match", default="", help="regular expression on the log name")
    ap.add_argument("--jobs", type=int, default=1, help="parallel parsers; only with --no-fig")
    ap.add_argument("--window", nargs="*", default=[], help="extra windows NAME:T0:T1 (s) for every run")
    a = ap.parse_args()
    xw = [(w.split(":")[0], float(w.split(":")[1]), float(w.split(":")[2])) for w in a.window]
    os.makedirs(a.out, exist_ok=True)
    runs = defaultdict(dict)
    todo = []
    for f in sorted(glob.glob(a.logs + "/*_s[0-9]*.log")):
        m = re.match(r"(.+)_s(\d+)\.log$", os.path.basename(f))
        if not re.search(a.match, os.path.basename(f)):
            continue
        if not a.all and m.group(1) not in KNOWN:
            print("EXCLUDED (unknown scenario):", os.path.basename(f))
            continue
        todo.append((f, m.group(1), int(m.group(2))))
    if a.no_fig:
        with Pool(a.jobs) as pool:
            res = pool.map(job, [(f, sc, xw) for f, sc, _ in todo], chunksize=1)
    else:
        res = [(R, run_metrics(sc, R, xw)) if R["summ"] else None for R, sc in ((parse(f), sc) for f, sc, _ in todo)]
    for (f, sc, seed), v in zip(todo, res):
        if v is None:
            print("SKIPPED (no SUMMARY, run unfinished):", os.path.basename(f))
        else:
            runs[sc][seed] = (None, v) if a.no_fig else v
    if not runs:
        raise SystemExit("no log found: " + a.logs)

    # --- tablo ---
    ORDER = {"all": 0, "pre": 1, "post": 2, "fail": 3, "ctrl": 3, "flips": 3}
    rows, table, rtable = [], {}, {}
    for scen in sorted(runs):
        labs = sorted({l for s_ in runs[scen].values() for l in s_[1]}, key=lambda l: ORDER.get(l, 9))
        for lab in labs:
            per = {s_: runs[scen][s_][1][lab] for s_ in sorted(runs[scen]) if lab in runs[scen][s_][1]}
            table[f"{scen}:{lab}"] = {c: agg([per[s_].get(c) for s_ in per]) for c, _, _ in ACOLS}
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
    lines = (md(WCOLS, table, "scenario:window") + ["", "MAC drops (clients and roots) and bytes on air by class", ""] +
             md(DCOLS, table, "scenario:window") + [""] + md(RCOLS, rtable, "scenario (run level)"))
    note = ("\n\nCell: mean ± std (n/N: seeds with a value). '-': not measured or not applicable. Definitions: header of "
            "scripts/analyze.py. Energy: not measured (radio always on under CSMA; the former 61.8 mW was a constant). "
            "Windows: 'post' starts 120 s after a root failure (90 s after a flip); 'fail'/'ctrl'/'flips' start at the event.\n")
    open(a.out + "/summary.md", "w").write("\n".join(lines) + note)
    print("\n".join(lines))
    print(f"\nwritten: {a.out}/per_seed.csv, summary.md")

    if a.no_fig:
        return
    # --- figure 1: Jain(t) ---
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
    cw = {c: (c, t, nd) for c, t, nd in ACOLS}
    cr = {c: (c, t, nd) for c, t, nd in RCOLS}
    bars([cw[c] for c in ("x1", "x2", "J")], table, "fig_root_load.png", 3)
    bars([cw[c] for c in ("PDR", "delay_ms", "hop", "qdrop", "ctrl_pm", "txair", "J_off")], table, "fig_metrics.png", 4)
    bars([cr[c] for c in ("conv_init", "conv_flip", "mig_frac", "mig_max", "switches", "pins")], rtable, "fig_convergence.png", 3)
    print("grafikler: fig_jain_time.png, fig_root_load.png, fig_metrics.png, fig_convergence.png")

if __name__ == "__main__":
    main()
