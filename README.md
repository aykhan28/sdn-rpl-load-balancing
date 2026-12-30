# sdn-rpl-load-balancing

SDN-controlled load balancing for a two-root RPL/6LoWPAN network on Contiki-NG and Cooja
(Assignment 1). A centralized controller running in the Cooja Simulation Script Runner
reads in-band telemetry from both roots and re-parents border nodes across DODAGs with
soft-state leases, raising the Jain fairness index of root loads from 0.80 to 0.97–0.99
without PDR loss.

## Repository layout

```
.
├── v2/                         # Final implementation (the one in the report)
│   ├── contiki-classic-sdn.patch   # Contiki-NG c02eedae kernel patch (rpl-classic + csma)
│   ├── src/                        # Firmware (udp-client.c, udp-server.c, headers, Makefile)
│   ├── src_x<K>/                   # Traffic-scaled firmware variants (congested regime)
│   ├── sims/                       # Cooja .csc templates and generated scenarios
│   ├── scripts/                    # Controller generator, batch runner, analysis
│   ├── results/legacy-2026-12/     # Assignment 1 results: summary tables (CSV/MD), figures (PNG)
│   ├── results/analysis*/          # Output of new analysis runs
│   └── README.md                   # Build and run instructions
├── src/, sims/, scripts/       # First prototype (v1), kept for reference
├── contiki-sdn.patch           # v1 kernel patch
├── rapor.tex                   # Report source (Turkish)
└── scripts/package_submission.py   # Builds the submission archive
```

Contiki-NG itself is not vendored: only the patch is tracked. Simulation logs
(~900 MB) are excluded; they are reproduced by the runner.

## Quick start

```bash
# Run from the repository root
git clone https://github.com/contiki-ng/contiki-ng.git third_party/contiki-ng
git -C third_party/contiki-ng checkout c02eedae
git -C third_party/contiki-ng submodule update --init --recursive --jobs 8
git -C third_party/contiki-ng apply ../../v2/contiki-classic-sdn.patch

python3 -m venv .venv && .venv/bin/pip install matplotlib scipy

make -C v2/src TARGET=cooja udp-client.cooja udp-server.cooja
v2/scripts/run_all.sh 1 2 3 && .venv/bin/python v2/scripts/analyze.py
```

The scripts locate the repository from their own path and always use
`third_party/contiki-ng`. Generated `.csc` files embed an absolute log path, so
regenerate them (the runner does this) after moving the repository.

Results produced before 2026-12-30 (Assignment 1) were moved unchanged to
`v2/results/legacy-2026-12/`; new runs write to `v2/results/logs/` and
`v2/results/analysis/`.

See [`v2/README.md`](v2/README.md) for the full build, scenario and analysis steps.

## Submission archive

```bash
python3 scripts/package_submission.py --pdf path/to/report.pdf
```

Produces `aykhan_shirinzade_odev1.zip` (report PDF, patch, firmware, controller,
scenarios, analysis scripts, README). The archive is git-ignored.
