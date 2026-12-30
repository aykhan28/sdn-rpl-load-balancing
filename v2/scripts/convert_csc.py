#!/usr/bin/env python3
"""Mevcut bir Cooja .csc dosyasini Odev 1 duzenegine uyarlar.
  - mote tiplerini v2/src (udp-server.c / udp-client.c) kaynaklarina baglar
  - ID 1,2 -> kok (udp-server), digerleri -> istemci (udp-client)
  - eski Script Runner'lari siler, log yazan yeni Script Runner ekler
  - konumlardan statik analiz: hangi dugum hangi koke, kimler iki koku birden duyuyor
Kullanim:
  python3 convert_csc.py GIRIS.csc --info
  python3 convert_csc.py GIRIS.csc --name base_v1 --seed 123456 --duration 360
"""
import argparse, heapq, math, os
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

V2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = "[CONFIG_DIR]/../src"  # Cooja portable path, relative to v2/sims
SIMS = V2 + "/sims"
LOGS = V2 + "/results/logs"

def script(duration_s, logfile):
    return f"""var out = new java.io.BufferedWriter(new java.io.FileWriter("{logfile}"));
var n = 0;
var done = false;
var limit = {duration_s * 1000};
function pad(v, w) {{ var s = "" + v; while (s.length < w) s = "0" + s; return s; }}
TIMEOUT({duration_s * 1000 + 30000});
while (true) {{
  var ms = Math.floor(time / 1000);
  if (!done) {{
    out.write(pad(Math.floor(ms / 60000), 2) + ":" + pad(Math.floor((ms % 60000) / 1000), 2) + "." +
              pad(ms % 1000, 3) + "\\tID:" + id + "\\t" + msg + "\\n");
    n++;
    if (n % 200 == 0) {{ out.flush(); }}
    if (ms >= limit) {{ out.flush(); out.close(); done = true; log.testOK(); }}
  }}
  YIELD();
}}
"""

def analyse(pos, tx, srx, stx=1.0):
    def etx(a, b):
        d = math.dist(a, b)
        if d >= tx:
            return None
        p = stx * (1 - (d / tx) ** 2 * (1 - srx))
        return max(1.0, 1.0 / (p * p))
    ids = sorted(pos)
    nb = {i: {} for i in ids}
    for i in ids:
        for j in ids:
            if i != j:
                e = etx(pos[i], pos[j])
                if e:
                    nb[i][j] = e
    def dij(src):
        dist, par, pq = {src: 0.0}, {}, [(0.0, src)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist.get(u, 1e9):
                continue
            for v, e in nb[u].items():
                if v in (1, 2) and v != src:
                    continue
                if d + e < dist.get(v, 1e9) - 1e-9:
                    dist[v], par[v] = d + e, u
                    heapq.heappush(pq, (d + e, v))
        return dist, par
    return nb, dij(1), dij(2)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("--info", action="store_true", help="yalnizca analiz, dosya yazma")
    ap.add_argument("--name", default="base_v1")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--duration", type=int, default=360)
    ap.add_argument("--log", default=None)
    a = ap.parse_args()

    tree = ET.parse(a.input)
    root = tree.getroot()
    sim = root.find("simulation")

    rm = sim.find("radiomedium")
    tx = float(rm.findtext("transmitting_range"))
    itf = float(rm.findtext("interference_range"))
    stx = float(rm.findtext("success_ratio_tx"))
    srx = float(rm.findtext("success_ratio_rx"))
    print(f"radyo: {rm.text.strip().split('.')[-1]} | iletim {tx} m | girisim {itf} m | basari TX {stx} RX {srx}")

    parent = {c: e for e in sim.iter() for c in e}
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

    # --- statik analiz ---
    nb, (d1, p1), (d2, p2) = analyse(pos, tx, srx, stx)
    print("\ndugum  kok  maliyetR1 maliyetR2  fark   ebeveyn  kokleri-dogrudan-duyan")
    pred, both = {}, []
    for i in sorted(pos):
        if i < 3:
            continue
        c1, c2 = d1.get(i, 1e9), d2.get(i, 1e9)
        dag = 1 if c1 < c2 else 2
        pred[i] = dag
        par = (p1 if dag == 1 else p2).get(i)
        hr = [r for r in (1, 2) if r in nb[i]]
        if len(hr) == 2:
            both.append(i)
        flag = "  <-- esit (belirsiz)" if abs(c1 - c2) < 0.5 else ""
        print(f"{i:4d}   R{dag}   {c1:8.1f} {c2:8.1f}  {abs(c1-c2):5.1f}   {par!s:>5}    {hr}{flag}")
    ga = [i for i in pred if pred[i] == 1]
    gb = [i for i in pred if pred[i] == 2]
    print(f"\nR1 tarafi (A): {ga}\nR2 tarafi (B): {gb}")
    print(f"her iki koku dogrudan duyan dugumler: {both}  ({'OK' if len(both) >= 2 else 'EKSIK: en az 2 olmali'})")
    mask = sum(1 << i for i in ga)
    print(f"\nproject-conf.h icin:  #define SDN_GROUP_A_MASK 0x{mask:X}UL   /* R1 tarafi = hizli (10 sn) grup */")

    if a.info:
        return

    # --- donusum ---
    types = {}
    for mt in sim.findall("motetype"):
        s = (mt.findtext("source") or "") + " " + (mt.findtext("description") or "")
        role = "server" if "server" in s.lower() else ("client" if "client" in s.lower() else None)
        if role:
            types[role] = mt
    if len(types) != 2:
        raise SystemExit("HATA: mote tiplerinden server/client ayirt edilemedi: " + str(list(types)))
    for role, mt in types.items():
        mt.find("source").text = f"{SRC}/udp-{role}.c"
        mt.find("commands").text = f"$(MAKE) -j$(CPUS) udp-{role}.cooja TARGET=cooja"
        mt.find("description").text = f"SDN {role} (v2)"
    sid = types["server"].findtext("identifier")
    cid = types["client"].findtext("identifier")
    for i, m in mid.items():
        target = types["server"] if i in (1, 2) else types["client"]
        if parent[m].tag == "motetype":                 # yeni bicim: mote'u dogru tipin icine tasi
            if parent[m] is not target:
                parent[m].remove(m)
                target.append(m)
        else:                                           # eski bicim: tip kimligi
            m.find("motetype_identifier").text = sid if i in (1, 2) else cid

    if a.seed is not None:
        sim.find("randomseed").text = str(a.seed)
    sim.find("title").text = a.name

    for p in list(root.findall("plugin")):
        if (p.text or "").strip().endswith("ScriptRunner"):
            root.remove(p)
    os.makedirs(SIMS, exist_ok=True)
    os.makedirs(LOGS, exist_ok=True)
    log = a.log or f"{LOGS}/{a.name}.log"
    snippet = f"""<plugin>
    org.contikios.cooja.plugins.ScriptRunner
    <plugin_config>
      <script>{escape(script(a.duration, log))}</script>
      <active>true</active>
    </plugin_config>
    <bounds x="610" y="1" height="400" width="600" z="0" />
  </plugin>"""
    root.append(ET.fromstring(snippet))

    out = f"{SIMS}/{a.name}.csc"
    tree.write(out, encoding="UTF-8", xml_declaration=True)
    print(f"\nyazildi: {out}\nlog:     {log}\nsure:    {a.duration} sn | seed: {sim.find('randomseed').text}")

if __name__ == "__main__":
    main()
