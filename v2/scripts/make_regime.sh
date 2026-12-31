#!/usr/bin/env bash
# Generate a firmware variant of v2/src with a scaled load.
# Usage: make_regime.sh K  -> v2/src_xK[SUFFIX]
#   Send intervals are 10 s / K (heavy) and 30 s / K (light); with the 14-client
#   template the total offered load is 0.9333 * K pkt/s.
# Optional environment (defaults keep the original behaviour):
#   SUFFIX=e0        directory suffix, required when any option below is set
#   ECHO=0           disable the 4-byte echo of the root
#   FLIP_AT=300 FLIP_EVERY=150   toggle the load profile locally in the clients
#   BIG=1            networks of up to 61 clients; odd node IDs are the heavy group
#   SRC=dir DEST=dir source and output directories (defaults v2/src, v2/src_xK[SUFFIX])
set -eu
K=${1:?"K required (integer >= 1)"}
V2=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
SUFFIX=${SUFFIX:-}
if [ -n "${ECHO:-}${FLIP_AT:-}${FLIP_EVERY:-}${BIG:-}" ] && [ -z "$SUFFIX" ]; then
  echo "SUFFIX is required with ECHO/FLIP_AT/FLIP_EVERY/BIG" >&2; exit 1
fi
S=${SRC:-$V2/src}; D=${DEST:-$V2/src_x$K$SUFFIX}   # SRC/DEST: Phase 2 uses v2/src2 -> v2/fw2/xK...
mkdir -p "$D"
cp "$S"/*.c "$S"/*.h "$S"/Makefile "$D"/
C=$D/project-conf.h
sed -i "s|^#define SDN_FAST_INTERVAL .*|#define SDN_FAST_INTERVAL ((10 * CLOCK_SECOND) / $K)|; s|^#define SDN_SLOW_INTERVAL .*|#define SDN_SLOW_INTERVAL ((30 * CLOCK_SECOND) / $K)|" "$C"
[ "$(grep -c "CLOCK_SECOND) / $K)" "$C")" -eq 2 ] || { echo "sed failed: $C" >&2; exit 1; }
add() { sed -i "s|^#endif\$|#define $1\n#endif|" "$C"; }
[ -z "${ECHO:-}" ] || add "SDN_ECHO $ECHO"
if [ -n "${FLIP_EVERY:-}" ]; then
  sed -i "s|^#define SDN_FLIP_AT_S .*|#define SDN_FLIP_AT_S ${FLIP_AT:?}|" "$C"
  add "SDN_FLIP_EVERY_S $FLIP_EVERY"
fi
if [ -n "${BIG:-}" ]; then
  sed -i "s|^#define SDN_GROUP_A_MASK .*|#define SDN_GROUP_A_MASK 0xAAAAAAAAAAAAAAAAULL|" "$C"
  add "SDN_MAXN 64"; add "NETSTACK_MAX_ROUTE_ENTRIES 64"; add "NBR_TABLE_CONF_MAX_NEIGHBORS 32"
fi
grep -hE "SDN_(FAST|SLOW)_INTERVAL|SDN_ECHO|FLIP|MASK|MAXN|ENTRIES|NEIGHBORS" "$C"
