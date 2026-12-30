# Phase 1 experiment plan

Goal: find the conditions under which the SDN controller is genuinely better than stock RPL, including the
conditions under which it is not. Hypotheses, metrics, tests and decision rules below were written and committed
before the results of the pilot were inspected and before any run of the full matrix. The matrix is defined as code in
`v2/scripts/phase1_matrix.py` (`list` prints every cell); topologies come from `v2/scripts/make_topology.py`.

## 1. Common design

- **Arms:** `base` (stock RPL-classic, MRHOF), `jain` (Jain-SDN, `POLICY=jain`), `dnh` (DNH-SDN, `POLICY=bn`, defaults).
  Controller decision logic is unchanged. All arms run the same firmware, so all carry the 12-byte telemetry.
- **Pairing:** the same seed (and in S-B the same topology) is used in every arm; the seed is the unit of inference.
- **Seeds:** 11-20 (n = 10). Seeds 1-10 are excluded: Assignment 1 already ran them for some of these cells and
  the simulator is deterministic, so repeating them adds no evidence. The pilot uses seed 101 only.
- **Load:** heavy nodes send every 10/K s on average, light nodes every 30/K s; 3:1 per node, 14-client template
  (T14): 0.933 K pkt/s in total.
- **Fixed unless stated:** T14, UDGM, TX range 50 m, INT 100 m, loss-free links, 900 s, warm-up 150 s,
  echo on, 8-packet queue, controller defaults.

**Metrics** (definitions: header of `v2/scripts/analyze.py`)

| Role | Metric |
|---|---|
| Primary | PDR by send time, no clipping |
| Secondary | offered Jain (`J_off`), median-over-seeds delay, control bytes on air (`B_ctl`), maximum TX airtime of a client |
| Diagnostic | delivered Jain, hop count, drops by class and cause (queue, no ACK, busy channel), parent switches, PIN delivery |

Offered Jain, not delivered Jain, is the balance metric: under loss the overloaded root delivers less, which makes the
delivered loads look balanced. Energy is not measured (CSMA without duty cycling keeps the radio on).

**Statistics:** exact two-sided Wilcoxon signed-rank test on seed-paired differences, median difference with bootstrap
95 % CI, rank-biserial correlation, Holm correction per family; Welch's t-test only as an extra column
(`v2/scripts/paired_stats.py`). Families: for each scenario group, PDR of `jain` vs `base` over all cells is one family and
PDR of `dnh` vs `base` is another. Secondary metrics form their own families and are reported as secondary.
With n = 10 the smallest p is 0.00195, so a family may hold at most 25 tests for a Holm-corrected 0.05 to be reachable; the
largest family here has 12.

**Decision rule per cell**

| Verdict | Condition |
|---|---|
| SDN wins | Holm p < 0.05 and median PDR difference >= +1 percentage point |
| SDN loses | Holm p < 0.05 and median PDR difference <= -1 percentage point |
| Balance-only gain | neither of the above, lower 95 % CI bound of the PDR difference > -1 point, and `J_off` higher with Holm p < 0.05 |
| No demonstrated difference | everything else (this is not evidence of equality) |

## 2. Scenarios

Facts about T14 that shape the hypotheses: the roots are 92.7 m apart; no client has the same hop distance to both roots, so
every cross-DODAG move costs at least one extra hop; node 9 reaches R1 only through R2.

### S-A Collision-domain separation (core)
- **Hypothesis A1:** at INT = 100 m SDN lowers PDR for K >= 45. Both roots are inside one collision domain, so a move
  adds a transmission without adding capacity.
- **Hypothesis A2:** the SDN effect on PDR improves as INT falls from 100 to 50 m, because at 50 m transmissions around R1
  no longer block reception at R2. Test: per-seed difference of differences, INT 50 vs 100, at each K (family of 4 per arm).
- **Counter-evidence known in advance:** Assignment 1 found no PDR gain at INT = 50 m, K = 80 (88.5 vs 87.8 %, n = 10). On T14 the
  extra hop may cancel the gain, so an outright win is *not* predicted here; it is predicted in S-B.
- **Varied:** INT {100, 75, 50} m x K {30, 45, 60, 80}. 12 cells x 3 arms x 10 seeds = **360 runs**.

### S-B Topology (core)
- **Hypothesis B1:** where equal-hop alternatives exist (`rand25hi`, `rand50hi`) and the roots do not share a collision domain
  (distance 110-160 m > INT), Jain-SDN raises PDR at the higher load.
- **Hypothesis B2:** with few equal-hop alternatives (`rand25lo`) the gain is smaller or negative, because `decide()` ignores hop cost.
- **Varied:** topology kind x load. Every seed is a different topology instance, so n = 10 covers topologies, not only MAC randomness.

| Kind | Clients | Root distance | Constraint | K (total pkt/s, balanced sides) |
|---|---|---|---|---|
| `grid25` | 25, jittered 5x5 | 170 m | at least 1 equal-hop client | 10 (17), 25 (42) |
| `rand25lo` | 25, uniform | 110 m | at most 2 equal-hop, at least 4 border clients | 10, 25 |
| `rand25hi` | 25, uniform | 110 m | at least 5 equal-hop clients | 10, 25 |
| `rand50hi` | 50, uniform | 160 m | at least 8 equal-hop clients | 5 (17), 12 (40) |

- Border: hop distances to the two roots differ by at most 1. Topologies are selected by graph properties only.
- Firmware variant `BIG=1`: tables sized for 61 clients; clients on the R1 side are the heavy ones.
- 8 cells x 3 arms x 10 topologies = **240 runs**.
- **Three roots:** not runnable in Phase 1. The controller (`decide`, `renewPins`, failure handling) and the
  firmware (`RPL_CONF_MAX_DAG_PER_INSTANCE = 2`) are written for two roots; supporting three changes decision logic, which this phase
  must not do. Proposed for Phase 2.

### S-C Lossy links (core)
- **Hypothesis C1:** the PDR loss caused by Jain-SDN grows as links get worse, because `rpl_sdn_pin_parent()` skips MRHOF's
  `parent_is_acceptable` check and the lease is renewed unconditionally. Reference for the Phase 2 fix.
- **Hypothesis C2:** pinned links exceed the ETX limit of 8 here; the archived loss-free runs did not (at most 0.2 % of samples).
- **Varied:** `success_ratio_rx` {1.0, 0.9, 0.7} x K {10, 45}; (1.0, K = 45) is shared with S-A.
- UDGM scales loss with squared distance: 0.7 means 30 % loss at 50 m but 7.5 % at 25 m, before up to 7 MAC retries.
- 5 cells x 3 arms x 10 = **150 runs**.

### S-D Dynamic load in the congested regime (optional; `once` is the smaller half)
- **Hypothesis D1:** after one reversal SDN restores `J_off` >= 0.9, but at INT = 100 m without a PDR gain.
- **Hypothesis D2:** with a reversal every 240 s SDN is worse than after one reversal: `COOLDOWN` (240 s) equals the period, so
  decisions lag behind the load.
- **Varied:** pattern {once at 600 s, every 240 s from 300 s} x {INT 100/K 45, INT 100/K 60, INT 50/K 80}; 1500 s. The clients switch
  locally, so the switch is not lost under congestion (the old S3 sent LOAD commands over the loaded network).
- Window: from the first reversal to the end. 6 cells x 3 arms x 10 = **180 runs**.

### S-E Root failure (core)
- **Hypothesis E1:** SDN does not improve PDR from the failure to the end of the run. Archived logs: every recovery PIN addressed a node
  that had already moved, and the controller re-balanced towards the dead root before detection.
- **Hypothesis E2:** the effect depends on which root fails; node 9 cannot be saved when R2 fails.
- **Varied:** failed root {R1, R2} x K {1, 45}. Failure at 390 + (7 x seed mod 30) s: spread over the 30 s controller epoch, since the harm in
  E1 only occurs if an epoch falls into the 25 s before the controller notices.
- **Primary metric here:** PDR in the `fail` window (failure to end, transient included). Also: share of moved nodes, time to move, PIN delivery.
- 4 cells x 3 arms x 10 = **120 runs**.

### S-F Controller failure (core)
- **Hypothesis F1:** after the last lease expires, pinned nodes return to the MRHOF choice, but not at the expiry itself: `sdn_pin_active()`
  is only evaluated at the next RPL parent event. The README claim is unverified until this is measured.
- **Hypothesis F2:** PDR after the controller failure is not lower than with a live controller.
- **Varied:** controller silent from 450 s x K {1, 45}, arms `jain`, `dnh`; references without failure: `sf_ref_x1` (3 arms) and S-A
  (INT 100, K = 45). Metrics: share of leases left after expiry, time from expiry to leaving, PDR in the `ctrl` window.
- F2 needs the live-controller runs analysed over the same interval (450 s to end); this window is computed for both.
- 3 cells, **70 runs**.

### S-G Duty-cycled MAC (optional; not run, recommendation: leave out of the SIU paper)
Energy is only meaningful with duty cycling, which in Contiki-NG means TSCH. Cost: a schedule (Orchestra) has to be chosen and tuned, capacity
drops sharply (one receiver-based unicast slot per slotframe, so the loads used here would saturate it), the loads of all
scenarios would need to be re-derived, and results would mix scheduler and controller effects. This is a study of its own. The paper can state
"energy: not measured" and report TX airtime.

## 3. Echo traffic (open decision)

The root answers every data packet with a 4-byte echo. In the K = 1 baseline (seeds 1-3) echoes are 54.5 B/s on air against 78.0 B/s for
data, i.e. 33 % of all MAC bytes on air. Echo load follows the packets, so an SDN move with one extra hop pays
twice, and the roots themselves become transmitters. This penalises SDN in a way that a pure collection network would not.

- For `ECHO=0`: shows whether the conclusions depend on an artefact of the application.
- Against: 120 more runs; results with echo stay comparable to Assignment 1.
- **Recommendation:** keep echo on in the main matrix and add `ECHO=0` as a robustness check on four S-A cells (INT {100, 50} x
  K {45, 80}): 4 x 3 x 10 = 120 runs. Not included in the totals; needs a decision.

## 4. Size and time

Run times were measured in the pilot with 6 parallel runs on this machine (8 threads, 7.6 GB RAM). The 10-25 s per run of Phase 0
holds only for K = 1. Values marked * were not measured and are extrapolated from neighbouring loads.

| Group | Cells | Runs | Seconds per run | Wall time, 6 parallel | Status |
|---|---|---|---|---|---|
| S-A | 12 | 360 | 150-200 (K = 30, 60*) | 3.0 h | core |
| S-B | 8 | 240 | 25 clients: 210-285, low load 150*; 50 clients: 245 / 650 | 2.9 h | core |
| S-C | 5 | 150 | K = 45: 235; K = 10: 60* | 0.9 h | core |
| S-E | 4 | 120 | K = 1: 18; K = 45: 180 | 0.6 h | core |
| S-F | 3 | 70 | K = 1: 18; K = 45: 100-180 | 0.2 h | core |
| **Core** | **32** | **940** | | **about 7.6 h** | |
| S-D | 6 | 180 | 325-360 (1500 s simulated) | 3.0 h | optional |
| **Matrix** | **38** | **1120** | | **about 10.6 h** | |
| `ECHO=0` | 4 | 120 | 185* | 1.0 h | optional, not in the matrix yet |

Expected log volume: about 5-6 GB (git-ignored).

## 5. Proposal for the SIU paper

- **Core:** S-A, S-B, S-C, S-E, S-F.
- **Optional:** S-D, `ECHO=0`. **Excluded:** S-G, three roots.
- If time is short, drop in this order: S-D, S-B at the lower load, S-A at INT 75 m.

## 6. Phase 2 design (no implementation in this phase)

The existing Jain-SDN and DNH arms stay unchanged as references. Every item is a separate switch, off by default.

| Switch | Change | Reason (evidence) |
|---|---|---|
| P1 `SCORE=hopq` | `score = dJ - LAMBDA*dETX - L_H*max(0, dhop)*S/x_total - L_Q*q(target path)`; reject targets whose path delivery ratio is below a limit | `decide()` ignores hops, queues and delivery; 43 of 57 archived Jain-SDN moves added a hop |
| P2 `PIN_ACCEPT=1` | firmware: `rpl_sdn_pin_parent()` and `sdn_pin_active()` require MRHOF's `parent_is_acceptable` | check skipped today; matters in S-C |
| P3 `RENEW=cond` | renew only while the move still helps (score of staying above the score of returning) and the node reports the pinned parent | unconditional renewal every epoch |
| P4 `ACK=inband` | the node reports the active pin and command nonce in telemetry; missing confirmation triggers a fast retry (5 s, at most 3), then the move is dropped | first PIN confirmed in only 23 of 43 cases under congestion; today only failures are tracked, and out of band |
| P5 `DNH_GATE=soft` | allow root balancing while a hot spot exists if the target path is not hot, instead of blocking it for all | 88 of 91 DNH `bn` moves stay in the same DODAG |
| P6 `FAILSAFE=1` | no move towards a root silent for more than 12 s (RSTAT period 10 s); no recovery PIN to nodes that already moved | moves to the dead root 20 s after the failure in 2 of 3 archived seeds |
| P7 | generalise to N roots | needed for three-root topologies |

Ablation: reference Jain-SDN; reference + one switch (P1-P6); all switches; all minus one. Parameters of P1 (`L_H`, `L_Q`) are fixed on separate
tuning seeds that are never used for evaluation.

## 7. Pilot (seed 101) and open decisions

Added after the pilot; sections 1-6 were committed before it (only the time table was filled in afterwards). The pilot has one seed per cell and
supports **no performance statement**. Hypotheses, parameters and decision rules were not changed.

- 52 of 52 runs finished: 48 with the final runner, 4 with an earlier version that started Gradle for each run.
- Checks: packets sent per root add up to all packets sent in the nine runs examined. In the S-A runs examined the MAC counters
  explain the lost data packets (7440 lost, 7450 MAC drops).
- **Corrected analysis (not the firmware):** parent changes counted from telemetry in arrival order were inflated under congestion, because
  packets overtake each other (119 instead of 7 in one run). They are now ordered by sequence number; the reported metric is `sw` from
  the RPL counter. Parent-change counts of the archived *congested* runs in `legacy-2026-12` carry this error.
- **Added metrics:** `loss_res`, data lost outside the MAC. It is large only in runs whose clients often had no reachable root
  (`grid25` K = 25, `rand50hi` K = 12, part of S-D), which is consistent with forwarders lacking a route; the exact place of loss is not measured.
  `pin_etx`, share of pinned samples above the MRHOF limit, needed for C2.

Properties of the design that the pilot made visible. They are **not** changed without a decision:

1. **S-B load imbalance is not controlled.** The generator does not constrain how many clients lie on each side. For seeds 11-20 the nominal
   offered Jain (from side sizes only) is >= 0.90 in 5 of 40 topologies; there the controller is not expected to act and the pairs tend to be ties.
   Recommendation: add the constraint "nominal Jain <= 0.85" to the generator before the main runs. It uses graph data only.
2. **S-F at K = 45, DNH:** the pilot run had no live lease at 450 s, so F1 may have few usable runs in this arm. F1 is evaluated on runs with at least
   one live lease and that number is reported.
3. **DNH at K = 1** made the same decisions as Jain-SDN in the pilot, as in Assignment 1 (no hot spot). Dropping it at K = 1 would save 30 short runs
   (under 2 minutes in total), so it is kept.
4. **`ECHO=0`** arm: section 3.
5. **Three roots:** Phase 2 or not at all.

## 8. Amendment before the main runs (approved by the user)

Committed before any run of the main matrix. Section 1-6 hypotheses and decision rules stay as they are.

### 8.1 Nominal imbalance filter in S-B
**Rule:** a topology is accepted only if its nominal offered Jain, `jain(3 n1, n2)` with n1 heavy clients on the R1 side and n2 light clients on
the R2 side, is <= 0.85. **Reason:** the controller acts only below J_TH = 0.90. A topology that is balanced by construction gives the controller nothing to
do, so its pair is a tie that says nothing about the hypothesis. The margin of 0.05 allows for the difference between nominal and realised load.
The rule uses side sizes only, no simulation result. **Consequence for claims:** S-B results hold for imbalanced loads, not for arbitrary topologies.

A rejected candidate is replaced by the next candidate of the same seed, so all 40 topologies remain. The other 30 are unchanged.
The pilot notes counted 5 topologies at >= 0.90; the approved threshold of 0.85 rejects 10:

| Topology | R1/R2 side | nominal Jain | >= 0.90 | replacement R1/R2 side | nominal Jain |
|---|---|---|---|---|---|
| grid25_t19 | 11/14 | 0.860 | no | 12/13 | 0.819 |
| grid25_t20 | 10/15 | 0.900 | yes | 12/13 | 0.819 |
| rand25lo_t13 | 11/14 | 0.860 | no | 12/13 | 0.819 |
| rand25lo_t14 | 8/17 | 0.972 | yes | 15/10 | 0.712 |
| rand25lo_t18 | 9/16 | 0.939 | yes | 14/11 | 0.745 |
| rand25hi_t13 | 9/16 | 0.939 | yes | 16/9 | 0.681 |
| rand25hi_t16 | 10/15 | 0.900 | yes | 13/12 | 0.781 |
| rand25hi_t20 | 11/14 | 0.860 | no | 12/13 | 0.819 |
| rand50hi_t12 | 22/28 | 0.860 | no | 25/25 | 0.800 |
| rand50hi_t18 | 21/29 | 0.880 | no | 24/26 | 0.819 |

### 8.2 S-B by number of equal-hop alternatives
Groups, fixed from the generated topologies: **low** 1-2 (`rand25lo`, n = 10), **mid** 5-7 (`grid25` and `rand25hi`, n = 20), **high** 8-10 (`rand50hi`,
n = 10), separately for the lower and the higher load. Tests: PDR of each SDN arm vs `base` per group (6 tests per arm, one family per arm).
**Limitation:** the groups coincide with the topology kind, and `high` also differs in network size and root distance, so a difference
between groups cannot be attributed to the number of equal-hop alternatives alone. The cleanest contrast is `rand25lo` vs `rand25hi`.

### 8.3 S-E: moves towards the dead root
The defect (Phase 2 item P6) is **not** fixed. It is measured as follows, for each SDN run:
- *new move:* a `DEC` with `to` = killed root after the kill, and whether the node confirmed it (ACT res = 0);
- *renewal:* a PIN sent after the kill whose target is the dead root or a node whose last reported DODAG is that of the dead root;
- *effect:* PDR in the `fail` window, SDN minus `base`, for seeds with and without a confirmed new move, and the share of packets lost by the
  re-pinned nodes themselves during the 90 s after the move, against the same nodes and seeds in `base`.
This is descriptive: without a fixed controller there is no counterfactual, and the kill phase, which decides whether an epoch falls into the
undetected interval, is set by the seed.

### 8.4 Added group S-X: no echo
`ECHO=0` for INT {100, 50} m x K {45, 80}, 3 arms, 10 seeds = 120 runs. Own families (4 tests per arm), plus the difference of
differences against the same S-A cells: does removing the echo change the SDN effect?

### 8.5 Order and size
S-A, S-X, S-B, S-C, S-E, S-F, and S-D last: 1240 runs. Three roots: Phase 2.

### 8.6 Limitation: ACT is read from the serial port
The controller learns about rejected PINs (`PINFAIL`) from the client's own serial output, not over the network. In a real deployment this feedback
would cost traffic and could be lost, so the SDN arms are slightly favoured. PIN delivery figures use the same output as ground truth.
