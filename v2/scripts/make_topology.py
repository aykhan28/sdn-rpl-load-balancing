#!/usr/bin/env python3
"""Parametric topology generator (two roots: IDs 1 and 2) for the phase-1 matrix.

Kinds: grid (jittered lattice) and rand (uniform). A candidate is kept only if every client reaches both
roots and the structural constraints hold. On the unit-disk graph with radius --tx, with h1, h2 the hop
distances of a client to R1 and R2:
  border  clients with |h1 - h2| <= 1  (changing the DODAG costs at most one hop)
  eq      clients with h1 == h2        (an equal-hop alternative in the other DODAG exists)
The nominal offered load must be imbalanced: with n1 heavy clients on the R1 side (weight 3) and n2 light ones
on the R2 side (weight 1), jain(3 n1, n2) <= MAX_NOMINAL_JAIN. A rejected candidate is replaced by the next one of
the same seed's random stream, so topologies that already satisfied the rule are unchanged by it.
Clients closer to R1 get odd IDs and clients closer to R2 get even IDs, so firmware variants built with
BIG=1 (odd IDs = heavy group) always produce an R1-heavy load. Selection never looks at simulation results.
"""
import argparse, copy, json, math, os, random
import xml.etree.ElementTree as ET
from collections import deque

V2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_NOMINAL_JAIN = 0.85      # the controller acts below J_TH = 0.90; see docs/PHASE1_EXPERIMENT_PLAN.md
# kind: clients, area (m), root distance (m), allowed eq and border counts
KINDS = {
    "grid25":   dict(n=25, w=120, h=120, d=170, eq=(1, 25), border=(4, 25), grid=5),
    "rand25lo": dict(n=25, w=190, h=110, d=110, eq=(0, 2), border=(4, 25)),
    "rand25hi": dict(n=25, w=190, h=110, d=110, eq=(5, 25), border=(4, 25)),
    "rand50hi": dict(n=50, w=270, h=150, d=160, eq=(8, 50), border=(8, 50)),
    # Phase 2 density sweep: the same 50 clients and constraints as rand50hi in a larger / smaller area
    "rand50sp": dict(n=50, w=330, h=185, d=195, eq=(8, 50), border=(8, 50)),
    "rand50dn": dict(n=50, w=220, h=120, d=130, eq=(8, 50), border=(8, 50)),
}


def hops(pos, root, tx):
    h, q = {root: 0}, deque([root])
    while q:
        a = q.popleft()
        if a in (0, 1) and a != root:      # a root does not forward for the other DODAG
            continue
        for b in range(len(pos)):
            if b not in h and math.dist(pos[a], pos[b]) <= tx:
                h[b] = h[a] + 1; q.append(b)
    return h


def candidate(g, k):
    cx, cy = k["w"] / 2, k["h"] / 2
    pos = [(cx - k["d"] / 2, cy), (cx + k["d"] / 2, cy)]
    if "grid" in k:
        m = k["grid"]; st = k["w"] / (m - 1)
        pos += [(i * st + g.uniform(-3, 3), j * st + g.uniform(-3, 3)) for i in range(m) for j in range(m)]
        return pos
    while len(pos) < k["n"] + 2:
        p = (g.uniform(0, k["w"]), g.uniform(0, k["h"]))
        if all(math.dist(p, q) >= 8 for q in pos):
            pos.append(p)
    return pos


def generate(kind, seed, tx=50.0, tries=20000):
    k, g = KINDS[kind], random.Random(f"{kind}-{seed}")
    for t in range(1, tries + 1):
        pos = candidate(g, k)
        h1, h2 = hops(pos, 0, tx), hops(pos, 1, tx)
        c = range(2, len(pos))
        if any(i not in h1 or i not in h2 for i in c):
            continue
        eq = [i for i in c if h1[i] == h2[i]]
        bd = [i for i in c if abs(h1[i] - h2[i]) <= 1]
        if not (k["eq"][0] <= len(eq) <= k["eq"][1] and k["border"][0] <= len(bd) <= k["border"][1]):
            continue
        s1 = [i for i in c if (h1[i], math.dist(pos[i], pos[0])) < (h2[i], math.dist(pos[i], pos[1]))]
        s2 = [i for i in c if i not in s1]
        if max(len(s1), len(s2)) > 30:
            continue
        nj = (3 * len(s1) + len(s2)) ** 2 / (2 * (9 * len(s1) ** 2 + len(s2) ** 2))
        if nj > MAX_NOMINAL_JAIN:
            continue
        ids = {0: 1, 1: 2}
        ids.update({i: 3 + 2 * j for j, i in enumerate(s1)}); ids.update({i: 4 + 2 * j for j, i in enumerate(s2)})
        deg = [sum(1 for b in range(len(pos)) if b != a and math.dist(pos[a], pos[b]) <= tx) for a in range(len(pos))]
        meta = dict(kind=kind, seed=seed, tries=t, clients=k["n"], root_distance=k["d"], tx=tx, side_r1=len(s1), side_r2=len(s2), nominal_jain=round(nj, 3),
                    eq=sorted(ids[i] for i in eq), border=sorted(ids[i] for i in bd),
                    max_hop=max(min(h1[i], h2[i]) for i in c), max_degree=max(deg), mean_degree=round(sum(deg) / len(deg), 1))
        return {ids[i]: pos[i] for i in range(len(pos))}, meta
    raise SystemExit(f"{kind} seed {seed}: no topology within {tries} tries")


def write(kind, seed, out, base=V2 + "/sims/tr_tpl.csc"):
    pos, meta = generate(kind, seed)
    tree = ET.parse(base)
    sim = tree.getroot().find("simulation")
    for idx, mt in enumerate(sim.findall("motetype")):      # first type: roots, second: clients
        motes = mt.findall("mote"); proto = copy.deepcopy(motes[0])
        for m in motes:
            mt.remove(m)
        for i in sorted(x for x in pos if (x <= 2) == (idx == 0)):
            m = copy.deepcopy(proto)
            p = m.find("interface_config/pos"); p.set("x", repr(pos[i][0])); p.set("y", repr(pos[i][1]))
            m.find("interface_config/id").text = str(i)
            mt.append(m)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    tree.write(out, encoding="UTF-8", xml_declaration=True)
    json.dump(meta, open(out[:-4] + ".json", "w"), indent=1)
    return sorted(i for i in pos if i > 2), meta


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kind", nargs="+", default=list(KINDS)); ap.add_argument("--seeds", type=int, nargs="+", default=[1])
    a = ap.parse_args()
    for kd in a.kind:
        for sd in a.seeds:
            m = write(kd, sd, f"{V2}/sims/topo/{kd}_t{sd}.csc")[1]
            print(kd, sd, {x: (len(v) if isinstance(v, list) else v) for x, v in m.items() if x not in ("kind", "seed")})
