#include "contiki.h"
#include "net/routing/routing.h"
#include "net/netstack.h"
#include "net/ipv6/simple-udp.h"
#include "net/ipv6/uip.h"
#include "net/ipv6/uip-ds6.h"
#include "dev/serial-line.h"
#include "sys/node-id.h"
#include "sys/energest.h"
#include <stdio.h>
#include <string.h>
#include "sdn-telemetry.h"

#define UDP_CLIENT_PORT 8765
#define UDP_SERVER_PORT 5678
#define MAXN SDN_MAXN

static struct simple_udp_connection udp_conn;
static uip_ipaddr_t node_addr[MAXN];
static uint8_t node_known[MAXN];
static uint32_t rx_total, cmd_total;
extern uint16_t sdn_csma_drops;

PROCESS(udp_server_process, "UDP server (SDN root)");
AUTOSTART_PROCESSES(&udp_server_process);
/*---------------------------------------------------------------------------*/
/* Veri paketi: telemetriyi seri porta (TEL satiri) bas, seq'i yansit */
static void
udp_rx_callback(struct simple_udp_connection *c,
                const uip_ipaddr_t *sender_addr, uint16_t sender_port,
                const uip_ipaddr_t *receiver_addr, uint16_t receiver_port,
                const uint8_t *data, uint16_t datalen)
{
  uint8_t src = sender_addr->u8[15];
  int32_t dly;
  unsigned hop;

  if(datalen == SDN_CMD_LEN && data[0] == SDN_ACK_PIN) {
    printf("RACT root=%u src=%u par=%u res=%d nonce=%u t=%lu\n", node_id, data[1], data[2],
           (int)data[3] - 128, data[4], (unsigned long)clock_seconds());
    return;
  }
  if(datalen < SDN_PAYLOAD_LEN) {
    return;
  }
  dly = (int32_t)((uint32_t)clock_time() - sdn_get32(data + SDN_O_TSEND));
  dly = dly * 1000 / (int32_t)CLOCK_SECOND;          /* ms */
  hop = UIP_TTL - UIP_IP_BUF->ttl + 1;               /* link sayisi */

  if(src < MAXN) {
    uip_ipaddr_copy(&node_addr[src], sender_addr);
    node_known[src] = 1;
  }
  rx_total++;

  printf("TEL root=%u src=%u seq=%lu dly=%ld hop=%u dag=%u par=%u etx=%u "
         "alt=%u aetx=%u salt=%u setx=%u q=%u qd=%u fwd=%u mode=%u t=%lu\n",
         node_id, src, (unsigned long)sdn_get32(data + SDN_O_SEQ),
         (long)dly, hop,
         data[SDN_O_DAG], data[SDN_O_PAR], data[SDN_O_ETX],
         data[SDN_O_ALT_OTH], data[SDN_O_ETX_OTH],
         data[SDN_O_ALT_SAME], data[SDN_O_ETX_SAME],
         data[SDN_O_Q], data[SDN_O_QDROP] | (data[SDN_O_QDROP + 1] << 8),
         data[SDN_O_FWD], data[SDN_O_MODE],
         (unsigned long)clock_seconds());

#if SDN_ECHO
  simple_udp_sendto(&udp_conn, data, 4, sender_addr);
#endif
}
/*---------------------------------------------------------------------------*/
/* Dugume komut gonder (PIN veya LOAD) */
static void
send_cmd(uint8_t type, uint8_t node, uint8_t arg, uint16_t arg2)
{
  static uint8_t nonce;
  uip_ipaddr_t dst;
  uint8_t m[SDN_CMD_LEN];

  if(node < MAXN && node_known[node]) {
    uip_ipaddr_copy(&dst, &node_addr[node]);
  } else {
    uip_ds6_addr_t *me = uip_ds6_get_global(ADDR_PREFERRED);
    if(me == NULL) {
      printf("ERR root=%u cmd=noaddr\n", node_id);
      return;
    }
    uip_ipaddr_copy(&dst, &me->ipaddr); /* Cooja adresi: fd00::2NN:NN:NN:NN */
    dst.u8[8] = 0x02;
    dst.u8[9] = dst.u8[11] = dst.u8[13] = dst.u8[15] = node;
    dst.u8[10] = dst.u8[12] = dst.u8[14] = 0;
  }

  m[0] = type;
  m[1] = arg;
  m[2] = arg2 & 0xFF;
  m[3] = arg2 >> 8;
  m[4] = ++nonce;
  simple_udp_sendto(&udp_conn, m, SDN_CMD_LEN, &dst);
  cmd_total++;
  printf("CMD root=%u type=%s node=%u arg=%u arg2=%u t=%lu\n", node_id,
         type == SDN_CMD_PIN ? "PIN" : (type == SDN_CMD_PINACK ? "PINA" : "LOAD"), node, arg, arg2,
         (unsigned long)clock_seconds());
}
/*---------------------------------------------------------------------------*/
/* Seri komutlar: "PIN <dugum> <yeni_ebeveyn> <hold_sn>" ve "LOAD <dugum> <mod>" */
static void
handle_serial(const char *line)
{
  unsigned a, b, c;
  if(sscanf(line, "PINA %u %u %u", &a, &b, &c) == 3) {
    send_cmd(SDN_CMD_PINACK, a, b, c);
  } else if(sscanf(line, "PIN %u %u %u", &a, &b, &c) == 3) {
    send_cmd(SDN_CMD_PIN, a, b, c);
  } else if(sscanf(line, "LOAD %u %u", &a, &b) == 2) {
    send_cmd(SDN_CMD_LOAD, a, b, 0);
  } else {
    printf("ERR root=%u cmd=%s\n", node_id, line);
  }
}
/*---------------------------------------------------------------------------*/
PROCESS_THREAD(udp_server_process, ev, data)
{
  static struct etimer rstat_timer;

  PROCESS_BEGIN();

  NETSTACK_ROUTING.root_start();
  simple_udp_register(&udp_conn, UDP_SERVER_PORT, NULL,
                      UDP_CLIENT_PORT, udp_rx_callback);

  etimer_set(&rstat_timer, SDN_RSTAT_PERIOD);

  while(1) {
    PROCESS_WAIT_EVENT();
    if(ev == serial_line_event_message && data != NULL) {
      handle_serial((const char *)data);
    } else if(ev == PROCESS_EVENT_TIMER && etimer_expired(&rstat_timer)) {
      energest_flush();
      printf("RSTAT root=%u t=%lu rx=%lu cmd=%lu icmp_s=%lu icmp_r=%lu ipsent=%lu iprecv=%lu"
             " qdrop=%u etx=%lu erx=%lu es=%lu" SDN_MAC_FMT "\n",
             node_id, (unsigned long)clock_seconds(),
             (unsigned long)rx_total, (unsigned long)cmd_total,
             (unsigned long)uip_stat.icmp.sent, (unsigned long)uip_stat.icmp.recv,
             (unsigned long)uip_stat.ip.sent, (unsigned long)uip_stat.ip.recv,
             (unsigned)sdn_csma_drops,
             (unsigned long)energest_type_time(ENERGEST_TYPE_TRANSMIT),
             (unsigned long)energest_type_time(ENERGEST_TYPE_LISTEN),
             (unsigned long)ENERGEST_SECOND, SDN_MAC_ARGS);
      etimer_reset(&rstat_timer);
    }
  }

  PROCESS_END();
}
/*---------------------------------------------------------------------------*/
