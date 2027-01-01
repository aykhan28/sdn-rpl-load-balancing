#!/usr/bin/env python3
"""Check of the count-based energy model against the receive counters logged in Phase 2 (STAT ru/rb/ro).

The model (energy_model.py, unchanged) books receptions from what the senders logged: a data frame of node n
is received by its parent at that time, RPL frames as broadcasts by every neighbour, a node's own echoes,
commands and downward forwards from its own counters, and overhearing from the neighbours' unicast frames.
Phase 2 added what each client actually received (CSMA, radio on): ru unicast frames addressed to it,
rb broadcast frames, ro unicast frames for another node that its radio decoded.

  energy_rx_check.py runs --logs DIR --sims DIR --out-nodes CSV --out-runs CSV [--jobs 4] [--match RE]

out-nodes: per run and client, estimated vs counted frames in the run's analysis window (same windows as the model).
out-runs:  per run, lifetime with the model's receptions (params default) and with counted receptions
           ("measured": receptions and ACKs of each client from its own ru/rb counters, overhearing from ro
           times the LPL wake probability); every other cost and all parameters as in the default set.
"""
import argparse, csv, glob, os, re, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import energy_model as EM

RX = re.compile(r" ru=(\d+),(\d+) rb=(\d+),(\d+) ro=(\d+),(\d+)")


def parse_rx(log):
    rx = defaultdict(list)             # node -> [(t, [ruf, rub, rbf, rbb, rof, rob])]
    with open(log, errors="replace") as f:
        for line in f:
            if "\tSTAT src=" in line:
                m, r = EM.STAT.match(line), RX.search(line)
                if m and r:
                    rx[int(m.group(4))].append((float(m.group(6)), [int(x) for x in r.groups()]))
    return rx


def rx_delta(rows, t0, t1):
    tot = [0] * 6
    for (ta, a), (tb, b) in zip(rows, rows[1:]):
        if ta >= t0 - 1e-6 and tb <= t1 + 1e-6:
            tot = [x + (y - z) for x, y, z in zip(tot, b, a)]
    return tot


def estimates(stat, par, act, nb, t0, t1):
    """Frames the model assumes each node receives (no LPL weighting): intended unicasts, broadcasts,
    and neighbours' unicast frames (the input of its overhearing term)."""
    eu, eb, en = defaultdict(float), defaultdict(float), defaultdict(float)
    for n in stat:
        for ta, tb, dsrx, df, db in EM.deltas(stat[n], t0, t1):
            mid = (ta + tb) / 2
            for c in range(5):
                k = df[c]
                if k <= 0:
                    continue
                if c == 2:                                 # RPL: broadcast (default model)
                    for m in nb.get(n, []):
                        eb[m] += k
                    continue
                dst = EM.parent_at(par.get(n, []), mid) if c in (0, 4) else None
                if dst:
                    eu[dst] += k
                for m in nb.get(n, []):
                    if m != dst:
                        en[m] += k
            eu[n] += dsrx + sum(1 for t in act.get(n, []) if ta < t <= tb) + df[1] + df[3]
    return eu, eb, en


def measured_model(stat, par, act, nb, t0, t1, rx, P):
    """energy_model.model with the receive side of each client taken from its own counters."""
    tw = 1.0 / P["ccr"]
    rxt, txt = defaultdict(float), defaultdict(float)
    D = {n: EM.deltas(stat[n], t0, t1) for n in stat}
    span = {n: sum(d[1] - d[0] for d in D[n]) for n in stat}
    if not any(span.values()):
        return None
    T = max(span.values())
    for n in stat:                                   # transmit side: unchanged
        for ta, tb, dsrx, df, db in D[n]:
            tpkt = [((db[c] / df[c]) + EM.PHY_EXTRA) * EM.BYTE_T if df[c] > 0 else 0.0 for c in range(5)]
            for c in range(5):
                k = df[c]
                if k <= 0:
                    continue
                if c == 2 and P["rpl_bcast"]:
                    txt[n] += k * (tw + tpkt[c])
                    continue
                txt[n] += k * ((tpkt[c] + P["pl_guard"]) if P["phase_lock"] else (tw / 2 + tpkt[c]))
                rxt[n] += k * 0.5e-3
        if n in rx:                                  # receive side: counted
            ruf, rub, rbf, rbb, rof, rob = rx_delta(rx[n], t0, t1)
            tp = lambda f, b: ((b / f) + EM.PHY_EXTRA) * EM.BYTE_T if f > 0 else 0.0
            rxt[n] += ruf * 1.5 * tp(ruf, rub); txt[n] += ruf * EM.ACK_T
            rxt[n] += rbf * 1.5 * tp(rbf, rbb)
            if P["overhear"]:
                to = tp(rof, rob)
                d = (to + P["pl_guard"]) if P["phase_lock"] else (tw / 2 + to)
                rxt[n] += rof * min(1.0, d * P["ccr"]) * P["t_oh_pkts"] * to
    res = {}
    for n in stat:
        Tn = span[n] or T
        on_rx = rxt[n] + P["ccr"] * P["t_check"] * Tn
        fr, ft = min(1.0, on_rx / Tn), min(1.0, txt[n] / Tn)
        res[n] = P["i_sleep"] + fr * P["i_rx"] + ft * P["i_tx"] + min(1.0, fr + ft) * P["i_mcu"]
    return res


def run_one(args):
    log, sims, force = (args + (None,))[:3]
    name = os.path.basename(log)[:-4]
    csc = f"{sims}/{name}.csc"
    if not os.path.exists(csc):
        return [], []
    pos, nb = EM.geometry(csc)
    stat, par, act, ev = EM.parse(log)
    rx = parse_rx(log)
    tend = max((r[-1][0] for r in stat.values() if r), default=0)
    w, t0, t1 = EM.window(name, ev, tend)
    if force == "late":                              # E-F reference: base of E-A over 450-890 s
        w, t0, t1 = "late", 450.0, 890.0
    eu, eb, en = estimates(stat, par, act, nb, t0, t1)
    nodes = []
    for n in sorted(rx):
        if n in (1, 2):
            continue
        ruf, rub, rbf, rbb, rof, rob = rx_delta(rx[n], t0, t1)
        nodes.append(dict(run=name, node=n, est_u=round(eu[n], 1), ru=ruf, est_b=round(eb[n], 1), rb=rbf, nb_uni=round(en[n], 1), ro=rof))
    P = dict(EM.BASE)
    out = EM.model(stat, par, act, nb, t0, t1, P)
    meas = measured_model(stat, par, act, nb, t0, t1, rx, P)
    if out is None or meas is None:
        return nodes, []
    res = out[0]
    cl = [n for n in res if n not in (1, 2)]
    im = max(res[n]["i"] for n in cl); jm = max(meas[n] for n in cl if n in meas)
    nm = max(cl, key=lambda n: res[n]["i"]); nmm = max((n for n in cl if n in meas), key=lambda n: meas[n])
    run = dict(run=name, scenario=re.sub(r"_s\d+$", "", name) + (f"@{force}" if force else ""), seed=int(re.search(r"_s(\d+)$", name).group(1)), window=w,
               life_model=P["battery_mah"] / im / 24.0, life_measured=P["battery_mah"] / jm / 24.0,
               node_max_model=nm, node_max_measured=nmm)
    return nodes, [run]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["runs"])
    ap.add_argument("--logs", required=True); ap.add_argument("--sims", required=True)
    ap.add_argument("--out-nodes", required=True); ap.add_argument("--out-runs", required=True)
    ap.add_argument("--jobs", type=int, default=4); ap.add_argument("--match", default="")
    ap.add_argument("--force-window", default=None, choices=[None, "late"])
    a = ap.parse_args()
    logs = sorted(l for l in glob.glob(a.logs + "/*.log") if re.search(a.match, os.path.basename(l)))
    N, R = [], []
    with ProcessPoolExecutor(a.jobs) as ex:
        for i, (n, r) in enumerate(ex.map(run_one, [(l, a.sims, a.force_window) for l in logs], chunksize=8)):
            N += n; R += r
            if (i + 1) % 500 == 0:
                print(f"{i + 1}/{len(logs)}", flush=True)
    for path, rows in ((a.out_nodes, N), (a.out_runs, R)):
        with open(path, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(len(N), "node rows,", len(R), "run rows")


if __name__ == "__main__":
    main()
