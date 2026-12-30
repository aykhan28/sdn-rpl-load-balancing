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

To be filled from the pilot run times (timing only).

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
