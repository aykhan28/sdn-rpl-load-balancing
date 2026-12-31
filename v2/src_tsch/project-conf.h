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
#define SDN_GROUP_A_MASK 0x6D88UL
#define SDN_FAST_INTERVAL (10 * CLOCK_SECOND)
#define SDN_SLOW_INTERVAL (30 * CLOCK_SECOND)
#define SDN_FLIP_AT_S 0

#define SDN_STAT_PERIOD (30 * CLOCK_SECOND)
#define SDN_RSTAT_PERIOD (10 * CLOCK_SECOND)

/* Phase 2: TSCH + Orchestra (receiver-based, RPL non-storing). Variants override these. */
#ifndef SDN_ORCH_ROOT_RULE
#define SDN_ORCH_ROOT_RULE 0
#endif
#if SDN_ORCH_ROOT_RULE
#define ORCHESTRA_CONF_RULES { &eb_per_time_source, &unicast_per_neighbor_rpl_ns, &special_for_root, &default_common }
#else
#define ORCHESTRA_CONF_RULES { &eb_per_time_source, &unicast_per_neighbor_rpl_ns, &default_common }
#endif
#define TSCH_SCHEDULE_CONF_WITH_6TISCH_MINIMAL 0
#define TSCH_CONF_WITH_LINK_SELECTOR 1

#endif
