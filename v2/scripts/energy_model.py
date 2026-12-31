#!/usr/bin/env python3
"""Count-based energy model for the CSMA runs (docs/ENERGY_MODEL.md).

The simulated MAC keeps the radio on, so measured energy is the same in every arm. This model replays the
frame counts each node logged (STAT lines, every 30 s) through the radio-on costs of a ContikiMAC-style
low-power-listening MAC and returns per-node average current, bottleneck node, network lifetime and
related metrics. It never changes a log and needs no new simulation.

  energy_model.py runs  --logs DIR --sims DIR --out CSV [--jobs 4] [--match REGEX]
      one row per run x window x parameter set
"""
import argparse, csv, glob, math, os, re, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor

# ---------------------------------------------------------------- parameters (defaults = row "default")
BASE = dict(ccr=8.0,            # channel check rate (Hz); wake-up interval Tw = 1/ccr
            t_check=0.5e-3,     # radio on per channel check (s)
            phase_lock=1,       # 1: unicast strobe starts just before the receiver wakes
            pl_guard=2e-3,      # phase-lock strobe: one packet + guard (s)
            rpl_bcast=1,        # RPL-class frames counted as broadcasts (DIO); 0: as unicasts
            overhear=1,         # neighbours that wake during a unicast strobe receive one copy
            t_oh_pkts=1.0,      # overheard copy, in packet times (fast-sleep after the header)
            i_rx=18.8, i_tx=17.4, i_mcu=1.8, i_sleep=0.0051,   # mA: CC2420 RX/TX (0 dBm), MSP430 active, Sky standby
            battery_mah=2600.0, sat_limit=0.5)
SENS = {"default": {},
        "ccr2": dict(ccr=2.0), "ccr4": dict(ccr=4.0), "ccr16": dict(ccr=16.0),
        "nophaselock": dict(phase_lock=0),
        "check0.25ms": dict(t_check=0.25e-3), "check1ms": dict(t_check=1.0e-3),
        "rpl_unicast": dict(rpl_bcast=0),
        "no_overhear": dict(overhear=0), "overhear2": dict(t_oh_pkts=2.0)}
BYTE_T = 32e-6          # 250 kbit/s
PHY_EXTRA = 8           # bytes not in the MAC byte counter: SHR+PHR (6) + FCS (2)
ACK_T = 11 * BYTE_T     # 802.15.4 ACK frame incl. preamble
CLS = ("data", "echo", "rpl", "cmd", "other")
WIN = {"sa": "all", "sx": "all", "sb": "all", "sc": "all", "se": "fail", "sf": "late", "sd": "flips",
       # Phase 2
       "ea": "all", "eb": "all", "ec": "all", "ex": "all", "ab": "all", "ee": "fail", "ef": "late", "ed": "flips"}

STAT = re.compile(r"^(\d+):(\d+)\.(\d+)\tID:(\d+)\t(R?STAT) .*? t=(\d+) (?:.*? srx=(\d+) )?.*? mf=([\d,]+) mb=([\d,]+)")
TEL = re.compile(r"^(\d+):(\d+)\.(\d+)\tID:\d+\tTEL .*?src=(\d+) .*?par=(\d+)")
ACT = re.compile(r"^(\d+):(\d+)\.(\d+)\tID:(\d+)\tACT src=\d+ type=PIN")
EV = re.compile(r"^(\d+):(\d+)\.(\d+)\tID:0\tEVENT (kill|flip|ctrlfail)")
POS = re.compile(r'<pos x="([-\d.eE]+)" y="([-\d.eE]+)"\s*/>\s*</interface_config>\s*<interface_config>\s*'
                 r'org\.contikios\.cooja\.contikimote\.interfaces\.ContikiMoteID\s*<id>(\d+)</id>')


def ts(m):
    return int(m.group(1)) * 60 + int(m.group(2)) + int(m.group(3)) / 1000.0


def geometry(csc):
    s = open(csc).read()
    pos = {int(i): (float(x), float(y)) for x, y, i in POS.findall(s)}
    tx = float(re.search(r"<transmitting_range>([\d.]+)</transmitting_range>", s).group(1))
    nb = {a: [b for b in pos if b != a and math.dist(pos[a], pos[b]) <= tx] for a in pos}
    return pos, nb


def parse(log):
    stat = defaultdict(list)          # node -> [(t, srx, mf[5], mb[5])]
    par = defaultdict(list)           # node -> [(t, parent)]
    act = defaultdict(list)           # node -> [t]
    ev = {}
    with open(log, errors="replace") as f:
        for line in f:
            if "STAT " in line:
                m = STAT.match(line)
                if m:
                    stat[int(m.group(4))].append((float(m.group(6)), int(m.group(7) or 0),
                                                  [int(v) for v in m.group(8).split(",")], [int(v) for v in m.group(9).split(",")]))
            elif "\tTEL " in line:
                m = TEL.match(line)
                if m:
                    par[int(m.group(4))].append((ts(m), int(m.group(5))))
            elif "ACT src=" in line:
                m = ACT.match(line)
                if m:
                    act[int(m.group(4))].append(ts(m))
            elif "EVENT " in line:
                m = EV.match(line)
                if m and m.group(4) not in ev:
                    ev[m.group(4)] = ts(m)
    return stat, par, act, ev


def window(name, ev, tend):
    g = WIN[name[:2]]
    if g == "fail":
        return g, ev.get("kill", 150.0), tend
    if g == "flips":
        return g, ev.get("flip", 150.0), tend
    if g == "late":
        return g, 450.0, 890.0
    return g, 150.0, tend


def parent_at(pl, t):
    p = 0
    for tt, pp in pl:
        if tt > t:
            break
        p = pp
    return p


def deltas(rows, t0, t1):
    """Per-interval counter deltas of STAT rows whose interval ends inside (t0, t1]."""
    out = []
    for (ta, sa, fa, ba), (tb, sb, fb, bb) in zip(rows, rows[1:]):
        if ta >= t0 - 1e-6 and tb <= t1 + 1e-6:
            out.append((ta, tb, sb - sa, [y - x for x, y in zip(fa, fb)], [y - x for x, y in zip(ba, bb)]))
    return out


def model(stat, par, act, nb, t0, t1, P):
    nodes = sorted(stat)
    T = None
    # radio-on time per node (s), split RX / TX
    rx = defaultdict(float); tx = defaultdict(float)
    tw = 1.0 / P["ccr"]
    D = {n: deltas(stat[n], t0, t1) for n in nodes}
    spans = [d[1] - d[0] for n in nodes for d in D[n]]
    if not spans:
        return None
    span = {n: sum(d[1] - d[0] for d in D[n]) for n in nodes}
    T = max(span.values())
    for n in nodes:
        for ta, tb, dsrx, df, db in D[n]:
            tpkt = [((db[c] / df[c]) + PHY_EXTRA) * BYTE_T if df[c] > 0 else 0.0 for c in range(5)]
            mid = (ta + tb) / 2
            for c in range(5):
                k = df[c]
                if k <= 0:
                    continue
                bcast = c == 2 and P["rpl_bcast"]
                if bcast:
                    d_strobe = tw + tpkt[c]
                    tx[n] += k * d_strobe
                    for m in nb.get(n, []):
                        rx[m] += k * 1.5 * tpkt[c]
                    continue
                d_strobe = (tpkt[c] + P["pl_guard"]) if P["phase_lock"] else (tw / 2 + tpkt[c])
                tx[n] += k * d_strobe
                rx[n] += k * 0.5e-3                     # wait for the ACK after each copy
                # intended receiver
                if c == 0:                              # data goes up to the parent at that time
                    dst = parent_at(par.get(n, []), mid)
                    if dst:
                        rx[dst] += k * 1.5 * tpkt[c]
                        tx[dst] += k * ACK_T
                elif c in (1, 3):                       # echo / command: received by a child, booked below
                    dst = None
                else:                                   # rpl as unicast (DAO) or other: up to the parent
                    dst = parent_at(par.get(n, []), mid)
                    if dst:
                        rx[dst] += k * 1.5 * tpkt[c]
                        tx[dst] += k * ACK_T
                if P["overhear"]:
                    p_wake = min(1.0, d_strobe * P["ccr"])
                    for m in nb.get(n, []):
                        if m != dst:
                            rx[m] += k * p_wake * P["t_oh_pkts"] * tpkt[c]
            # downward receptions of this node: its own echoes, its commands and what it forwards down
            down = dsrx + sum(1 for t in act.get(n, []) if ta < t <= tb) + df[1] + df[3]
            tdown = ((db[1] / df[1]) + PHY_EXTRA) * BYTE_T if df[1] > 0 else (4 + 60 + PHY_EXTRA) * BYTE_T
            rx[n] += down * 1.5 * tdown
            tx[n] += down * ACK_T
    res = {}
    for n in nodes:
        Tn = span[n] or T
        idle = P["ccr"] * P["t_check"] * Tn
        on_rx, on_tx = rx[n] + idle, tx[n]
        frac_rx, frac_tx = min(1.0, on_rx / Tn), min(1.0, on_tx / Tn)
        i = P["i_sleep"] + frac_rx * P["i_rx"] + frac_tx * P["i_tx"] + min(1.0, frac_rx + frac_tx) * P["i_mcu"]
        res[n] = dict(i=i, duty=frac_rx + frac_tx, txfrac=on_tx / Tn)
    # channel occupancy around each node: own + neighbours' strobing time
    occ = {n: (tx[n] + sum(tx[m] for m in nb.get(n, []))) / (span[n] or T) for n in nodes}
    return res, occ, T


def run_one(args):
    log, sims, force = (args + (None,))[:3]
    name = os.path.basename(log)[:-4]
    csc = f"{sims}/{name}.csc"
    if not os.path.exists(csc):
        return []
    pos, nb = geometry(csc)
    stat, par, act, ev = parse(log)
    tend = max((r[-1][0] for r in stat.values() if r), default=0)
    w, t0, t1 = window(name, ev, tend)
    if force == "late":                                  # Phase 2: E-F reference (base of E-A) over 450-890 s
        w, t0, t1 = "late", 450.0, 890.0
    roots = {1, 2}
    if w == "fail":
        roots = {1, 2}                                   # the dead root has no STAT after the kill anyway
    got = sum(1 for n, l in par.items() for t, p in l if t0 < t <= t1)
    rows = []
    for sname, over in SENS.items():
        P = {**BASE, **over}
        out = model(stat, par, act, nb, t0, t1, P)
        if out is None:
            continue
        res, occ, T = out
        cl = {n: v for n, v in res.items() if n not in roots}
        if not cl:
            continue
        imax_n = max(cl, key=lambda n: cl[n]["i"])
        imax = cl[imax_n]["i"]
        cur = [v["i"] for v in cl.values()]
        jainE = sum(cur) ** 2 / (len(cur) * sum(c * c for c in cur))
        e_tot = sum(cur) * 3.0 * T / 1000.0              # J over the window (3 V)
        hop1 = [cl[n]["i"] for n in cl if any(r in nb.get(n, []) for r in roots)]
        rows.append(dict(run=name, scenario=re.sub(r"_s\d+$", "", name) + (f"@{force}" if force else ""), seed=int(re.search(r"_s(\d+)$", name).group(1)),
                         window=w, t0=round(t0, 1), t1=round(t1, 1), params=sname,
                         i_max=imax, node_max=imax_n, life_days=P["battery_mah"] / imax / 24.0,
                         i_mean=sum(cur) / len(cur), jain_E=jainE, e_total_J=e_tot, got=got,
                         e_per_pkt_mJ=(1000.0 * e_tot / got) if got else None,
                         i_hop1=(sum(hop1) / len(hop1)) if hop1 else None,
                         duty_max=max(v["duty"] for v in cl.values()),
                         occ_max=max(occ[n] for n in cl), sat=int(max(occ[n] for n in cl) > P["sat_limit"])))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["runs"])
    ap.add_argument("--logs", required=True); ap.add_argument("--sims", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--jobs", type=int, default=4); ap.add_argument("--match", default="")
    ap.add_argument("--force-window", default=None, choices=[None, "late"], help="window for every run; scenario gets @late")
    a = ap.parse_args()
    logs = sorted(l for l in glob.glob(a.logs + "/*.log") if re.search(a.match, os.path.basename(l)))
    rows = []
    with ProcessPoolExecutor(a.jobs) as ex:
        for i, r in enumerate(ex.map(run_one, [(l, a.sims, a.force_window) for l in logs], chunksize=4)):
            rows += r
            if (i + 1) % 100 == 0:
                print(f"{i + 1}/{len(logs)}", flush=True)
    if not rows:
        sys.exit("no rows")
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    print(len(rows), "rows ->", a.out)


if __name__ == "__main__":
    main()
