#include "contiki.h"
#include "net/routing/routing.h"
#include "net/routing/rpl-classic/rpl.h"
#include "net/routing/rpl-classic/rpl-private.h"
#include "net/netstack.h"
#include "net/ipv6/simple-udp.h"
#include "net/ipv6/uip.h"
#include "net/queuebuf.h"
#include "sys/energest.h"
#include "sys/node-id.h"
#include "random.h"
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include "sdn-telemetry.h"

#define UDP_CLIENT_PORT 8765
#define UDP_SERVER_PORT 5678

/* csma-output.c yamasi varsa o tanim kullanilir, yoksa bu zayif tanim (hep 0) */
uint16_t sdn_csma_drops __attribute__((weak));

static struct simple_udp_connection udp_conn;
static uint32_t tx_count, rx_count, missed_tx_count;
static uint8_t load_mode, flip_done;
static uint32_t tx_by_root[3];   /* packets sent, by the root (ID 1..3) of the DAG used */

PROCESS(udp_client_process, "UDP client");
AUTOSTART_PROCESSES(&udp_client_process);
/*---------------------------------------------------------------------------*/
/* Yuk dengesizligi: A grubu (ID 3..SDN_GROUP_A_MAX) ilk modda hizli, B yavas */
static clock_time_t
current_interval(void)
{
  int group_a = (node_id < 64) && (((uint64_t)SDN_GROUP_A_MASK >> node_id) & 1U);
  int heavy = load_mode ? !group_a : group_a;
  return heavy ? SDN_FAST_INTERVAL : SDN_SLOW_INTERVAL;
}
/*---------------------------------------------------------------------------*/
static uint8_t
etx16(uint16_t metric)
{
  uint16_t v = metric >> 3;   /* 128 => 16 (ETX 1.0) */
  return v > 254 ? 254 : (uint8_t)v;
}
/*---------------------------------------------------------------------------*/
static void
build_payload(uint8_t *b)
{
  static uint32_t last_fwd, last_t;
  rpl_instance_t *inst = rpl_get_default_instance();
  rpl_dag_t *dag = inst != NULL ? inst->current_dag : NULL;
  uint8_t dag_id = 0, par = 0, etx = 0xFF;
  uint8_t a_oth = 0, e_oth = 0xFF, a_same = 0, e_same = 0xFF;
  uint32_t now = (uint32_t)clock_time();
  uint32_t dt = now - last_t;
  uint32_t fwd = (uint32_t)uip_stat.ip.forwarded;
  uint32_t r = dt ? ((fwd - last_fwd) * 2UL * CLOCK_SECOND) / dt : 0;
  int q = QUEUEBUF_CONF_NUM - (int)queuebuf_numfree();

  last_fwd = fwd;
  last_t = now;

  if(dag != NULL) {
    dag_id = dag->dag_id.u8[15];
    if(dag->preferred_parent != NULL) {
      par = rpl_parent_get_ipaddr(dag->preferred_parent)->u8[15];
      etx = etx16(rpl_get_parent_link_metric(dag->preferred_parent));
    }
  }
  a_oth = rpl_sdn_best_alt_parent(1, &e_oth);
  a_same = rpl_sdn_best_alt_parent(0, &e_same);

  sdn_put32(b + SDN_O_SEQ, tx_count);
  sdn_put32(b + SDN_O_TSEND, now);
  b[SDN_O_Q] = q < 0 ? 0 : (q > 255 ? 255 : (uint8_t)q);
  b[SDN_O_FWD] = r > 255 ? 255 : (uint8_t)r;
  b[SDN_O_DAG] = dag_id;
  b[SDN_O_PAR] = par;
  b[SDN_O_ETX] = etx;
  b[SDN_O_ALT_OTH] = a_oth;
  b[SDN_O_ETX_OTH] = e_oth;
  b[SDN_O_ALT_SAME] = a_same;
  b[SDN_O_ETX_SAME] = e_same;
  b[SDN_O_MODE] = load_mode;
  b[SDN_O_QDROP] = sdn_csma_drops & 0xFF;
  b[SDN_O_QDROP + 1] = sdn_csma_drops >> 8;
}
/*---------------------------------------------------------------------------*/
static void
print_stat(void)
{
  energest_flush();
  printf("STAT src=%u t=%lu stx=%lu srx=%lu miss=%lu icmp_s=%lu icmp_r=%lu "
         "fwd=%lu ipdrop=%lu qdrop=%u sw=%lu es=%lu cpu=%lu lpm=%lu etx=%lu erx=%lu"
         " st=%lu,%lu,%lu" SDN_MAC_FMT SDN_RX_FMT "\n",
         node_id, (unsigned long)clock_seconds(),
         (unsigned long)tx_count, (unsigned long)rx_count,
         (unsigned long)missed_tx_count,
         (unsigned long)uip_stat.icmp.sent, (unsigned long)uip_stat.icmp.recv,
         (unsigned long)uip_stat.ip.forwarded, (unsigned long)uip_stat.ip.drop,
         (unsigned)sdn_csma_drops,
#if RPL_CONF_STATS
         (unsigned long)rpl_stats.parent_switch,
#else
         0UL,
#endif
         (unsigned long)ENERGEST_SECOND,
         (unsigned long)energest_type_time(ENERGEST_TYPE_CPU),
         (unsigned long)energest_type_time(ENERGEST_TYPE_LPM),
         (unsigned long)energest_type_time(ENERGEST_TYPE_TRANSMIT),
         (unsigned long)energest_type_time(ENERGEST_TYPE_LISTEN),
         (unsigned long)tx_by_root[0], (unsigned long)tx_by_root[1],
         (unsigned long)tx_by_root[2], SDN_MAC_ARGS, SDN_RX_ARGS);
}
/*---------------------------------------------------------------------------*/
static void
udp_rx_callback(struct simple_udp_connection *c,
                const uip_ipaddr_t *sender_addr, uint16_t sender_port,
                const uip_ipaddr_t *receiver_addr, uint16_t receiver_port,
                const uint8_t *data, uint16_t datalen)
{
  if(datalen == SDN_CMD_LEN && data[0] == SDN_CMD_PINACK) {
    static uint8_t ack[SDN_CMD_LEN];
    uint16_t hold = data[2] | (data[3] << 8);
    int res = rpl_sdn_pin_parent(data[1], hold);
    printf("ACT src=%u type=PIN par=%u hold=%u res=%d t=%lu ack=1\n",
           node_id, data[1], hold, res, (unsigned long)clock_seconds());
    ack[0] = SDN_ACK_PIN;
    ack[1] = node_id & 0xFF;
    ack[2] = data[1];
    ack[3] = (uint8_t)(res + 128);
    ack[4] = data[4];
    {
      /* The ACK goes to the root of the DODAG the node is in now: after a move to the other DODAG
       * the old root is no longer reachable in non-storing mode. */
      uip_ipaddr_t r;
      if(NETSTACK_ROUTING.node_is_reachable() && NETSTACK_ROUTING.get_root_ipaddr(&r)) {
        simple_udp_sendto(&udp_conn, ack, SDN_CMD_LEN, &r);
      } else {
        simple_udp_sendto(&udp_conn, ack, SDN_CMD_LEN, sender_addr);
      }
    }
    return;
  }
  if(datalen == SDN_CMD_LEN && data[0] == SDN_CMD_PIN) {
    uint16_t hold = data[2] | (data[3] << 8);
    int res = rpl_sdn_pin_parent(data[1], hold);
    printf("ACT src=%u type=PIN par=%u hold=%u res=%d t=%lu\n",
           node_id, data[1], hold, res, (unsigned long)clock_seconds());
    return;
  }
  if(datalen == SDN_CMD_LEN && data[0] == SDN_CMD_LOAD) {
    load_mode = data[1] ? 1 : 0;
    flip_done = 1;
    printf("ACT src=%u type=LOAD mode=%u t=%lu\n",
           node_id, load_mode, (unsigned long)clock_seconds());
    return;
  }
  rx_count++;   /* root'un yansittigi seq (4 bayt) */
}
/*---------------------------------------------------------------------------*/
PROCESS_THREAD(udp_client_process, ev, data)
{
  static struct etimer send_timer, stat_timer;
  static uint8_t buf[SDN_PAYLOAD_LEN];
  uip_ipaddr_t dest;
  clock_time_t iv;

  PROCESS_BEGIN();

  simple_udp_register(&udp_conn, UDP_CLIENT_PORT, NULL,
                      UDP_SERVER_PORT, udp_rx_callback);

  etimer_set(&send_timer, random_rand() % current_interval());
  etimer_set(&stat_timer, SDN_STAT_PERIOD);

  while(1) {
    PROCESS_WAIT_EVENT();
    if(ev != PROCESS_EVENT_TIMER) {
      continue;
    }

    if(etimer_expired(&stat_timer)) {
      print_stat();
      etimer_reset(&stat_timer);
    }

    if(etimer_expired(&send_timer)) {
      if(SDN_FLIP_AT_S > 0 && SDN_FLIP_EVERY_S == 0 && !flip_done && clock_seconds() >= SDN_FLIP_AT_S) {
        load_mode = 1;
        flip_done = 1;
        printf("ACT src=%u type=LOAD mode=1 t=%lu\n",
               node_id, (unsigned long)clock_seconds());
      }

#if SDN_FLIP_EVERY_S > 0
      if(clock_seconds() >= SDN_FLIP_AT_S) {
        uint8_t m = (((clock_seconds() - SDN_FLIP_AT_S) / SDN_FLIP_EVERY_S) & 1) ? 0 : 1;
        if(m != load_mode) {
          load_mode = m;
          printf("ACT src=%u type=LOAD mode=%u t=%lu\n",
                 node_id, load_mode, (unsigned long)clock_seconds());
        }
      }
#endif

      if(NETSTACK_ROUTING.node_is_reachable() &&
         NETSTACK_ROUTING.get_root_ipaddr(&dest)) {
        build_payload(buf);
        simple_udp_sendto(&udp_conn, buf, SDN_PAYLOAD_LEN, &dest);
        tx_count++;
        if(dest.u8[15] >= 1 && dest.u8[15] <= 3) {
          tx_by_root[dest.u8[15] - 1]++;
        }
      } else if(tx_count > 0) {
        missed_tx_count++;
      }

      iv = current_interval();
      etimer_set(&send_timer, iv / 2 + (random_rand() % iv));   /* ortalama = iv */
    }
  }

  PROCESS_END();
}
/*---------------------------------------------------------------------------*/
