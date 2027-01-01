#ifndef SDN_TELEMETRY_H_
#define SDN_TELEMETRY_H_
#include <stdint.h>

#define SDN_TELEM_LEN 6
/* Payload: [4B seq][6B telemetri]  (little-endian, doğrudan memcpy) */
#define SDN_PAYLOAD_LEN (4 + SDN_TELEM_LEN)

typedef struct {
  uint8_t  queue_occ;   /* kullanımdaki queuebuf sayısı */
  uint8_t  tx_load;     /* şimdilik 0, sonraki adımda dolduracağız */
  uint8_t  cur_etx;     /* ETX x16 (metric >> 3), 0xFF = yok */
  uint8_t  bkp_etx;     /* yedek ebeveyn ETX x16, 0xFF = yok */
  uint16_t bkp_id;      /* yedek ebeveynin düğüm ID'si (IPv6 son bayt), 0 = yok */
} sdn_telem_t;

#define SDN_REASSIGN_CMD 0xA5
#define SDN_CMD_LEN 5   /* [0xA5][yeni_ebeveyn_id][hold_lo][hold_hi][nonce] */
#endif