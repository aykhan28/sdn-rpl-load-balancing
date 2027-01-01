#include "contiki.h"
#include "net/routing/routing.h"
#include "net/netstack.h"
#include "net/ipv6/simple-udp.h"
#include "net/ipv6/uip-sr.h"
#include <string.h>
#include "sdn-telemetry.h"

#include "sys/log.h"
#define LOG_MODULE "App"
#define LOG_LEVEL LOG_LEVEL_INFO

#define WITH_SERVER_REPLY  1
#define UDP_CLIENT_PORT	8765
#define UDP_SERVER_PORT	5678

/* ---- SDN parametreleri (makalede parametre olarak verilecek) ---- */
#ifndef SDN_K
#define SDN_K 2            /* epoch başına en fazla K ebeveyn değişimi */
#endif
#define EPOCH_S   30
#define HOLD_S    120
#define ROOT_ID   1
#define MAXN      20
#define W_LOAD    100      /* alpha */
#define W_Q       50       /* beta  */
#define W_ETX     50       /* gamma */
#define C_CAP     10       /* kapasite: pencere başına paket */
#define Q_MAX     8
#define THETA     50
#define LAMBDA    5        /* ETX kötüleşme cezası */
#define MARGIN    20       /* taşıma sonrası hedef skoru, p skorundan en az bu kadar düşük olmalı */
#define COOLDOWN_S 300      /* aynı düğüme tekrar dokunmama süresi (HOLD_S den büyük olmalı) */

typedef struct {
  uint8_t  seen, q, etx, bkp_etx, bkp_id;
  uint16_t tx4;            /* ~4 x yumuşatılmış tx_load */
  uint32_t hold_until;     /* saniye */
  uip_ipaddr_t addr;       /* komut için hedef adres */
  uint32_t bkp_t;          /* yedek bilginin son güncelleme zamanı (sn) */
} node_info_t;

static node_info_t nodes[MAXN];
static uint8_t par[MAXN];  /* par[id] = ebeveyn ID, 0 = yok */
static struct simple_udp_connection udp_conn;

PROCESS(udp_server_process, "UDP server");
AUTOSTART_PROCESSES(&udp_server_process);
/*---------------------------------------------------------------------------*/
static void
udp_rx_callback(struct simple_udp_connection *c,
         const uip_ipaddr_t *sender_addr, uint16_t sender_port,
         const uip_ipaddr_t *receiver_addr, uint16_t receiver_port,
         const uint8_t *data, uint16_t datalen)
{
  if(datalen >= SDN_PAYLOAD_LEN) {
    uint32_t seq; memcpy(&seq, data, 4);
    const uint8_t *t = data + 4;
    uint8_t id = sender_addr->u8[15];
    uint16_t b = t[4] | (t[5] << 8);
    LOG_INFO("TEL src=%u seq=%lu q=%u tx=%u etx=%u bid=%u betx=%u\n",
             id, (unsigned long)seq, t[0], t[1], t[2], b, t[3]);
    if(id < MAXN) {
      node_info_t *ni = &nodes[id];
      ni->seen = 1; uip_ipaddr_copy(&ni->addr, sender_addr); ni->q = t[0]; ni->etx = t[2];
      ni->tx4 = ni->tx4 - ni->tx4 / 4 + t[1];       /* EMA */
      if(b != 0) { ni->bkp_id = (uint8_t)b; ni->bkp_etx = t[3]; ni->bkp_t = clock_seconds(); }    }
  }
#if WITH_SERVER_REPLY
  simple_udp_sendto(&udp_conn, data, 4, sender_addr);
#endif
}
/*---------------------------------------------------------------------------*/
static void build_parents(void) {
  uip_sr_node_t *n;
  memset(par, 0, sizeof(par));
  for(n = uip_sr_node_head(); n != NULL; n = uip_sr_node_next(n)) {
    uint8_t c = n->link_identifier[7];
    if(c < MAXN && n->parent != NULL) {
      par[c] = n->parent->link_identifier[7];
    }
  }
}

/* x, anc'ın alt-ağacında mı? (x == anc dahil) */
static int is_desc(uint8_t x, uint8_t anc) {
  int guard = MAXN;
  while(x != 0 && guard-- > 0) {
    if(x == anc) return 1;
    x = par[x];
  }
  return 0;
}

static int score(uint8_t v) {
  int pen;
  if(v == ROOT_ID || v >= MAXN || !nodes[v].seen) return 0;
  pen = nodes[v].etx > 16 ? nodes[v].etx - 16 : 0;
  return W_LOAD * (nodes[v].tx4 / 4) / C_CAP
         + W_Q * nodes[v].q / Q_MAX
         + W_ETX * pen / 16;
}

#ifndef SDN_ACTUATE
#define SDN_ACTUATE 1       /* 0 = yalnızca logla */
#endif
static void __attribute__((unused)) send_reassign(uint8_t c, uint8_t newp) {
  uint8_t m[SDN_CMD_LEN] = { SDN_REASSIGN_CMD, newp, HOLD_S & 0xFF,
                             HOLD_S >> 8, (uint8_t)clock_seconds() };
  simple_udp_sendto(&udp_conn, m, SDN_CMD_LEN, &nodes[c].addr);
  LOG_INFO("SDN-CMD to=%u newp=%u hold=%u\n", c, newp, HOLD_S);
}

static void plan(void) {
  uint8_t sel_c[SDN_K], sel_b[SDN_K];
  int ns = 0, c, i;
  build_parents();

  for(c = 2; c < MAXN; c++) {
    if(nodes[c].seen) {
      LOG_INFO("NODE %d par=%u tx=%u q=%u etx=%u B=%d\n", c, par[c],
               nodes[c].tx4 / 4, nodes[c].q, nodes[c].etx, score(c));
    }
  }

  while(ns < SDN_K) {
    long best_gain = 0;
    int bc = -1;
    for(c = 2; c < MAXN; c++) {
      node_info_t *ni = &nodes[c];
      uint8_t p = par[c], b = ni->bkp_id;
      int L, bp, bb_after, conflict = 0;
      long gain;
      if(!ni->seen || p == 0 || p == ROOT_ID || b == 0 || b >= MAXN || b == p) continue;
      if(clock_seconds() - ni->bkp_t > 10) continue;     /* 10 sn'den eski yedek bilgisi güvenilmez */
      if(clock_seconds() < ni->hold_until) continue;
      if(is_desc(b, c)) continue;                       /* döngü kontrolü */
      bp = score(p);
      if(bp <= THETA) continue;                          /* p darboğaz değil */
      for(i = 0; i < ns; i++) {
        if(is_desc(c, sel_c[i]) || is_desc(sel_c[i], c) ||
           is_desc(b, sel_c[i]) || is_desc(sel_b[i], c)) { conflict = 1; break; }
      }
      if(conflict) continue;
      L = ni->tx4 / 4 + 1;                               /* c'nin p'ye bindirdiği yük */
      bb_after = score(b) + W_LOAD * L / C_CAP;
      if(bb_after + MARGIN >= bp) continue;
      gain = (long)L * (bp - bb_after) - LAMBDA * ((int)ni->bkp_etx - (int)ni->etx);
      if(gain > best_gain) { best_gain = gain; bc = c; }
    }
    if(bc < 0) break;
    {
      uint8_t p = par[bc], b = nodes[bc].bkp_id;
      uint16_t mv = (nodes[bc].tx4 / 4 + 1) * 4;
      LOG_INFO("PLAN move %d: %u -> %u gain=%ld Bp=%d Bb=%d\n", bc, p, b,
               best_gain, score(p), score(b));
      #if SDN_ACTUATE
        send_reassign((uint8_t)bc, b);
      #endif
      sel_c[ns] = bc; sel_b[ns] = b; ns++;
      nodes[bc].hold_until = clock_seconds() + COOLDOWN_S;
      nodes[p].tx4 = nodes[p].tx4 > mv ? nodes[p].tx4 - mv : 0;   /* çalışma kopyası */
      nodes[b].tx4 += mv;
    }
  }
  LOG_INFO("PLAN epoch done: %d/%d moves\n", ns, SDN_K);
}
/*---------------------------------------------------------------------------*/
PROCESS_THREAD(udp_server_process, ev, data)
{
  static struct etimer ep;
  PROCESS_BEGIN();

  NETSTACK_ROUTING.root_start();
  simple_udp_register(&udp_conn, UDP_SERVER_PORT, NULL,
                      UDP_CLIENT_PORT, udp_rx_callback);

  etimer_set(&ep, EPOCH_S * CLOCK_SECOND);
  while(1) {
    PROCESS_WAIT_EVENT_UNTIL(etimer_expired(&ep));
    etimer_reset(&ep);
    plan();
  }
  PROCESS_END();
}