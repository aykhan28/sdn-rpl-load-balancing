#!/usr/bin/env python3
"""Phase 1 hypothesis checks (a-e) on the archived logs. Reads logs only; runs no simulation.

Usage: log_checks.py [--logs DIR] [--csc FILE] > report.md
"""
import argparse, glob, math, os, re
import xml.etree.ElementTree as ET
from collections import defaultdict
from statistics import mean, median

V2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ETX_LIMIT = 128      # MRHOF MAX_LINK_METRIC = 1024, telemetry carries metric >> 3
ACT_WINDOW = 30.0    # s; a PIN counts as confirmed if its ACT appears before this or before the next PIN
JAIN = ["s2_sdn_x45", "s2_sdn_x50", "s2_sdn_x60", "s2_sdn_x50i50", "s2_sdn_x80i50"]
DNH = ["s2_sdn_x45dnh3", "s2_sdn_x50dnh3", "s2_sdn_x60dnh3", "s2_sdn_x80i50dnh"]
BASE = {"x45": "s1_base_x45", "x50": "s1_base_x50", "x60": "s1_base_x60",
        "x50i50": "s1_base_x50i50", "x80i50": "s1_base_x80i50"}


def kv(s):
    o = {}
    for w in s.split()[1:]:
        if "=" in w:
            k, v = w.split("=", 1)
            o[k] = int(v) if re.fullmatch(r"-?\d+", v) else v
    return o


def load(path):
    ev = []
    for n, line in enumerate(open(path, errors="ignore"), 1):
        p = line.rstrip("\n").split("\t", 2)
        m = re.match(r"(\d+):(\d+)\.(\d+)$", p[0])
        if len(p) < 3 or not m:
            continue
        ev.append((int(m[1]) * 60 + int(m[2]) + int(m[3]) / 1000, p[2], n))
    return ev


def runs(logs, scen):
    r = {}
    for f in glob.glob(f"{logs}/{scen}_s[0-9]*.log"):
        m = re.fullmatch(re.escape(scen) + r"_s(\d+)\.log", os.path.basename(f))
        if m:
            r[int(m[1])] = load(f)
    return dict(sorted(r.items()))


def pins(ev):
    """[(t_tx, node, target, hold, t_act or None, res)]; ACT matched per node and target in time order."""
    tx, act = [], defaultdict(list)
    for t, m, _ in ev:
        if m.startswith("TX ") and "cmd=PIN" in m:
            w = m.split("cmd=PIN ")[1].split()
            tx.append((t, int(w[0]), int(w[1]), int(w[2])))
        elif m.startswith("ACT ") and "type=PIN" in m:
            d = kv(m)
            act[d["src"]].append((t, d["par"], d["res"]))
    out = []
    end = ev[-1][0]
    tx = [u for u in tx if u[0] <= end - 5]     # censored: no time left to observe the ACT
    for i, (t, c, a, h) in enumerate(tx):
        nxt = next((u[0] for u in tx[i + 1:] if u[1] == c), math.inf)
        hit = next((x for x in act[c] if t <= x[0] < min(nxt, t + ACT_WINDOW) and x[1] == a), None)
        out.append((t, c, a, h, hit[0] if hit else None, hit[2] if hit else None))
    return out


def pct(a, b):
    return f"{100 * a / b:.1f}" if b else "-"


def positions(csc):
    pos = {}
    for mote in ET.parse(csc).getroot().iter("mote"):
        x = y = i = None
        for ic in mote.findall("interface_config"):
            if ic.find("pos") is not None:
                x, y = float(ic.find("pos").get("x")), float(ic.find("pos").get("y"))
            elif ic.find("x") is not None:
                x, y = float(ic.findtext("x")), float(ic.findtext("y"))
            if ic.find("id") is not None:
                i = int(ic.findtext("id"))
        if i is not None and x is not None:
            pos[i] = (x, y)
    return pos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--logs", default=V2 + "/results/legacy-2026-12/logs")
    ap.add_argument("--csc", default=V2 + "/sims/tr_tpl.csc")
    a = ap.parse_args()

    print("## a) PIN delivery (TX cmd=PIN matched with the node's ACT)\n")
    print("| scenario | runs | PIN sent | ACT | ACT % | first PIN of a DEC: ACT/sent | renewals: ACT/sent | per-run ACT % (min-max) | res=0 | res=1 | res<0 | runs of >=3 missed in a row |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for grp in (["s2_sdn"], JAIN, DNH):
        tot = [0, 0]
        for sc in grp:
            R = runs(a.logs, sc)
            P = {s: pins(ev) for s, ev in R.items()}
            allp = [p for v in P.values() for p in v]
            first = ren = fa = ra = streaks = 0
            for s, v in P.items():
                dec = [(t, kv(m)["node"]) for t, m, _ in R[s] if m.startswith("DEC ")]
                miss = defaultdict(int)
                for p in v:
                    isf = any(0 <= p[0] - t < 5 and n == p[1] for t, n in dec)
                    first += isf; ren += not isf
                    if p[4] is not None:
                        fa += isf; ra += not isf; miss[p[1]] = 0
                    else:
                        miss[p[1]] += 1
                        streaks += miss[p[1]] == 3
            ok = [p for p in allp if p[4] is not None]
            tot[0] += len(ok); tot[1] += len(allp)
            pr = [100 * sum(p[4] is not None for p in v) / len(v) for v in P.values() if v]
            print(f"| {sc} | {len(R)} | {len(allp)} | {len(ok)} | {pct(len(ok), len(allp))} | {fa}/{first} | {ra}/{ren} | "
                  f"{min(pr):.0f}-{max(pr):.0f} | {sum(p[5] == 0 for p in ok)} | {sum(p[5] == 1 for p in ok)} | "
                  f"{sum(p[5] < 0 for p in ok)} | {streaks} |")
        print(f"| **group total** | | {tot[1]} | {tot[0]} | {pct(*tot)} | | | | | | | |")

    print("\n## b) S4: PINs sent through R1 after the R2 kill\n")
    pos = positions(a.csc)
    near = {i for i in pos if i > 2 and math.dist(pos[i], pos[1]) <= 50.0}
    print(f"Nodes within the 50 m transmission range of R1: {sorted(near)}; of R2: "
          f"{sorted(i for i in pos if i > 2 and math.dist(pos[i], pos[2]) <= 50.0)}; "
          f"R1-R2 distance {math.dist(pos[1], pos[2]):.1f} m.\n")
    print("| run | kill t | FAIL_DETECT t | PINs (node>parent @ s after kill, ACT res) | first DAG-1 TEL per target (s after kill) | ACT from | ACT nodes in R1 range | no-ACT nodes in R1 range |")
    print("|---|---|---|---|---|---|---|---|")
    for sc in ("s4_sdn_kill", "s4_sdn_kill_bn1", "s4_sdn_kill_dnh3"):
        for s, ev in runs(a.logs, sc).items():
            k = next(t for t, m, _ in ev if m.startswith("EVENT kill"))
            fd = next((t for t, m, _ in ev if m.startswith("FAIL_DETECT")), None)
            P = [p for p in pins(ev) if p[0] >= k]
            first = {}
            for t, m, _ in ev:
                if m.startswith("TEL root=1") and t > k:
                    first.setdefault(kv(m)["src"], t - k)
            ok = sorted({p[1] for p in P if p[4] is not None}); no = sorted({p[1] for p in P} - set(ok))
            print(f"| {sc}_s{s} | {k:.0f} | {fd:.1f} | {' '.join(f'{p[1]}>{p[2]}@+{p[0] - k:.0f}s,res={p[5]}' for p in P) or '-'} | "
                  f"{' '.join(f'{p[1]}:' + (f'{first[p[1]]:.0f}' if p[1] in first else 'never') for p in P) or '-'} | {ok} | "
                  f"{sorted(set(ok) & near)} | {sorted(set(no) & near)} |")

    print("\n## c) DNH decisions\n")
    print("| scenario | runs | DEC policy=bn same | oth | DEC via jain path | REVERT harm | REVERT hotpath | REVERT stop | KEEP | BNSTOP (runs) | BNRESUME |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for sc in ["s2_sdn_dnh3"] + DNH + ["s2_sdn_x45dr05", "s2_sdn_x45dr10", "s2_sdn_x45dr10q0", "s2_sdn_x50dr05", "s2_sdn_x50dr10", "s2_sdn_x50dr10q0"]:
        R = runs(a.logs, sc)
        c = defaultdict(int); st = 0
        for ev in R.values():
            st += any(m.startswith("BNSTOP") for _, m, _ in ev)
            for _, m, _ in ev:
                w = m.split(" ", 1)[0]
                if w == "DEC":
                    c["bn_" + kv(m)["kind"] if "policy=bn" in m else "jain"] += 1
                elif w == "REVERT":
                    c["rev_" + kv(m)["reason"]] += 1
                elif w in ("KEEP", "BNSTOP", "BNRESUME"):
                    c[w] += 1
        print(f"| {sc} | {len(R)} | {c['bn_same']} | {c['bn_oth']} | {c['jain']} | {c['rev_harm']} | {c['rev_hotpath']} | "
              f"{c['rev_stop']} | {c['KEEP']} | {c['BNSTOP']} ({st}) | {c['BNRESUME']} |")

    print("\n## d) ETX while pinned (telemetry scale: 16 = ETX 1, MRHOF limit 128 = ETX 8)\n")
    print("| scenario | pinned TEL samples on target | etx median | etx p95 | etx max | samples etx>128 | runs with etx>128 | aetx>128 of samples with alternative | ACT leases with no TEL from the node |")
    print("|---|---|---|---|---|---|---|---|---|")
    for sc in ["s2_sdn"] + JAIN + DNH:
        E, over, ro, aover, an, silent = [], 0, 0, 0, 0, 0
        for ev in runs(a.logs, sc).values():
            lease = [(p[4], p[4] + p[3], p[1], p[2]) for p in pins(ev) if p[4] is not None and p[5] >= 0]
            tel = defaultdict(list)
            for t, m, _ in ev:
                if m.startswith("TEL "):
                    d = kv(m); tel[d["src"]].append((t, d))
            seen, hit = set(), 0
            for t0, t1, c, tgt in lease:
                got = [(t, d) for t, d in tel[c] if t0 <= t < t1]
                silent += not got
                for t, d in got:
                    if d["par"] != tgt or (c, t) in seen:
                        continue
                    seen.add((c, t)); E.append(d["etx"])
                    hit += d["etx"] > ETX_LIMIT
                    if d["alt"]:
                        an += 1; aover += d["aetx"] > ETX_LIMIT
            over += hit; ro += hit > 0
        E.sort()
        if E:
            print(f"| {sc} | {len(E)} | {median(E):.0f} | {E[int(.95 * (len(E) - 1))]} | {E[-1]} | {over} ({pct(over, len(E))} %) | {ro} | {aover}/{an} | {silent} |")

    print("\n## e) Hop change of moved nodes and queue drops against the same-seed baseline (t >= 150 s)\n")
    print("| scenario | moves with a confirmed ACT res=0 | hop before (120 s) | hop after (120 s) | moves with hop +1 or more | same | less | qdrop SDN / base (mean per run) | seeds with SDN > base |")
    print("|---|---|---|---|---|---|---|---|---|")
    def qd(ev):
        first, last = {}, {}
        for t, m, _ in ev:
            if m.startswith("STAT ") and t >= 150:
                d = kv(m); first.setdefault(d["src"], d["qdrop"]); last[d["src"]] = d["qdrop"]
        return sum((last[n] - first[n]) % 65536 for n in last)
    for sc in JAIN + DNH:
        key = re.sub(r"dnh3?$", "", sc.split("s2_sdn_")[1])
        B, R = runs(a.logs, BASE[key]), runs(a.logs, sc)
        hb, ha, up, same, less = [], [], 0, 0, 0
        for ev in R.values():
            tel = defaultdict(list)
            for t, m, _ in ev:
                if m.startswith("TEL "):
                    d = kv(m); tel[d["src"]].append((t, d["hop"]))
            for p in pins(ev):
                if p[5] == 0:
                    b = [h for t, h in tel[p[1]] if p[4] - 120 <= t < p[4]]
                    f = [h for t, h in tel[p[1]] if p[4] + 5 <= t < p[4] + 120]
                    if b and f:
                        x, y = median(b), median(f)
                        hb.append(x); ha.append(y); up += y > x; same += y == x; less += y < x
        cm = sorted(set(B) & set(R))
        q = [(qd(R[s]), qd(B[s])) for s in cm]
        print(f"| {sc} | {len(hb)} | {mean(hb) if hb else float('nan'):.2f} | {mean(ha) if ha else float('nan'):.2f} | {up} | {same} | {less} | "
              f"{mean(x for x, _ in q):.0f} / {mean(y for _, y in q):.0f} | {sum(x > y for x, y in q)}/{len(q)} |")


if __name__ == "__main__":
    main()
