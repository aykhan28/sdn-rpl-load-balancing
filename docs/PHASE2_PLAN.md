# Phase 2 plan: does SDN load balancing extend network lifetime? (pre-registered)

Written and committed before any Phase-2 evaluation run (seeds 21-40) and before the tuning runs.
Approved by the author on 2026-12-31 ("20 seed, başla"). Turkish summary: Claude Doc
"Faz 2 planı (revize): CSMA + sayıma dayalı enerji modeli". Nothing below changes after results are seen.

## Question and claim form
Does SDN-based load balancing in two-root RPL extend network lifetime, and if so where? The study must end with one of
"SDN wins in these conditions" or "SDN wins nowhere in the wide range we tried" (backed by equivalence tests).

## MAC and energy
Simulation stays on CSMA (radio always on). Energy is the count-based low-power-listening model of
`docs/ENERGY_MODEL.md`, unchanged (defaults: 8 Hz check rate, 0.5 ms check, phase lock, CC2420/MSP430 currents,
2 x AA 2600 mAh, roots mains-powered), with its ten sensitivity sets. Primary metric: lifetime to the first client
battery. Secondary: energy per delivered packet, Jain index of node currents. Guard: PDR (Phase-1 definition).
The new receive counters (`ru`, `rb`, `ro` in STAT) are used only to check the model's estimated receptions; the model
itself is not changed. TSCH is out of scope (it is the topic of Assignment 2).

## Software changes (measurement only, except the controller arms)
- Receive counters in csma.c (frames and bytes: unicast to me, broadcast, overheard unicast). Logging only.
- In-band PIN ACK (`PINA` command, 5-byte ACK to the root of the node's current DODAG). Used only by arms with P4.
- Safe root removal (`SAFE_KILL=1` in every Phase-2 run): the root is removed only while its radio is not transmitting
  (Cooja leaves a ghost transmission otherwise; see the Phase-1 0.08 % run).
- Every switch defaults to off. Check before any Phase-2 run: 11 Phase-1 runs (seed 11, seven groups) reproduce their
  Phase-1 logs line for line on the new firmware and controller (only the new STAT fields differ). Result: 11/11.

## Arms
| arm | definition |
|---|---|
| base | RPL-classic, MRHOF |
| jain | Phase-1 Jain-SDN, unchanged |
| dnh | Phase-1 DNH-SDN, unchanged |
| fixed | dnh + P1 hop and hot-path aware Jain score (score -= MU_J per extra hop, hot target paths skipped), P2 controller pins only over links with ETX <= 2.0, P3 a lease is renewed only if the node reports the pinned parent and the target path is not hot, P4 in-band PIN ACK with up to 2 retries 6 s apart (otherwise the pin is dropped), P5 soft DNH gate (root balancing runs when DNH found no move; no JAIN_CALM wait), P6 dead-root guard (no move at all while either root has been silent for 12 s, no move towards and no lease renewal towards such a DODAG) |
| energy | new policy P8 with the P2, P3, P4, P6 guards: each epoch, move the subtree that most reduces the predicted maximum client load E(n) = 1.0 + F(n) + 0.75 (F(n) - rate(n)), F = packets the node sends per s (from telemetry and the parent tree); 1.0 = idle listening and 0.75 = receive/transmit cost ratio from the energy model's defaults (not tuned); a move needs a relative cut of at least P8_MIN |

Ablation arms (13): fixed with one of P1-P6 off (`fixednoK`), dnh with one of P1-P6 on (`dnhpK`), energy policy
without guards (`energyraw`).

## Tuning (seeds 201-210, never analysed as results)
Cells ea_i100_x10, ea_i100_x30, eb_rand25hi_x5, eb_rand50hi_x5. MU_J in {0.02, 0.05, 0.1} for fixed,
P8_MIN in {0.03, 0.05, 0.1} for energy, base for reference. Choice: the value with the highest median log lifetime
ratio against base over all tuning cells and seeds (default model parameters), among values whose median PDR change is
>= -1 point; ties go to the smaller value. The choice is written to `v2/results/tune2/chosen.json` and committed
before the first evaluation run.

## Factor grid (centre: T14, INT 100 m, loss-free links, echo off, 3:1 hot spot, no failure, 900 s)
| group | varies | runs (20 seeds) |
|---|---|---|
| E-A | INT {100, 75, 50} x K {1, 5, 10, 20, 30} x 5 arms | 1500 |
| E-B | grid25, rand25lo, rand25hi, rand50hi x K {2, 5, 10} x 5 arms (BIG firmware) | 1200 |
| E-B2 | density: rand50sp (larger area, mean degree ~5.5) and rand50dn (smaller area, ~11) x K {2, 5, 10} x 5 arms; rand50hi (~8) is the middle | 600 |
| E-C | rx {0.9, 0.7} x K {5, 10} x 5 arms | 400 |
| E-D | load reversal once (600 s) and every 240 s from 300 s x K {10, 20} x 5 arms, 1500 s | 400 |
| E-E | R1 or R2 removed (390-419 s, by seed) x K {1, 10} x 5 arms | 400 |
| E-F | controller stops at 450 s x K {1, 10} x 4 SDN arms; base is the E-A cell (identical run) | 160 |
| E-X | echo on: INT {100, 50} x K {10, 30} x 5 arms | 400 |
| AB | 13 ablation arms on ea_i100_x10, ea_i100_x30, eb_rand25hi_x5, ec_r70_x10; base and fixed from the main cell | 1040 |
| total | | 6100 |

Density was planned as TX range 35 / 70 m; it is done by area instead (same radio, same constraints as rand50hi),
which changes density without changing the collision-domain geometry. Three roots (P7) are not run.
Pilot: every cell and arm at seed 101 (never analysed). Windows: as Phase 1 (all from 150 s; E-E from the removal;
E-F 450-890 s; E-D from the first reversal).

## Hypotheses
- H1: at loads the LPL model carries (base saturation <= 50 %), jain and dnh do not extend lifetime by 10 %.
- H2: fixed and energy extend lifetime by >= 10 % in topologies with equal-hop alternatives (rand25hi, rand50hi).
- H3: where a move adds a hop (T14, rand25lo) every SDN arm raises energy per packet and gains no lifetime.
- H4: at the lowest load (K 1) the control traffic costs more than balancing saves.
- H5: in root failure, arms with P6 make no move towards the dead root and are not worse than base.
- H6: on lossy links arms without P2 lose lifetime; fixed closes the gap.

## Decision rule (energy)
Seed-paired exact Wilcoxon on the log lifetime ratio arm/base, median change and bootstrap 95 % CI, Holm within each
group x arm family.
| verdict | condition |
|---|---|
| SDN wins | Holm p < 0.05, median change >= +10 %, lower 95 % CI of the PDR difference > -1 point |
| SDN loses | Holm p < 0.05, median change <= -10 % |
| equivalent | TOST +-5 %: Holm on the larger one-sided p < 0.05 |
| not demonstrated | otherwise |
A cell whose base saturates (model channel occupancy > 0.5) in more than 20 % of its seeds is reported, not
interpreted. A win counts as robust only if it also holds in every phase-locked sensitivity set (all except
`nophaselock`). "SDN wins nowhere" is claimed only if no valid cell wins and most valid cells are equivalent; the number
of "not demonstrated" cells is reported. PDR and delay: the Phase-1 decision rule. Code: `v2/scripts/energy_compare2.py`.

## Order
repro check -> tuning -> pilot -> commit this plan's filled values -> E-A, E-B, E-B2, E-C, E-D, E-E, E-F, E-X, AB
(short report after the pilot and after each group). Finished logs are copied every 10 min to the project folder
(`siu-sdn/faz2`, see RESUME.md there).
