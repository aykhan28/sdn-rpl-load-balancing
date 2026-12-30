#!/usr/bin/env bash
# Kullanim: ./make_regime.sh K   -> v2/src_xK  (araliklar 10 s/K ve 30 s/K; toplam sunulan yuk = 0.9333*K pkt/s)
set -eu
K=${1:?"K gerekli (tam sayi >= 1)"}
V2=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
S=$V2/src; D=$V2/src_x$K
rm -rf "$D"; mkdir -p "$D"
cp "$S"/*.c "$S"/*.h "$S"/Makefile "$D"/
sed -i "s|^#define SDN_FAST_INTERVAL .*|#define SDN_FAST_INTERVAL ((10 * CLOCK_SECOND) / $K)|; s|^#define SDN_SLOW_INTERVAL .*|#define SDN_SLOW_INTERVAL ((30 * CLOCK_SECOND) / $K)|" "$D/project-conf.h"
[ "$(grep -c "CLOCK_SECOND) / $K)" "$D/project-conf.h")" -eq 2 ] || { echo "sed basarisiz: $D/project-conf.h" >&2; exit 1; }
grep -n "SDN_FAST_INTERVAL\|SDN_SLOW_INTERVAL" "$D/project-conf.h"
