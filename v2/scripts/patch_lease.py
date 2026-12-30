import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_scenarios.py")
s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, ("anchor", old[:50], s.count(old))
    s = s.replace(old, new, 1)
rep("HOLD=3600,", "HOLD=90,")
rep("var holdUntil = {}, flipAck = {}, flipTry = {}, flipSent = {}, q = [];",
    "var holdUntil = {}, flipAck = {}, flipTry = {}, flipSent = {}, q = [];\nvar pins = {};")
rep('''      holdUntil[a.src] = T + 2 * CFG.EPOCH;
''', '''      holdUntil[a.src] = T + 2 * CFG.EPOCH;
      delete pins[a.src];
''')
rep('''    enqueue(o, "PIN " + b.node + " " + b.alt + " " + CFG.HOLD);
''', '''    enqueue(o, "PIN " + b.node + " " + b.alt + " " + CFG.HOLD);
    pins[b.node] = {tgt: b.alt, sent: T};
''')
rep('''function epoch() {''', '''/* Pin = kira (lease): HOLD sn gecerli, denetleyici her karar periyodunda yeniler.
   Denetleyici/kok susarsa yenileme durur ve dugum standart RPL'ye kendiliginden doner. */
function renewPins() {
  for (var k in pins) {
    var c = parseInt(k, 10), nd = nodes[c];
    if (T - pins[k].sent < CFG.EPOCH - 1 || !nd || !nd.dag || T - nd.last > CFG.STALE) { continue; }
    enqueue(nd.dag, "PIN " + c + " " + pins[k].tgt + " " + CFG.HOLD);
    pins[k].sent = T;
  }
}

function epoch() {''')
rep('''J < CFG.J_TH) { decide(J); }
}''', '''J < CFG.J_TH) { decide(J); }
  if (CFG.SDN && healthy && !failed) { renewPins(); }
}''')
rep('''  failed = true; failT = T;
''', '''  failed = true; failT = T;
  pins = {};
''')
open(p, "w").write(s)
print("denetleyici yamasi uygulandi")
