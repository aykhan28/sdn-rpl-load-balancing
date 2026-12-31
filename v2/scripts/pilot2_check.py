#!/usr/bin/env python3
"""Workability checks on the Phase-2 pilot (seed 101); not results. Usage: pilot2_check.py [logdir]"""
import glob, os, re, sys
from collections import defaultdict
L = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)) + "/../results/pilot2/logs"
tot = defaultdict(int); bad = []
for f in sorted(glob.glob(L + "/*_s101.log")):
    n = os.path.basename(f)[:-4]; txt = open(f, errors="replace").read()
    if "SUMMARY" not in txt[-4096:]:
        bad.append(n + ": no SUMMARY"); continue
    tot["runs"] += 1
    tot["ACK"] += txt.count("\tACK node="); tot["ACKRETRY"] += txt.count("ACKRETRY"); tot["ACKLOST"] += txt.count("ACKLOST")
    tot["PINA"] += txt.count("cmd=PINA "); tot["DEC"] += len(re.findall(r"\tID:0\tDEC ", txt))
    if n.startswith("ee_"):
        m = re.search(r"(\d+):(\d+)\.(\d+)\tID:0\tEVENT kill root=(\d) wait=([\d.]+)", txt)
        if not m:
            bad.append(n + ": no safe kill line"); continue
        tk, kr = int(m.group(1)) * 60 + int(m.group(2)), int(m.group(4)); sr = 3 - kr
        after = [l for l in txt.splitlines() if l.startswith(tuple(f"{mm:02d}:" for mm in range(tk // 60 + 2, 15))) and f"TEL root={sr} " in l]
        if not after:
            bad.append(n + f": surviving root {sr} received nothing 2 min after the kill (ghost?)")
        tot["kill_wait_max_ms"] = max(tot["kill_wait_max_ms"], int(float(m.group(5)) * 1000))
        if re.search(r"_(fixed|energy)_s", n):
            decs = [l for l in txt.splitlines() if "\tID:0\tDEC " in l and int(l[:2]) * 60 + int(l[3:5]) > tk and f" to={kr} " in l]
            if decs:
                bad.append(n + f": {len(decs)} moves towards the dead root after the kill")
    ru = [int(x) for x in re.findall(r" ru=(\d+),", txt)]
    tot["ru_lines"] += len(ru)
print(dict(tot)); print("problems:", len(bad)); print("\n".join(bad[:30]))
