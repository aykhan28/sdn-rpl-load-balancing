#include "contiki.h"
#include "net/routing/routing.h"
#include "random.h"
#include "net/netstack.h"
#include "net/ipv6/simple-udp.h"
#include <stdint.h>
#include <inttypes.h>

#include <string.h>
#include "net/queuebuf.h"
#include "net/routing/rpl-lite/rpl.h"
#include "sdn-telemetry.h"

#include "sys/log.h"
#define LOG_MODULE "App"
#define LOG_LEVEL LOG_LEVEL_INFO

#define WITH_SERVER_REPLY  1
#define UDP_CLIENT_PORT	8765
#define UDP_SERVER_PORT	5678

#ifndef SEND_INTERVAL
#define SEND_INTERVAL (10 * CLOCK_SECOND)
#endif

static struct simple_udp_connection udp_conn;
static uint32_t rx_count = 0;

/*---------------------------------------------------------------------------*/
PROCESS(udp_client_process, "UDP client");
AUTOSTART_PROCESSES(&udp_client_process);
/*---------------------------------------------------------------------------*/
static uint8_t etx16(uint16_t metric) {
  uint16_t v = metric >> 3;            /* 128 => 16 (ETX 1.0) */
  return v > 254 ? 254 : (uint8_t)v;
}

static void fill_telem(uint8_t *out) {
  rpl_nbr_t *p = curr_instance.dag.preferred_parent;
  rpl_nbr_t *n, *best = NULL;
  uint8_t q = (uint8_t)(QUEUEBUF_CONF_NUM - queuebuf_numfree());
  uint8_t cur = p ? etx16(rpl_neighbor_get_link_metric(p)) : 0xFF;
  uint8_t bkp_etx = 0xFF;
  uint16_t bkp_id = 0;

  static uint32_t last_fwd;
  static uint32_t last_t;
  uint32_t now = (uint32_t)clock_time();
  uint32_t dt = now - last_t;
  uint32_t d = (uint32_t)uip_stat.ip.forwarded - last_fwd;
  uint32_t r = dt ? (d * 2UL * CLOCK_SECOND) / dt : 0;   /* paket / 2 sn */
  uint8_t txl = r > 255 ? 255 : (uint8_t)r;
  last_fwd = (uint32_t)uip_stat.ip.forwarded;
  last_t = now;

  for(n = nbr_table_head(rpl_neighbors); n != NULL;
      n = nbr_table_next(rpl_neighbors, n)) {
    if(n == p || !rpl_neighbor_is_acceptable_parent(n)) continue;
    if(n->rank >= curr_instance.dag.rank) continue;   /* loop güvenliği */
    if(best == NULL ||
       rpl_neighbor_rank_via_nbr(n) < rpl_neighbor_rank_via_nbr(best)) {
      best = n;
    }
  }
  if(best) {
    const uip_ipaddr_t *a = rpl_neighbor_get_ipaddr(best);
    bkp_id = a ? a->u8[15] : 0;
    bkp_etx = etx16(rpl_neighbor_get_link_metric(best));
  }
  out[0] = q;  out[1] = txl;  out[2] = cur;  out[3] = bkp_etx;
  out[4] = bkp_id & 0xFF;  out[5] = bkp_id >> 8;
}

static void
udp_rx_callback(struct simple_udp_connection *c,
         const uip_ipaddr_t *sender_addr,
         uint16_t sender_port,
         const uip_ipaddr_t *receiver_addr,
         uint16_t receiver_port,
         const uint8_t *data,
         uint16_t datalen)
{
  if(datalen == SDN_CMD_LEN && data[0] == SDN_REASSIGN_CMD) {
    uint16_t hold = data[2] | (data[3] << 8);
    int r = rpl_sdn_pin_parent(data[1], hold);
    LOG_INFO("SDN-ACT parent=%u hold=%u result=%d\n", data[1], hold, r);
    return;
  }
  uint32_t seq = 0;
  if(datalen >= 4) { memcpy(&seq, data, 4); }
  LOG_INFO("Received response seq %"PRIu32" from ", seq);
  LOG_INFO_6ADDR(sender_addr);
  LOG_INFO_("\n");
  rx_count++;
}
/*---------------------------------------------------------------------------*/
PROCESS_THREAD(udp_client_process, ev, data)
{
  static struct etimer periodic_timer;
  static uint8_t buf[SDN_PAYLOAD_LEN];
  uip_ipaddr_t dest_ipaddr;
  static uint32_t tx_count;
  static uint32_t missed_tx_count;

  PROCESS_BEGIN();

  /* Initialize UDP connection */
  simple_udp_register(&udp_conn, UDP_CLIENT_PORT, NULL,
                      UDP_SERVER_PORT, udp_rx_callback);

  etimer_set(&periodic_timer, random_rand() % SEND_INTERVAL);
  while(1) {
    PROCESS_WAIT_EVENT_UNTIL(etimer_expired(&periodic_timer));

    if(NETSTACK_ROUTING.node_is_reachable() &&
        NETSTACK_ROUTING.get_root_ipaddr(&dest_ipaddr)) {

      /* Print statistics every 10th TX */
      if(tx_count % 10 == 0) {
        LOG_INFO("Tx/Rx/MissedTx: %" PRIu32 "/%" PRIu32 "/%" PRIu32 "\n",
                 tx_count, rx_count, missed_tx_count);
      }

      /* Send to DAG root */
      LOG_INFO("Sending request %"PRIu32" to ", tx_count);
      LOG_INFO_6ADDR(&dest_ipaddr);
      LOG_INFO_("\n");
      memcpy(buf, &tx_count, 4);
      fill_telem(buf + 4);
      simple_udp_sendto(&udp_conn, buf, SDN_PAYLOAD_LEN, &dest_ipaddr);
      tx_count++;
    } else {
      LOG_INFO("Not reachable yet\n");
      if(tx_count > 0) {
        missed_tx_count++;
      }
    }

    /* Add some jitter */
   etimer_set(&periodic_timer, SEND_INTERVAL / 2 + (random_rand() % SEND_INTERVAL));
  }

  PROCESS_END();
}
/*---------------------------------------------------------------------------*/
