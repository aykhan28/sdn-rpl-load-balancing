#!/usr/bin/env bash
# Kullanim: ./run_all.sh 1 2 3
#           ONLY="s2_sdn" ./run_all.sh 1          (yalniz bu senaryolar)
#           FORCE=1 ./run_all.sh 1 2 3            (bitmis loglari da yeniden kos)
#           TMO=1800 STALL=240 ./run_all.sh 1 2 3 (toplam zaman asimi / log degismeme siniri, sn)
set -u
SEEDS=("$@"); [ ${#SEEDS[@]} -eq 0 ] && SEEDS=(1 2 3)
V2=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
# Always use the vendored tree; an inherited CNG_PATH must not redirect the run to another checkout.
CNG=$(cd "$V2/../third_party/contiki-ng" && pwd) || exit 1
PY=$V2/../.venv/bin/python3; [ -x "$PY" ] || PY=python3
SCEN=${ONLY:-"s1_base s2_sdn s3_base_flip s3_sdn_flip s4_base_kill s4_sdn_kill"}
TMO=${TMO:-1800}; STALL=${STALL:-240}
mkdir -p "$V2/results/logs"
"$PY" "$V2/scripts/make_scenarios.py" "${TPL:-$V2/sims/tr_tpl.csc}" --seeds "${SEEDS[@]}" --only $SCEN ${MS_ARGS:-} > /dev/null || exit 1
for sc in $SCEN; do
  for s in "${SEEDS[@]}"; do
    name=${sc}${TAG:+_$TAG}_s${s}; log=$V2/results/logs/$name.log; out=$V2/results/logs/$name.out
    if [ -z "${FORCE:-}" ] && grep -q "SUMMARY" "$log" 2>/dev/null; then echo "[atla  ] $name (bitmis log var)"; continue; fi
    echo "[kos   ] $name  $(date +%H:%M:%S)"
    pat="--no-gui --contiki=$CNG $V2/sims/$name.csc"
    rm -f "$log"
    ( cd "$CNG/tools/cooja" && exec ./gradlew run --args="$pat" > "$out" 2>&1 ) &
    pid=$!; t0=$(date +%s); last=$t0; lsz=-1; why=""
    while kill -0 $pid 2>/dev/null; do
      if grep -q "SUMMARY" "$log" 2>/dev/null; then sleep 3; why="SUMMARY goruldu, Cooja kapatildi"; break; fi
      now=$(date +%s); sz=$(stat -c %s "$log" 2>/dev/null || echo 0)
      if [ "$sz" != "$lsz" ]; then lsz=$sz; last=$now; fi
      if [ $((now - last)) -gt "$STALL" ]; then why="takildi (log ${STALL} sn degismedi)"; break; fi
      if [ $((now - t0)) -gt "$TMO" ]; then why="zaman asimi"; break; fi
      sleep 2
    done
    pkill -f -- "$pat" 2>/dev/null; sleep 2; pkill -9 -f -- "$pat" 2>/dev/null
    wait $pid 2>/dev/null
    if grep -q "SUMMARY" "$log" 2>/dev/null; then
      echo "[tamam ] $name  $(date +%H:%M:%S)${why:+ ($why)}"
    else
      echo "[HATA  ] $name: ${why:-surec SUMMARY yazmadan bitti} -> $out"; tail -4 "$out"
    fi
  done
done
echo "bitti. Analiz: python3 $V2/scripts/analyze.py"
