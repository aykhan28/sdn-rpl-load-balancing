#!/bin/bash
# Phase-2 group analysis: PDR/delay tables (analyze.py), energy model, decision rule for every parameter set.
# Usage: phase2_report.sh GROUP [GROUP ...]   (EF needs EA, AB needs the main cells)
set -eu
cd "$(dirname "$0")/../.."
R=v2/results/phase2; PY=.venv/bin/python
for G in "$@"; do
  p=$(echo "$G" | tr 'A-Z' 'a-z')
  [ "$G" = EB ] && m='^eb_' || m="^${p}_"
  $PY v2/scripts/analyze.py --all --no-fig --jobs 4 --logs $R/logs --out $R/$G --match "$m" --window late:450:890 > $R/$G.analyze.txt
  $PY v2/scripts/energy_model.py runs --logs $R/logs --sims v2/sims/phase2 --out $R/energy_$G.csv --jobs 4 --match "$m" > /dev/null
  if [ "$G" = EF ]; then
    $PY v2/scripts/energy_model.py runs --logs $R/logs --sims v2/sims/phase2 --out $R/energy_EFref.csv --jobs 4 \
        --match '^ea_i100_x(1|10)_base_' --force-window late > /dev/null
  fi
done
head -1 $(ls $R/energy_*.csv | head -1) > $R/energy_all.csv
for f in $R/energy_*.csv; do [ "$f" = $R/energy_all.csv ] || tail -n +2 "$f" >> $R/energy_all.csv; done
mkdir -p $R/verdicts
for P in default ccr2 ccr4 ccr16 nophaselock check0.25ms check1ms rpl_unicast no_overhear overhear2; do
  $PY v2/scripts/energy_compare2.py --energy $R/energy_all.csv --analysis $R --out $R/verdicts/report_$P.md --params $P --csv $R/verdicts/verdicts_$P.csv > /dev/null
done
echo "done: $*"
