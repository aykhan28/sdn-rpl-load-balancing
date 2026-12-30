#ifndef PROJECT_CONF_H_
#define PROJECT_CONF_H_

/* RPL (classic, non-storing, en fazla 2 DAG) */
#define RPL_CONF_MOP RPL_MOP_NON_STORING
#define RPL_CONF_MAX_DAG_PER_INSTANCE 2
#define RPL_CONF_STATS 1
#define LOG_CONF_LEVEL_RPL LOG_LEVEL_WARN

/* Olcum sayaclari */
#define UIP_CONF_STATISTICS 1
#define ENERGEST_CONF_ON 1

/* Yuk profili: A grubu = ID 3..9 (ilk 600 sn hizli), digerleri yavas; 600. sn'de tersine */
#define SDN_GROUP_A_MASK 0xAAAAAAAAAAAAAAAAULL
#define SDN_FAST_INTERVAL ((10 * CLOCK_SECOND) / 25)
#define SDN_SLOW_INTERVAL ((30 * CLOCK_SECOND) / 25)
#define SDN_FLIP_AT_S 0

#define SDN_STAT_PERIOD (30 * CLOCK_SECOND)
#define SDN_RSTAT_PERIOD (10 * CLOCK_SECOND)

#define SDN_MAXN 64
#define NETSTACK_MAX_ROUTE_ENTRIES 64
#define NBR_TABLE_CONF_MAX_NEIGHBORS 32
#endif
