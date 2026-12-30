import os
def patch(path, pairs):
    s = open(os.path.expanduser(path)).read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:60], s.count(old))
        s = s.replace(old, new, 1)
    open(os.path.expanduser(path), "w").write(s)

patch(os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_scenarios.py"), [
    ('    ap.add_argument("--tag", default="", help="dosya adina eklenir")',
     '    ap.add_argument("--tag", default="", help="dosya adina eklenir")\n'
     '    ap.add_argument("--src", default=None, help="mote kaynak klasoru (or. ~/sdn-rpl/v2/src_x50); varsayilan: sablondaki")'),
    ('            sim.find("title").text = base\n',
     '            sim.find("title").text = base\n'
     '            if a.src:\n'
     '                for mt in sim.findall("motetype"):\n'
     '                    mt.find("source").text = os.path.expanduser(a.src).rstrip("/") + "/" + os.path.basename(mt.find("source").text)\n'),
])
patch(os.path.join(os.path.dirname(os.path.abspath(__file__)), "run_all.sh"), [
    ('--only $SCEN > /dev/null || exit 1', '--only $SCEN ${MS_ARGS:-} > /dev/null || exit 1'),
    ('    name=${sc}_s${s}; log=', '    name=${sc}${TAG:+_$TAG}_s${s}; log='),
])
print("yama uygulandi")
