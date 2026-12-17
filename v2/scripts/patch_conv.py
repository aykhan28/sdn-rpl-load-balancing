import sys
p = sys.argv[1]
s = open(p).read()

old1 = '''    pos, mid = {}, {}
    for m in sim.findall("mote"):
        x = y = i = None
        for ic in m.findall("interface_config"):
            c = (ic.text or "").strip()
            if c.endswith("Position"):
                x, y = float(ic.findtext("x")), float(ic.findtext("y"))
            elif c.endswith("ContikiMoteID"):
                i = int(ic.findtext("id"))
        pos[i] = (x, y)
        mid[i] = m
    print("mote sayisi:", len(pos), "| ID'ler:", sorted(pos))
'''
new1 = '''    parent = {c: e for e in sim.iter() for c in e}
    pos, mid = {}, {}
    for m in sim.iter("mote"):          # eski bicim: simulation altinda, yeni bicim: motetype icinde
        x = y = i = None
        for ic in m.findall("interface_config"):
            c = (ic.text or "").strip()
            if c.endswith("Position"):
                q = ic.find("pos")
                if q is not None:
                    x, y = float(q.get("x")), float(q.get("y"))
                else:
                    x, y = float(ic.findtext("x")), float(ic.findtext("y"))
            elif c.endswith("ContikiMoteID"):
                i = int(ic.findtext("id"))
        if i is not None:
            pos[i] = (x, y)
            mid[i] = m
    print("mote sayisi:", len(pos), "| ID'ler:", sorted(pos))
    if 1 not in pos or 2 not in pos:
        raise SystemExit("HATA: ID 1 ve 2 numarali kok mote'lar bulunamadi")
'''
assert old1 in s, "anchor1"
s = s.replace(old1, new1, 1)

old2 = '''    sid = types["server"].findtext("identifier")
    cid = types["client"].findtext("identifier")
    for i, m in mid.items():
        m.find("motetype_identifier").text = sid if i in (1, 2) else cid
'''
new2 = '''    sid = types["server"].findtext("identifier")
    cid = types["client"].findtext("identifier")
    for i, m in mid.items():
        target = types["server"] if i in (1, 2) else types["client"]
        if parent[m].tag == "motetype":                 # yeni bicim: mote'u dogru tipin icine tasi
            if parent[m] is not target:
                parent[m].remove(m)
                target.append(m)
        else:                                           # eski bicim: tip kimligi
            m.find("motetype_identifier").text = sid if i in (1, 2) else cid
'''
assert old2 in s, "anchor2"
s = s.replace(old2, new2, 1)
open(p, "w").write(s)
print("yama uygulandi")
