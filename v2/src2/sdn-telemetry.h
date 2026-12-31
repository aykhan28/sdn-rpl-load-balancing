#ifndef SDN_TELEMETRY_H_
#define SDN_TELEMETRY_H_

#include <stdint.h>
#include <string.h>

/* Varsayilanlar (project-conf.h ile gecersiz kilinir) */
#ifndef SDN_GROUP_A_MASK
#define SDN_GROUP_A_MASK 0x3F8UL
#endif
#ifndef SDN_FAST_INTERVAL
#define SDN_FAST_INTERVAL (10 * CLOCK_SECOND)
#endif
#ifndef SDN_SLOW_INTERVAL
#define SDN_SLOW_INTERVAL (30 * CLOCK_SECOND)
#endif
#ifndef SDN_FLIP_AT_S
#define SDN_FLIP_AT_S 600
#endif
#ifndef SDN_STAT_PERIOD
#define SDN_STAT_PERIOD (30 * CLOCK_SECOND)
#endif
#ifndef SDN_RSTAT_PERIOD
#define SDN_RSTAT_PERIOD (10 * CLOCK_SECOND)
#endif

/* Root echo (4 B) for every data packet: 1 = original behaviour */
#ifndef SDN_ECHO
#define SDN_ECHO 1
#endif
/* > 0: toggle the load profile locally every N s, starting at SDN_FLIP_AT_S */
#ifndef SDN_FLIP_EVERY_S
#define SDN_FLIP_EVERY_S 0
#endif
#ifndef SDN_MAXN
#define SDN_MAXN 32
#endif

/* Measurement counters kept by the csma-output.c patch (see there for the classes) */
#define SDN_NCLASS 5
extern uint32_t sdn_mac_qfull[SDN_NCLASS], sdn_mac_noack[SDN_NCLASS], sdn_mac_coll[SDN_NCLASS];
extern uint32_t sdn_mac_txframes[SDN_NCLASS], sdn_mac_txbytes[SDN_NCLASS];
#define SDN_L5(a) (unsigned long)(a)[0], (unsigned long)(a)[1], (unsigned long)(a)[2], \
                  (unsigned long)(a)[3], (unsigned long)(a)[4]
/* Lists are ordered data,echo,rpl,cmd,other */
#define SDN_MAC_FMT " mq=%lu,%lu,%lu,%lu,%lu mn=%lu,%lu,%lu,%lu,%lu mc=%lu,%lu,%lu,%lu,%lu" \
                    " mf=%lu,%lu,%lu,%lu,%lu mb=%lu,%lu,%lu,%lu,%lu"
/* Phase 2 received-side counters (csma.c): frames,bytes */
extern uint32_t sdn_mac_rxu[2], sdn_mac_rxb[2], sdn_mac_rxo[2];
#define SDN_RX_FMT " ru=%lu,%lu rb=%lu,%lu ro=%lu,%lu"
#define SDN_RX_ARGS (unsigned long)sdn_mac_rxu[0], (unsigned long)sdn_mac_rxu[1], \
                    (unsigned long)sdn_mac_rxb[0], (unsigned long)sdn_mac_rxb[1], \
                    (unsigned long)sdn_mac_rxo[0], (unsigned long)sdn_mac_rxo[1]
#define SDN_MAC_ARGS SDN_L5(sdn_mac_qfull), SDN_L5(sdn_mac_noack), SDN_L5(sdn_mac_coll), \
                     SDN_L5(sdn_mac_txframes), SDN_L5(sdn_mac_txbytes)

/* Komutlar (root -> dugum), 5 bayt: [tip][arg][arg2_lo][arg2_hi][nonce]
 * PIN : arg = yeni ebeveyn ID, arg2 = hold (sn)
 * LOAD: arg = yuk modu (0 normal, 1 tersine) */
#define SDN_CMD_PIN 0xA5
#define SDN_CMD_LOAD 0xA6
#define SDN_CMD_LEN 5
/* Phase 2: PIN that asks for an in-band acknowledgement (controller arms with P4).
 * The node answers the root with a 5-byte ACK: [SDN_ACK_PIN][node][par][res + 128][nonce] */
#define SDN_CMD_PINACK 0xA8
#define SDN_ACK_PIN 0xA9
#define SDN_REASSIGN_CMD SDN_CMD_PIN

/* Veri paketi (dugum -> root), 20 bayt */
#define SDN_PAYLOAD_LEN 20
#define SDN_O_SEQ 0       /* 4 bayt: sira numarasi */
#define SDN_O_TSEND 4     /* 4 bayt: gonderim zamani (clock_time tick) */
#define SDN_O_Q 8         /* kuyruk doluluk (kullanimdaki queuebuf) */
#define SDN_O_FWD 9       /* son pencerede forward edilen paket / 2 sn */
#define SDN_O_DAG 10      /* mevcut DAG kok ID */
#define SDN_O_PAR 11      /* tercih edilen ebeveyn ID */
#define SDN_O_ETX 12      /* ebeveyn ETX x16 (255 = yok) */
#define SDN_O_ALT_OTH 13  /* diger DAG'daki en iyi alternatif ebeveyn ID (0 = yok) */
#define SDN_O_ETX_OTH 14
#define SDN_O_ALT_SAME 15 /* ayni DAG'daki en iyi alternatif ebeveyn ID */
#define SDN_O_ETX_SAME 16
#define SDN_O_MODE 17     /* yuk modu */
#define SDN_O_QDROP 18    /* 2 bayt: kuyruk tasmasi nedeniyle dusen paket sayaci */

static inline void
sdn_put32(uint8_t *p, uint32_t v)
{
  memcpy(p, &v, 4);
}

static inline uint32_t
sdn_get32(const uint8_t *p)
{
  uint32_t v;
  memcpy(&v, p, 4);
  return v;
}

#endif /* SDN_TELEMETRY_H_ */
