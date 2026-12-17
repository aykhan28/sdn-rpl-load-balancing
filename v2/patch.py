import sys
s = open(sys.argv[1]).read()
helpers = r'''/*---------------------------------------------------------------------------*/
/* SDN: DAG'lar arasi ebeveyn sabitleme (hold-time'li) */
static rpl_parent_t *sdn_pinned = NULL;
static clock_time_t sdn_pin_until = 0;

static int
sdn_pin_active(void)
{
  rpl_parent_t *p;
  if(sdn_pinned == NULL || (int32_t)(clock_time() - sdn_pin_until) >= 0) {
    return 0;
  }
  for(p = nbr_table_head(rpl_parents); p != NULL; p = nbr_table_next(rpl_parents, p)) {
    if(p == sdn_pinned) {
      return p->dag != NULL && p->dag->used && p->rank != RPL_INFINITE_RANK;
    }
  }
  return 0;
}
'''
a = "static void\nrpl_set_preferred_parent(rpl_dag_t *dag, rpl_parent_t *p)"
assert a in s, "anchor1"
s = s.replace(a, helpers + "/*---------------------------------------------------------------------------*/\n" + a, 1)
a = "  /* Look for best parent (regardless of freshness) */\n  rpl_parent_t *best = best_parent(dag, 0);\n"
assert a in s, "anchor2"
s = s.replace(a, "  rpl_parent_t *best;\n\n  if(sdn_pin_active() && sdn_pinned->dag == dag) {\n    rpl_set_preferred_parent(dag, sdn_pinned);\n    dag->rank = rpl_rank_via_parent(sdn_pinned);\n    return dag->preferred_parent;\n  }\n\n  /* Look for best parent (regardless of freshness) */\n  best = best_parent(dag, 0);\n", 1)
a = "  if(best_dag == NULL) {\n    /* No parent found: the calling function needs to handle this problem. */"
assert a in s, "anchor3"
s = s.replace(a, "  if(sdn_pin_active() && sdn_pinned->dag->preferred_parent == sdn_pinned) {\n    best_dag = sdn_pinned->dag;\n  }\n\n" + a, 1)
api = r'''/*---------------------------------------------------------------------------*/
/* SDN: id (IPv6 son bayti) ile verilen ebeveyni (herhangi bir DAG'da) sabitle.
 * 0 = uygulandi, 1 = zaten bu ebeveyn, -1 = bulunamadi, -2 = uygun degil,
 * -4 = kok, -5 = DAG secimi basarisiz */
int
rpl_sdn_pin_parent(uint8_t id, uint16_t hold_s)
{
  rpl_instance_t *instance = rpl_get_default_instance();
  rpl_parent_t *p;
  if(instance == NULL || instance->current_dag == NULL) {
    return -1;
  }
  if(rpl_dag_root_is_root()) {
    return -4;
  }
  for(p = nbr_table_head(rpl_parents); p != NULL; p = nbr_table_next(rpl_parents, p)) {
    const uip_ipaddr_t *a = rpl_parent_get_ipaddr(p);
    if(a == NULL || a->u8[15] != id || p->dag == NULL || !p->dag->used) {
      continue;
    }
    if(p == instance->current_dag->preferred_parent) {
      return 1;
    }
    if(p->rank == RPL_INFINITE_RANK || !acceptable_rank(p->dag, rpl_rank_via_parent(p))) {
      return -2;
    }
    sdn_pinned = p;
    sdn_pin_until = clock_time() + (clock_time_t)hold_s * CLOCK_SECOND;
    return rpl_select_dag(instance, p) == NULL ? -5 : 0;
  }
  return -1;
}
/*---------------------------------------------------------------------------*/
/* SDN telemetri: other=1 -> mevcut DAG disindaki, other=0 -> ayni DAG'daki
 * (tercih edilen disinda) en iyi ebeveyn. Dondurur: id (yoksa 0), etx x16. */
uint8_t
rpl_sdn_best_alt_parent(int other, uint8_t *etx16)
{
  rpl_instance_t *instance = rpl_get_default_instance();
  rpl_parent_t *p, *best = NULL;
  if(instance == NULL || instance->current_dag == NULL) {
    return 0;
  }
  for(p = nbr_table_head(rpl_parents); p != NULL; p = nbr_table_next(rpl_parents, p)) {
    if(p->dag == NULL || !p->dag->used || p->rank == RPL_INFINITE_RANK ||
       p == instance->current_dag->preferred_parent) {
      continue;
    }
    if((p->dag != instance->current_dag) != (other != 0)) {
      continue;
    }
    if(best == NULL || rpl_rank_via_parent(p) < rpl_rank_via_parent(best)) {
      best = p;
    }
  }
  if(best == NULL) {
    return 0;
  }
  *etx16 = (uint8_t)(rpl_get_parent_link_metric(best) >> 3);
  return rpl_parent_get_ipaddr(best)->u8[15];
}
'''
a = "int\nrpl_process_parent_event(rpl_instance_t *instance, rpl_parent_t *p)"
assert a in s, "anchor4"
s = s.replace(a, api + "/*---------------------------------------------------------------------------*/\n" + a, 1)
open(sys.argv[2], "w").write(s)
print("ok")
