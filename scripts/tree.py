import re, sys
from collections import defaultdict
lines = open(sys.argv[1]).read().splitlines()
last = max(i for i,l in enumerate(lines) if "routing links in total" in l)
parent = {}
for l in lines[last+1:]:
    m = re.search(r"links: fd00::\w+:\w+:\w+:(\w+)\s+to fd00::\w+:\w+:\w+:(\w+)\s", l)
    if m: parent[int(m.group(1),16)] = int(m.group(2),16)
    if "end of list" in l: break
kids = defaultdict(list)
for c,p in parent.items(): kids[p].append(c)
def size(n): return 1 + sum(size(c) for c in kids[n])
def show(n, d=0):
    print("  "*d + f"{n} (alt-ağaç={size(n)})")
    for c in sorted(kids[n]): show(c, d+1)
show(1)
