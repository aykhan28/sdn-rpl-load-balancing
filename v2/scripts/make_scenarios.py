#!/usr/bin/env python3
"""SDN denetleyicili (Cooja Script Runner) senaryo dosyalari uretir.
Sablon: convert_csc.py ile uretilmis .csc (ID 1,2 = kok). Her (senaryo, seed) icin bir .csc yazar.
Ornek:
  python3 make_scenarios.py v2/sims/tr_tpl.csc --seeds 1 2 3
  python3 make_scenarios.py v2/sims/tr_tpl.csc --seeds 1 --only s2_sdn --set J_TH=0.85 K=2 --tag k2
"""
import argparse, json, os
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

V2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIMS = V2 + "/sims"
LOGS = V2 + "/results/logs"

# (SDN, FLIP_AT, KILL_AT, sure)
SCEN = {
    "s1_base":      (0, 0,   0,   900),
    "s2_sdn":       (1, 0,   0,   900),
    "s3_base_flip": (0, 600, 0,  1500),
    "s3_sdn_flip":  (1, 600, 0,  1500),
    "s4_base_kill": (0, 0,   400, 900),
    "s4_sdn_kill":  (1, 0,   400, 900),
}
DEFAULTS = dict(EPOCH=30, WARMUP=150, J_TH=0.90, MARGIN=0.02, K=1, COOLDOWN=240, SETTLE=60,
                HOLD=90, LAMBDA=0.02, ALPHA=0.5, STALE=120, FAIL_DETECT=30,
                POLICY="jain", DR_TH=0.2, Q_TH=8, MU=0.5, BN_MIN=0.3, LAMBDA_BN=0.1,
                DNH=1, HOT_STRICT=0, EVAL=90, HARM_TOL=0.1, BL_TIME=600, MAX_FAIL=2, CALM=300, REVERT_HOLD=5, JAIN_CALM=120,
                KILL_ROOT=2, CTRL_FAIL_AT=0, FLIP_LOCAL=0, FLIP_EVERY=0,
                # Phase 2 switches (all 0 = Phase 1 behaviour, byte for byte). See docs/PHASE2_PLAN.md.
                P1=0, P2=0, P3=0, P4=0, P5=0, P6=0, P8=0, SAFE_KILL=0,
                MU_J=0.05, P2_ETX=32, ACK_TO=6, ACK_TRY=3, P6_SILENT=12,
                P8_MIN=0.05, P8_I0=1.0, P8_WRX=0.75,
                CLIENTS=list(range(3, 17)))

JS = r'''
var CFG = __CFG__;
var out = new java.io.BufferedWriter(new java.io.FileWriter(CFG.LOG));
TIMEOUT(__TIMEOUT__);

var T = 0, nlines = 0, done = false;
var nodes = {}, rootCnt = {1: 0, 2: 0}, x = {1: 0, 2: 0}, rootAlive = {1: 0, 2: 0};
var holdUntil = {}, flipAck = {}, flipTry = {}, flipSent = {}, q = [];
var pins = {};
var bl = {}, nfail = 0, bnStop = false, calmSince = -1;
var nextEpoch = CFG.EPOCH, lastEpoch = 0, lockUntil = 0, nextCmd = 0, firstEpoch = true;
var moves = 0, flipDone = false, killDone = false, failed = false, killT = -1, failT = -1;
var KR = CFG.KILL_ROOT, SR = 3 - CFG.KILL_ROOT;   /* killed root, surviving root */
var ctrlDead = false, nextLocalFlip = CFG.FLIP_AT;

function pad(v, w) { var s = "" + v; while (s.length < w) { s = "0" + s; } return s; }
function stamp(t) {
  var ms = Math.floor(t * 1000);
  return pad(Math.floor(ms / 60000), 2) + ":" + pad(Math.floor((ms % 60000) / 1000), 2) + "." + pad(ms % 1000, 3);
}
function logLine(idv, text) {
  out.write(stamp(T) + "\tID:" + idv + "\t" + text + "\n");
  nlines++;
  if (nlines % 200 == 0) { out.flush(); }
}
function f3(v) { return (Math.round(v * 1000) / 1000).toString(); }
function parse(s) {
  var o = {}, p = s.split(" ");
  for (var i = 1; i < p.length; i++) {
    var e = p[i].indexOf("=");
    if (e > 0) {
      var v = p[i].substring(e + 1);
      o[p[i].substring(0, e)] = /^-?[0-9]+$/.test(v) ? parseInt(v, 10) : v;
    }
  }
  return o;
}
function jain(a, b) { var q2 = a * a + b * b; return q2 > 0 ? ((a + b) * (a + b)) / (2 * q2) : 1.0; }

function handle(m, idv) {
  if (idv == 1 || idv == 2) { rootAlive[idv] = T; }
  if (m.indexOf("TEL ") === 0) {
    var o = parse(m), s = o.src;
    if (!nodes[s]) { nodes[s] = {dag: 0, par: 0, etx: 0, alt: 0, aetx: 255, rate: 0, cnt: 0, last: 0,
                                 hop: 0, salt: 0, setx: 255, qn: 0, qsum: 0, qavg: 0, qd: -1, qd0: -1, dr: 0}; }
    var nd = nodes[s];
    nd.dag = o.dag; nd.par = o.par; nd.etx = o.etx; nd.alt = o.alt; nd.aetx = o.aetx;
    nd.hop = o.hop; nd.salt = o.salt; nd.setx = o.setx; nd.qsum += o.q; nd.qn++; nd.qd = o.qd;
    if (nd.qd0 < 0) { nd.qd0 = o.qd; }
    nd.last = T; nd.cnt++;
    if (o.root == 1 || o.root == 2) { rootCnt[o.root]++; }
  } else if (m.indexOf("RACT ") === 0) {
    if (CFG.P4) { onAck(parse(m)); }
  } else if (m.indexOf("ACT ") === 0) {
    var a = parse(m);
    if (a.type === "LOAD") { flipAck[a.src] = true; }
    if (a.type === "PIN" && a.res < 0 && !CFG.P4) {
      holdUntil[a.src] = T + 2 * CFG.EPOCH;
      delete pins[a.src];
      logLine(0, "PINFAIL node=" + a.src + " res=" + a.res);
    }
  }
}

function enqueue(root, text) { q.push({root: root, text: text}); }
function pump() {
  if (q.length > 0 && T >= nextCmd) {
    var c = q.shift(), mt = sim.getMoteWithID(c.root);
    if (mt) { write(mt, c.text + "\n"); logLine(0, "TX root=" + c.root + " cmd=" + c.text); }
    nextCmd = T + 0.3;
  }
}

/* Phase 2 helpers. Every PIN goes through sendPin: with P4 it asks for an in-band ACK (PINA). */
function sendPin(root, c, tgt, hold) {
  enqueue(root, (CFG.P4 ? "PINA " : "PIN ") + c + " " + tgt + " " + hold);
  if (CFG.P4 && pins[c] && pins[c].tgt == tgt) { pins[c].acked = false; pins[c].ackDue = T + CFG.ACK_TO; pins[c].tries = 1; pins[c].root = root; }
}
function onAck(a) {
  var p = pins[a.src];
  logLine(0, "ACK node=" + a.src + " par=" + a.par + " res=" + a.res);
  if (!p || p.tgt != a.par) { return; }
  p.acked = true;
  if (a.res < 0) {
    holdUntil[a.src] = T + 2 * CFG.EPOCH;
    delete pins[a.src];
    logLine(0, "PINFAIL node=" + a.src + " res=" + a.res);
  }
}
function checkAcks() {
  for (var k in pins) {
    var p = pins[k], c = parseInt(k, 10);
    if (p.acked || p.ackDue === undefined || T < p.ackDue) { continue; }
    if (p.tries < CFG.ACK_TRY) {
      enqueue(p.root, "PINA " + c + " " + p.tgt + " " + CFG.HOLD);
      p.tries++; p.ackDue = T + CFG.ACK_TO;
      logLine(0, "ACKRETRY node=" + c + " try=" + p.tries);
    } else {
      delete pins[k]; holdUntil[c] = T + 2 * CFG.EPOCH;
      logLine(0, "ACKLOST node=" + c + " via=" + p.tgt);
    }
  }
}
function rootOk(r) { return (r == 1 || r == 2) && T - rootAlive[r] < CFG.P6_SILENT; }
/* P2: the controller only pins over a link whose ETX (x16, as reported) is at most P2_ETX */
function linkOk(e) { return !CFG.P2 || (e > 0 && e <= CFG.P2_ETX); }
/* P6: never move a node towards a DODAG whose root has been silent for P6_SILENT s */
function targetOk(a) { return !CFG.P6 || rootOk(dagOf(a)); }

/* c dugumu a dugumunun alt agacinda mi (c == a dahil) */
function inSubtree(c, a) {
  var g = 20;
  while (c && g-- > 0) { if (c == a) { return true; } c = nodes[c] ? nodes[c].par : 0; }
  return false;
}
function subtreeList(c) {
  var res = [];
  for (var k in nodes) { if (inSubtree(parseInt(k, 10), c)) { res.push(parseInt(k, 10)); } }
  return res;
}
function subtreeRate(c) {
  var s = 0, l = subtreeList(c);
  for (var i = 0; i < l.length; i++) { s += nodes[l[i]].rate; }
  return s;
}

function decide(J) {
  var o = x[1] >= x[2] ? 1 : 2, u = 3 - o;
  var xs = {1: x[1], 2: x[2]}, chosen = [];
  for (var k = 0; k < CFG.K; k++) {
    var best = null;
    for (var key in nodes) {
      var c = parseInt(key, 10), nd = nodes[key];
      if (nd.dag !== o || nd.alt === 0 || T - nd.last > CFG.STALE) { continue; }
      if (holdUntil[c] && T < holdUntil[c]) { continue; }
      var a = nd.alt;
      var altDag = (a === u) ? u : (nodes[a] && T - nodes[a].last < CFG.STALE ? nodes[a].dag : 0);
      if (altDag !== u) { continue; }
      var conflict = false;
      for (var i = 0; i < chosen.length; i++) {
        if (inSubtree(c, chosen[i].node) || inSubtree(chosen[i].node, c) || inSubtree(a, chosen[i].node)) { conflict = true; }
      }
      if (conflict || inSubtree(a, c)) { continue; }
      if (!linkOk(nd.aetx) || !targetOk(a)) { continue; }
      if ((CFG.P1 || CFG.P5) && pathHot(a)) { continue; }
      var S = subtreeRate(c);
      if (S <= 0) { continue; }
      var Jn = jain(xs[o] - S, xs[u] + S);
      var dEtx = Math.max(0, (nd.aetx - nd.etx) / 16.0);
      var score = (Jn - jain(xs[o], xs[u])) - CFG.LAMBDA * dEtx;
      if (CFG.P1) { score -= CFG.MU_J * Math.max(0, hopOf(a) + 1 - nd.hop); }
      if (score >= CFG.MARGIN && (best === null || score > best.score)) {
        best = {node: c, alt: a, S: S, Jn: Jn, score: score};
      }
    }
    if (best === null) { break; }
    xs[o] -= best.S; xs[u] += best.S;
    chosen.push(best);
  }
  for (var j = 0; j < chosen.length; j++) {
    var b = chosen[j], sub = subtreeList(b.node);
    pins[b.node] = {tgt: b.alt, sent: T, orig: nodes[b.node].par, t0: T, D0: sumDr(),
                    ev: (CFG.POLICY === "bn" && CFG.DNH) ? true : false};
    sendPin(o, b.node, b.alt, CFG.HOLD);
    for (var s2 = 0; s2 < sub.length; s2++) { holdUntil[sub[s2]] = T + CFG.COOLDOWN; }
    moves++;
    logLine(0, "DEC node=" + b.node + " from=" + o + " to=" + u + " via=" + b.alt + " S=" + f3(b.S) +
               " J=" + f3(J) + " Jn=" + f3(b.Jn) + " score=" + f3(b.score));
  }
  if (chosen.length > 0) { lockUntil = T + CFG.SETTLE; }
  return chosen.length;
}

/* Darbogaz-duyarli politika (POLICY=bn): sicak dugum = kuyruk kaybi hizi > DR_TH veya ort. kuyruk > Q_TH */
function isHot(c) { var n = nodes[c]; return n ? (n.dr > CFG.DR_TH || n.qavg > CFG.Q_TH) : false; }
function pathHot(a) {
  var g = 20;
  while (a && a != 1 && a != 2 && g-- > 0) { if (isHot(a) || !nodes[a]) { return true; } a = nodes[a].par; }
  return false;
}
function hopOf(a) { return (a == 1 || a == 2) ? 0 : (nodes[a] ? nodes[a].hop : 99); }
function dagOf(a) { return (a == 1 || a == 2) ? a : (nodes[a] && T - nodes[a].last < CFG.STALE ? nodes[a].dag : 0); }
function hotList() {
  var h = [];
  for (var k in nodes) { var c = parseInt(k, 10); if (T - nodes[k].last < CFG.STALE && isHot(c)) { h.push(c); } }
  h.sort(function (p, r) { return nodes[r].dr - nodes[p].dr; });
  return h;
}
function decideBn(hot) {
  var chosen = [];
  for (var hi = 0; hi < hot.length && chosen.length < CFG.K; hi++) {
    var h = hot[hi], best = null;
    for (var key in nodes) {
      var c = parseInt(key, 10), nd = nodes[key];
      if (c == h || !inSubtree(c, h) || T - nd.last > CFG.STALE) { continue; }
      if (holdUntil[c] && T < holdUntil[c]) { continue; }
      var opts = [{a: nd.salt, e: nd.setx, kind: "same"}, {a: nd.alt, e: nd.aetx, kind: "oth"}];
      for (var oi = 0; oi < 2; oi++) {
        var a = opts[oi].a;
        if (!a || a == nd.par || inSubtree(a, c) || inSubtree(a, h) || pathHot(a) || !dagOf(a)) { continue; }
        if (!linkOk(opts[oi].e) || !targetOk(a)) { continue; }
        if (CFG.DNH && bl[a] && T < bl[a]) { continue; }
        var conflict = false;
        for (var i = 0; i < chosen.length; i++) {
          if (inSubtree(c, chosen[i].node) || inSubtree(chosen[i].node, c) || inSubtree(a, chosen[i].node)) { conflict = true; }
        }
        if (conflict) { continue; }
        var S = subtreeRate(c);
        if (S <= 0) { continue; }
        var dh = hopOf(a) + 1 - nd.hop;
        var dEtx = Math.max(0, (opts[oi].e - nd.etx) / 16.0);
        var score = S * (1 - CFG.MU * Math.max(0, dh)) - CFG.LAMBDA_BN * dEtx;
        if (score >= CFG.BN_MIN && (best === null || score > best.score)) {
          best = {node: c, alt: a, S: S, dh: dh, kind: opts[oi].kind, hot: h, score: score, from: nd.dag, to: dagOf(a)};
        }
      }
    }
    if (best !== null) { chosen.push(best); }
  }
  for (var j = 0; j < chosen.length; j++) {
    var b = chosen[j], sub = subtreeList(b.node);
    pins[b.node] = {tgt: b.alt, sent: T, orig: nodes[b.node].par, t0: T, D0: sumDr(), ev: CFG.DNH ? true : false};
    sendPin(b.from, b.node, b.alt, CFG.HOLD);
    for (var s2 = 0; s2 < sub.length; s2++) { holdUntil[sub[s2]] = T + CFG.COOLDOWN; }
    moves++;
    logLine(0, "DEC node=" + b.node + " from=" + b.from + " to=" + b.to + " via=" + b.alt + " S=" + f3(b.S) +
               " kind=" + b.kind + " hot=" + b.hot + " dh=" + b.dh + " score=" + f3(b.score) + " policy=bn");
  }
  if (chosen.length > 0) { lockUntil = T + CFG.SETTLE; }
  return chosen.length;
}

/* P8 energy policy: minimise the predicted current of the bottleneck client.
   Load proxy of a client n (units: one unicast transmission per second):
   E(n) = P8_I0 + F(n) + P8_WRX * (F(n) - rate(n)), F(n) = subtreeRate(n) (packets it sends per s).
   P8_I0 = idle listening at the model's default check rate, P8_WRX = receive/transmit cost ratio
   (both from docs/ENERGY_MODEL.md, not tuned). A move of c to a takes S = F(c) off every ancestor of c
   and puts it on a and its ancestors. The best move must cut max E by at least P8_MIN (relative). */
function loadMap() {
  var L = {};
  for (var k in nodes) { if (T - nodes[k].last < CFG.STALE) { L[k] = subtreeRate(parseInt(k, 10)); } }
  return L;
}
function eOf(n, F) { var r = nodes[n] ? nodes[n].rate : 0; return CFG.P8_I0 + F + CFG.P8_WRX * Math.max(0, F - r); }
function maxE(L) { var m = 0; for (var k in L) { var e = eOf(k, L[k]); if (e > m) { m = e; } } return m; }
function ancestors(a) {
  var res = [], g = 20;
  while (a && a != 1 && a != 2 && g-- > 0) { res.push(a); a = nodes[a] ? nodes[a].par : 0; }
  return res;
}
function decideEnergy() {
  var L = loadMap(), E0 = maxE(L), best = null;
  if (E0 <= 0) { return 0; }
  for (var key in nodes) {
    var c = parseInt(key, 10), nd = nodes[key];
    if (T - nd.last > CFG.STALE || (holdUntil[c] && T < holdUntil[c])) { continue; }
    var S = L[key] || 0;
    if (S <= 0) { continue; }
    var opts = [{a: nd.salt, e: nd.setx, kind: "same"}, {a: nd.alt, e: nd.aetx, kind: "oth"}];
    for (var oi = 0; oi < 2; oi++) {
      var a = opts[oi].a;
      if (!a || a == nd.par || inSubtree(a, c) || !dagOf(a)) { continue; }
      if (!linkOk(opts[oi].e) || !targetOk(a)) { continue; }
      var L2 = {}, oldA = ancestors(nd.par), newA = ancestors(a);
      for (var k2 in L) { L2[k2] = L[k2]; }
      for (var i = 0; i < oldA.length; i++) { if (L2[oldA[i]] !== undefined) { L2[oldA[i]] -= S; } }
      for (var i2 = 0; i2 < newA.length; i2++) { if (L2[newA[i2]] !== undefined) { L2[newA[i2]] += S; } }
      var g = (E0 - maxE(L2)) / E0;
      if (g >= CFG.P8_MIN && (best === null || g > best.g)) {
        best = {node: c, alt: a, S: S, g: g, kind: opts[oi].kind, from: nd.dag, to: dagOf(a)};
      }
    }
  }
  if (best === null) { return 0; }
  var sub = subtreeList(best.node);
  pins[best.node] = {tgt: best.alt, sent: T, orig: nodes[best.node].par, t0: T, D0: sumDr(), ev: false};
  sendPin(best.from, best.node, best.alt, CFG.HOLD);
  for (var s2 = 0; s2 < sub.length; s2++) { holdUntil[sub[s2]] = T + CFG.COOLDOWN; }
  moves++; lockUntil = T + CFG.SETTLE;
  logLine(0, "DEC node=" + best.node + " from=" + best.from + " to=" + best.to + " via=" + best.alt + " S=" + f3(best.S) +
             " kind=" + best.kind + " E0=" + f3(E0) + " gain=" + f3(best.g) + " policy=energy");
  return 1;
}

/* "Zarar verme" (DNH): hedef isinirsa veya toplam kuyruk kaybi artarsa geri al, hedefi kara listeye al;
   MAX_FAIL zararli hamleden sonra bn yonlendirmesini durdur (CALM sn sicak nokta yoksa sifirla) */
function sumDr() {
  var d = 0;
  for (var k in nodes) { if (T - nodes[k].last < CFG.STALE) { d += nodes[k].dr; } }
  return d;
}
function revert(c, reason, nocount) {
  var p = pins[c], nd = nodes[c];
  delete pins[c];
  if (!p) { return; }
  if (nd && nd.dag && p.orig && p.orig != p.tgt) { sendPin(nd.dag, c, p.orig, CFG.REVERT_HOLD); }
  bl[p.tgt] = T + CFG.BL_TIME;
  holdUntil[c] = T + CFG.COOLDOWN;
  if (!nocount) { nfail++; }
  logLine(0, "REVERT node=" + c + " via=" + p.tgt + " orig=" + p.orig + " reason=" + reason + " D0=" + f3(p.D0) +
             " D=" + f3(sumDr()) + " nfail=" + nfail);
  if (nfail >= CFG.MAX_FAIL && !bnStop) {
    bnStop = true; logLine(0, "BNSTOP nfail=" + nfail);
    for (var k in pins) { if (pins[k].ev) { revert(parseInt(k, 10), "stop", true); } }
  }
}
function checkHarm() {
  for (var k in pins) {
    var c = parseInt(k, 10), p = pins[k];
    if (!p) { continue; }
    if (CFG.DNH && pathHot(p.tgt) && (CFG.HOT_STRICT || sumDr() > p.D0 * (1 + CFG.HARM_TOL) + 0.05)) {
      revert(c, "hotpath"); continue;
    }
    if (!CFG.DNH && pathHot(p.tgt)) {
      logLine(0, "UNPIN node=" + c + " via=" + p.tgt + " reason=hotpath");
      delete pins[k]; holdUntil[c] = T + CFG.COOLDOWN; continue;
    }
    if (CFG.DNH && p.ev && T - p.t0 >= CFG.EVAL) {
      var D = sumDr();
      if (D > p.D0 * (1 + CFG.HARM_TOL) + 0.05) { revert(c, "harm"); }
      else { p.ev = false; logLine(0, "KEEP node=" + c + " via=" + p.tgt + " D0=" + f3(p.D0) + " D=" + f3(D)); }
    }
  }
}

/* Pin = kira (lease): HOLD sn gecerli, denetleyici her karar periyodunda yeniler.
   Denetleyici/kok susarsa yenileme durur ve dugum standart RPL'ye kendiliginden doner. */
function renewPins() {
  for (var k in pins) {
    var c = parseInt(k, 10), nd = nodes[c];
    if (T - pins[k].sent < CFG.EPOCH - 1 || !nd || !nd.dag || T - nd.last > CFG.STALE) { continue; }
    /* P3: renew only a pin that holds (node reports the pinned parent) and whose target path is not hot;
       P6: never renew towards a silent root */
    var why = "";
    if (CFG.P3 && nd.par != pins[k].tgt) { why = "notheld"; }
    else if (CFG.P3 && pathHot(pins[k].tgt)) { why = "hotpath"; }
    else if (CFG.P6 && !rootOk(dagOf(pins[k].tgt))) { why = "deadroot"; }
    if (why) {
      logLine(0, "UNPIN node=" + c + " via=" + pins[k].tgt + " reason=" + why);
      delete pins[k]; holdUntil[c] = T + CFG.COOLDOWN; continue;
    }
    pins[k].sent = T;
    sendPin(nd.dag, c, pins[k].tgt, CFG.HOLD);
  }
}

function epoch() {
  var dt = T - lastEpoch;
  lastEpoch = T;
  if (dt <= 0) { return; }
  for (var r = 1; r <= 2; r++) {
    var inst = rootCnt[r] / dt;
    x[r] = firstEpoch ? inst : CFG.ALPHA * inst + (1 - CFG.ALPHA) * x[r];
    rootCnt[r] = 0;
  }
  for (var k in nodes) {
    var nd = nodes[k], ir = nd.cnt / dt;
    nd.rate = firstEpoch ? ir : CFG.ALPHA * ir + (1 - CFG.ALPHA) * nd.rate;
    nd.cnt = 0;
    if (nd.qd >= 0 && nd.qd0 >= 0) {
      var idr = ((nd.qd - nd.qd0 + 65536) % 65536) / dt;
      nd.dr = CFG.ALPHA * idr + (1 - CFG.ALPHA) * nd.dr; nd.qd0 = nd.qd;
    }
    if (nd.qn > 0) { nd.qavg = CFG.ALPHA * (nd.qsum / nd.qn) + (1 - CFG.ALPHA) * nd.qavg; }
    nd.qsum = 0; nd.qn = 0;
  }
  firstEpoch = false;
  var J = jain(x[1], x[2]);
  logLine(0, "CTL x1=" + f3(x[1]) + " x2=" + f3(x[2]) + " J=" + f3(J) + " moves=" + moves + " failed=" + (failed ? 1 : 0));
  var healthy = (T - rootAlive[1] < 25) && (T - rootAlive[2] < 25);
  if (CFG.P6) { healthy = healthy && rootOk(1) && rootOk(2); }
  var hot = (CFG.POLICY === "bn") ? hotList() : [];
  for (var hh = 0; hh < hot.length; hh++) {
    logLine(0, "HOT node=" + hot[hh] + " dr=" + f3(nodes[hot[hh]].dr) + " q=" + f3(nodes[hot[hh]].qavg));
  }
  if (CFG.POLICY === "bn" && CFG.SDN && healthy && !failed) {
    checkHarm();
    if (hot.length > 0) { calmSince = -1; }
    else if (calmSince < 0) { calmSince = T; }
    else if (T - calmSince >= CFG.CALM && (nfail > 0 || bnStop)) {
      nfail = 0; bnStop = false; logLine(0, "BNRESUME calm=" + f3(T - calmSince));
    }
  }
  var ready = CFG.SDN && healthy && !failed && T >= CFG.WARMUP && T >= lockUntil;
  if (CFG.POLICY === "energy") { if (ready) { decideEnergy(); } }
  else if (ready && hot.length > 0 && !CFG.P5) { if (!bnStop) { decideBn(hot); } }
  else if (ready && hot.length > 0 && CFG.P5) {
    /* P5 soft gate: hot spots do not switch root balancing off; it runs when DNH found no move */
    var mv = bnStop ? 0 : decideBn(hot);
    if (!mv && !bnStop && J < CFG.J_TH) { decide(J); }
  }
  else if (ready && J < CFG.J_TH && (CFG.POLICY !== "bn" ||
           (!bnStop && (CFG.P5 || (calmSince >= 0 && T - calmSince >= CFG.JAIN_CALM))))) { decide(J); }
  if (CFG.SDN && healthy && !failed) { renewPins(); }
}

function sendLoad(c) {
  var root = (nodes[c] && nodes[c].dag) ? nodes[c].dag : 1;
  enqueue(root, "LOAD " + c + " 1");
  flipTry[c] = (flipTry[c] || 0) + 1;
  flipSent[c] = T;
}
function startFlip() {
  flipDone = true;
  logLine(0, "EVENT flip loads");
  for (var i = 0; i < CFG.CLIENTS.length; i++) { sendLoad(CFG.CLIENTS[i]); }
}
function retryFlip() {
  for (var i = 0; i < CFG.CLIENTS.length; i++) {
    var c = CFG.CLIENTS[i];
    if (!flipAck[c] && T - flipSent[c] > 15 && flipTry[c] < 6) { sendLoad(c); }
  }
}
function killRoot() {
  var mt = sim.getMoteWithID(KR);
  /* SAFE_KILL: Cooja leaves a ghost transmission when a radio is removed while transmitting
     (AbstractRadioMedium.unregisterRadioInterface), so wait until the root's radio is idle */
  if (CFG.SAFE_KILL && mt && mt.getInterfaces().getRadio().isTransmitting()) { return; }
  killDone = true; killT = T;
  if (mt) { sim.removeMote(mt); }
  logLine(0, "EVENT kill root=" + KR + (CFG.SAFE_KILL ? " wait=" + f3(T - CFG.KILL_AT) : ""));
}
function onFail() {
  failed = true; failT = T;
  pins = {};
  logLine(0, "FAIL_DETECT root=" + KR + " delay=" + f3(T - killT));
  if (!CFG.SDN) { return; }
  for (var k in nodes) {
    var nd = nodes[k], a = nd.alt;
    if (nd.dag === KR && a !== 0 && (a === SR || (nodes[a] && nodes[a].dag === SR))) {
      sendPin(SR, k, a, CFG.HOLD);
    }
  }
}

function tick() {
  /* FLIP_LOCAL: the clients toggle their own load (firmware); the driver only marks the time */
  if (CFG.FLIP_LOCAL) {
    if (T >= nextLocalFlip) { logLine(0, "EVENT flip local"); nextLocalFlip += CFG.FLIP_EVERY; }
  } else if (CFG.FLIP_AT > 0 && !flipDone && T >= CFG.FLIP_AT) { startFlip(); }
  if (flipDone) { retryFlip(); }
  if (CFG.KILL_AT > 0 && !killDone && T >= CFG.KILL_AT) { killRoot(); }
  /* Controller failure: decisions, lease renewals and queued commands all stop */
  if (CFG.CTRL_FAIL_AT > 0 && !ctrlDead && T >= CFG.CTRL_FAIL_AT) {
    ctrlDead = true; q = []; logLine(0, "EVENT ctrlfail pins=" + Object.keys(pins).join(","));
  }
  if (ctrlDead) { return; }
  if (killDone && !failed && T - rootAlive[KR] > CFG.FAIL_DETECT) { onFail(); }
  if (CFG.P4) { checkAcks(); }
  if (T >= nextEpoch) { epoch(); nextEpoch += CFG.EPOCH; }
  pump();
}

while (true) {
  T = time / 1000000;
  var m = String(msg);
  if (!done) {
    logLine(id, m);
    handle(m, id);
    tick();
    if (T >= CFG.DURATION) {
      logLine(0, "SUMMARY scenario=" + CFG.NAME + " moves=" + moves + " x1=" + f3(x[1]) + " x2=" + f3(x[2]) +
                 " J=" + f3(jain(x[1], x[2])) + " fail_detect=" + (failT < 0 ? -1 : f3(failT - killT)));
      out.flush(); out.close(); done = true;
      log.testOK();
    }
  }
  YIELD();
}
'''

def write_csc(template, out, cfg, seed, src=None, int_range=None, tx_range=None, rx_ratio=None):
    """Write one scenario: controller JS embedded in the template, with optional firmware/radio overrides."""
    js = JS.replace("__CFG__", json.dumps(cfg)).replace("__TIMEOUT__", str((cfg["DURATION"] + 120) * 1000))
    tree = ET.parse(template)
    root = tree.getroot()
    sim = root.find("simulation")
    sim.find("randomseed").text = str(seed)
    sim.find("title").text = os.path.splitext(os.path.basename(out))[0]
    rm = sim.find("radiomedium")
    for tag, v in (("interference_range", int_range), ("transmitting_range", tx_range), ("success_ratio_rx", rx_ratio)):
        if v is not None:
            rm.find(tag).text = str(float(v))
    src_dir = os.path.abspath(os.path.expanduser(src)) if src else V2 + "/src"
    rel = os.path.relpath(src_dir, os.path.dirname(os.path.abspath(out)))
    for mt in sim.findall("motetype"):
        mt.find("source").text = "[CONFIG_DIR]/" + rel + "/" + os.path.basename(mt.find("source").text)
    for p in list(root.findall("plugin")):
        if (p.text or "").strip().endswith("ScriptRunner"):
            root.remove(p)
    snippet = f"""<plugin>
    org.contikios.cooja.plugins.ScriptRunner
    <plugin_config>
      <script>{escape(js)}</script>
      <active>true</active>
    </plugin_config>
    <bounds x="610" y="1" height="400" width="600" z="0" />
  </plugin>"""
    root.append(ET.fromstring(snippet))
    tree.write(out, encoding="UTF-8", xml_declaration=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("template")
    ap.add_argument("--seeds", type=int, nargs="+", default=[1])
    ap.add_argument("--only", nargs="+", default=None, help="yalnizca bu senaryolar: " + ", ".join(SCEN))
    ap.add_argument("--duration", type=int, default=None, help="tum senaryolar icin sure (sn)")
    ap.add_argument("--kill-at", type=int, default=None)
    ap.add_argument("--set", nargs="*", default=[], help="parametre=deger (EPOCH, J_TH, MARGIN, K, COOLDOWN, ...)")
    ap.add_argument("--tag", default="", help="dosya adina eklenir")
    ap.add_argument("--src", default=None, help="mote kaynak klasoru (or. v2/src_x50); varsayilan: sablondaki")
    ap.add_argument("--int-range", type=float, default=None, help="UDGM interference range (m)")
    ap.add_argument("--rx-ratio", type=float, default=None, help="UDGM reception success ratio")
    ap.add_argument("--dump-js", action="store_true", help="yalnizca JS'i yazdir (ilk senaryo)")
    a = ap.parse_args()

    over = {}
    for kv in a.set:
        k, v = kv.split("=")
        try:
            over[k] = float(v) if "." in v else int(v)
        except ValueError:
            over[k] = v
    names = a.only or list(SCEN)
    os.makedirs(SIMS, exist_ok=True)
    os.makedirs(LOGS, exist_ok=True)
    for name in names:
        sdn, flip, kill, dur = SCEN[name]
        if a.duration:
            dur = a.duration
        if a.kill_at is not None and kill:
            kill = a.kill_at
        for seed in a.seeds:
            base = f"{name}{('_' + a.tag) if a.tag else ''}_s{seed}"
            cfg = dict(DEFAULTS, **over)
            cfg.update(NAME=name, SDN=sdn, FLIP_AT=flip, KILL_AT=kill, DURATION=dur, LOG=f"{LOGS}/{base}.log")
            if a.dump_js:
                print(JS.replace("__CFG__", json.dumps(cfg)).replace("__TIMEOUT__", str((dur + 120) * 1000)))
                return
            write_csc(a.template, f"{SIMS}/{base}.csc", cfg, seed, a.src, a.int_range, None, a.rx_ratio)
            print(f"{SIMS}/{base}.csc  (SDN={sdn} flip={flip} kill={kill} sure={dur}s seed={seed})")

if __name__ == "__main__":
    main()
