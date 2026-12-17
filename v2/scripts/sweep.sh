#!/usr/bin/env bash
# Kullanim: ./sweep.sh "10 25 50 75 100" [seed_listesi="1"] [sure=400]
KS=${1:-"10 25 50 75 100"}; SEEDS=${2:-1}; DUR=${3:-400}
V2=$HOME/sdn-rpl/v2
for K in $KS; do
  bash "$V2/scripts/make_regime.sh" "$K" > /dev/null || exit 1
  ONLY="s1_base" TAG="x$K" MS_ARGS="--src $V2/src_x$K --duration $DUR --tag x$K" "$V2/scripts/run_all.sh" $SEEDS
done
python3 "$V2/scripts/sweep_report.py"
