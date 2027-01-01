# sdn-rpl-load-balancing

SDN-controlled load balancing for a two-root RPL/6LoWPAN network on Contiki-NG and Cooja
(Assignment 1). A centralized controller running in the Cooja Simulation Script Runner
reads in-band telemetry from both roots and re-parents border nodes across DODAGs with
soft-state leases, raising the Jain fairness index of root loads from 0.80 to 0.97–0.99
without PDR loss.

## Repository layout

```
.
├── v2/                         # Current implementation (Assignment 1 + Phase 1/2 extensions)
│   ├── contiki-classic-sdn.patch   # Contiki-NG c02eedae kernel patch (rpl-classic + csma)
│   ├── src/                        # Firmware (udp-client.c, udp-server.c, headers, Makefile)
│   ├── src2/                       # Phase 2 firmware (receive counters, in-band PIN ACK)
│   ├── sims/                       # Cooja .csc templates and topologies (runs are generated)
│   ├── scripts/                    # Controller generator, batch runners, analysis
│   ├── results/                    # Phase 1/2 tables and reports; legacy-2026-12/ = Assignment 1
│   └── README.md                   # Build and run instructions
├── docs/                       # Phase 1/2 experiment plans, energy model, log checks
└── archive/                    # Old files kept for reference, not used by any script
    ├── odev1-v1/               # First prototype (src, sims, scripts), v1 patch, report source
    └── v2/                     # TSCH port notes, old patch generator, Phase 1 pilot scenarios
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

The Assignment 1 packaging script and report source are kept in
`archive/odev1-v1/` (`scripts/package_submission.py`, `rapor.tex`).
