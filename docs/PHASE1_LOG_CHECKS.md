# Phase 1, step 1: hypothesis checks on the archived logs

Data: `v2/results/legacy-2026-12/logs/` (Assignment 1). No simulation was run for this document.
Tables: `.venv/bin/python v2/scripts/log_checks.py`. Read-only agy summaries were used as a cross-check
on `s4_sdn_kill_s1` and on the PIN/ACT lines of `s2_sdn_x50_s1` (26 commands, 19 ACT lines); both agreed with
`grep` on the files. agy timed out on the two full congested logs that were tried (> 35,000 lines each).

These are descriptive counts from existing runs, without significance tests. They describe one topology.

## Verdicts

| # | Hypothesis | Verdict | Evidence |
|---|---|---|---|
| a | PIN commands are lost under congestion | **Confirmed** | ACT seen for 121/121 PINs at K=1, 789/981 (80.4 %) for Jain-SDN and 557/881 (63.2 %) for DNH in the congested runs. The first PIN of a decision fares worse: 23/43 (Jain-SDN), 61/98 (DNH). A lost first PIN is only repeated at the next epoch, 30 s later. |
| b | After the R2 failure, PINs sent through R1 only reach 1-hop neighbours of R1 | **Refuted** | Every PIN sent after the failure got an ACT (24/24), including nodes 5 and 6, which are outside R1's 50 m range. The three policies give the same PINs per seed, so this is 8 distinct PINs in 3 independent runs. |
| b2 | (new) What do the recovery PINs do? | **They do not help, and can do harm** | Every PIN sent by `onFail()` (one in seed 1, one in seed 2, none in seed 3) returned `res=1`: the node already had that parent. In addition, at 20 s after the failure the controller still considers R2 healthy (threshold 25 s) and re-balances towards the dead root: seed 3 `DEC node=6 ... to=2 via=2`, ACT `res=0` with a 90 s lease on the dead root; seed 1 `DEC node=5 ... to=2 via=4`, also `res=0`. |
| c | DNH moves are mostly inside the same DODAG | **Confirmed** | `kind=same` 88, `kind=oth` 3 over the 28 congested DNH runs (`dnh3`, `x80i50dnh`). 54 REVERTs, 18 BNSTOPs, 1 BNRESUME. At K=50 the three `DR_TH` variants have identical decision counts. |
| d | Pinned links exceed the MRHOF acceptance limit (ETX 8) | **Refuted for these runs** | At most 0.2 % of the pinned samples exceed the limit (46 of 26,407 at K=60 DNH; 0 in most scenarios). The code path does skip the check, but these loss-free links do not exercise it. Limitation: the ETX is only visible in delivered packets, so the worst moments are under-sampled. S-C tests this with lossy links. |
| e1 | Moved nodes get a longer path | **Confirmed for Jain-SDN** | 43 of 57 confirmed moves raised the median hop count, 14 left it equal, none lowered it. For DNH 9 of 119 raised it, as expected from (c). Graph analysis agrees: in the 14-client template no client has equal hop distance to both roots. |
| e2 | Queue drops rise with it | **Consistent, cause not proven** | At INT=100 m Jain-SDN has more queue drops than the same-seed baseline in 17 of 18 pairs; at INT=50 m in 8 of 13. The logs cannot separate the longer path from other effects of the move. |
| - | Echo, NOACK and root-queue drops; bytes on air | **Not in the logs** | The old firmware has one drop counter for all classes, client side only. Added in step 2. |
| - | Controller failure, lease expiry, return to MRHOF | **Not in the logs** | No archived run stops the controller. Planned as S-F. |

Two properties of the harness matter for reading these results:

- `ACT` is printed on the serial port of the *client* and read there by the script. The controller therefore learns about
  failed PINs (`PINFAIL`) and LOAD acknowledgements out of band, which a real deployment could not do.
  Here ACT serves as ground truth; a Phase 2 "successful ACT" feature must be carried in band (telemetry).
- The root failure detector only runs after the script itself removed the root (`killDone`), so false alarms are
  impossible by construction and false-positive behaviour is not measured.

PINs sent in the last 5 s of a run are excluded in (a), because their ACT could not be observed.

## a) PIN delivery (TX cmd=PIN matched with the node's ACT)

| scenario | runs | PIN sent | ACT | ACT % | first PIN of a DEC: ACT/sent | renewals: ACT/sent | per-run ACT % (min-max) | res=0 | res=1 | res<0 | runs of >=3 missed in a row |
|---|---|---|---|---|---|---|---|---|---|---|---|
| s2_sdn | 3 | 121 | 121 | 100.0 | 6/6 | 115/115 | 100-100 | 6 | 115 | 0 | 0 |
| **group total** | | 121 | 121 | 100.0 | | | | | | | |
| s2_sdn_x45 | 6 | 217 | 169 | 77.9 | 5/10 | 164/207 | 62-96 | 15 | 153 | 1 | 1 |
| s2_sdn_x50 | 6 | 219 | 170 | 77.6 | 6/9 | 164/210 | 60-100 | 12 | 158 | 0 | 3 |
| s2_sdn_x60 | 6 | 149 | 116 | 77.9 | 2/7 | 114/142 | 0-100 | 9 | 107 | 0 | 3 |
| s2_sdn_x50i50 | 3 | 121 | 111 | 91.7 | 5/5 | 106/116 | 88-100 | 5 | 106 | 0 | 0 |
| s2_sdn_x80i50 | 10 | 275 | 223 | 81.1 | 5/12 | 218/263 | 50-100 | 16 | 207 | 0 | 2 |
| **group total** | | 981 | 789 | 80.4 | | | | | | | |
| s2_sdn_x45dnh3 | 6 | 163 | 116 | 71.2 | 16/23 | 100/140 | 57-86 | 32 | 84 | 0 | 3 |
| s2_sdn_x50dnh3 | 6 | 164 | 125 | 76.2 | 16/22 | 109/142 | 53-90 | 22 | 103 | 0 | 1 |
| s2_sdn_x60dnh3 | 6 | 249 | 143 | 57.4 | 11/22 | 132/227 | 34-76 | 28 | 115 | 0 | 12 |
| s2_sdn_x80i50dnh | 10 | 305 | 173 | 56.7 | 18/31 | 155/274 | 46-76 | 37 | 136 | 0 | 15 |
| **group total** | | 881 | 557 | 63.2 | | | | | | | |

## b) S4: PINs sent through R1 after the R2 kill

Nodes within the 50 m transmission range of R1: [7, 8, 10, 13, 14]; of R2: [4, 5, 6, 9, 15]; R1-R2 distance 92.7 m.

| run | kill t | FAIL_DETECT t | PINs (node>parent @ s after kill, ACT res) | first DAG-1 TEL per target (s after kill) | ACT from | ACT nodes in R1 range | no-ACT nodes in R1 range |
|---|---|---|---|---|---|---|---|
| s4_sdn_kill_s1 | 400 | 430.1 | 5>4@+20s,res=0 13>6@+21s,res=1 6>10@+30s,res=1 | 5:5 13:11 6:33 | [5, 6, 13] | [13] | [] |
| s4_sdn_kill_s2 | 400 | 432.8 | 10>5@+20s,res=1 14>10@+21s,res=1 6>13@+33s,res=1 | 10:16 14:15 6:38 | [6, 10, 14] | [10, 14] | [] |
| s4_sdn_kill_s3 | 400 | 430.8 | 6>2@+20s,res=0 13>6@+22s,res=1 | 6:15 13:14 | [6, 13] | [13] | [] |
| s4_sdn_kill_bn1_s1 | 400 | 430.1 | 5>4@+20s,res=0 13>6@+21s,res=1 6>10@+30s,res=1 | 5:5 13:11 6:33 | [5, 6, 13] | [13] | [] |
| s4_sdn_kill_bn1_s2 | 400 | 432.8 | 10>5@+20s,res=1 14>10@+21s,res=1 6>13@+33s,res=1 | 10:16 14:15 6:38 | [6, 10, 14] | [10, 14] | [] |
| s4_sdn_kill_bn1_s3 | 400 | 430.8 | 6>2@+20s,res=0 13>6@+22s,res=1 | 6:15 13:14 | [6, 13] | [13] | [] |
| s4_sdn_kill_dnh3_s1 | 400 | 430.1 | 5>4@+20s,res=0 13>6@+21s,res=1 6>10@+30s,res=1 | 5:5 13:11 6:33 | [5, 6, 13] | [13] | [] |
| s4_sdn_kill_dnh3_s2 | 400 | 432.8 | 10>5@+20s,res=1 14>10@+21s,res=1 6>13@+33s,res=1 | 10:16 14:15 6:38 | [6, 10, 14] | [10, 14] | [] |
| s4_sdn_kill_dnh3_s3 | 400 | 430.8 | 6>2@+20s,res=0 13>6@+22s,res=1 | 6:15 13:14 | [6, 13] | [13] | [] |

## c) DNH decisions

| scenario | runs | DEC policy=bn same | oth | DEC via jain path | REVERT harm | REVERT hotpath | REVERT stop | KEEP | BNSTOP (runs) | BNRESUME |
|---|---|---|---|---|---|---|---|---|---|---|
| s2_sdn_dnh3 | 3 | 0 | 0 | 6 | 0 | 0 | 0 | 6 | 0 (0) | 0 |
| s2_sdn_x45dnh3 | 6 | 14 | 2 | 7 | 4 | 12 | 4 | 8 | 6 (6) | 1 |
| s2_sdn_x50dnh3 | 6 | 22 | 0 | 0 | 0 | 11 | 1 | 15 | 5 (5) | 0 |
| s2_sdn_x60dnh3 | 6 | 21 | 1 | 0 | 4 | 5 | 0 | 14 | 4 (4) | 0 |
| s2_sdn_x80i50dnh | 10 | 31 | 0 | 0 | 0 | 13 | 0 | 19 | 3 (3) | 0 |
| s2_sdn_x45dr05 | 6 | 15 | 1 | 8 | 4 | 11 | 5 | 10 | 6 (6) | 0 |
| s2_sdn_x45dr10 | 6 | 11 | 1 | 7 | 4 | 11 | 3 | 7 | 6 (6) | 0 |
| s2_sdn_x45dr10q0 | 6 | 13 | 2 | 12 | 6 | 12 | 4 | 10 | 7 (6) | 3 |
| s2_sdn_x50dr05 | 6 | 22 | 0 | 0 | 0 | 11 | 1 | 15 | 5 (5) | 0 |
| s2_sdn_x50dr10 | 6 | 22 | 0 | 0 | 0 | 11 | 1 | 15 | 5 (5) | 0 |
| s2_sdn_x50dr10q0 | 6 | 12 | 1 | 7 | 3 | 11 | 2 | 8 | 6 (6) | 1 |

## d) ETX while pinned (telemetry scale: 16 = ETX 1, MRHOF limit 128 = ETX 8)

| scenario | pinned TEL samples on target | etx median | etx p95 | etx max | samples etx>128 | runs with etx>128 | aetx>128 of samples with alternative | ACT leases with no TEL from the node |
|---|---|---|---|---|---|---|---|---|
| s2_sdn | 369 | 16 | 21 | 26 | 0 (0.0 %) | 0 | 0/369 | 0 |
| s2_sdn_x45 | 27623 | 39 | 70 | 141 | 7 (0.0 %) | 2 | 0/27623 | 0 |
| s2_sdn_x50 | 30211 | 38 | 72 | 156 | 14 (0.0 %) | 2 | 0/30211 | 0 |
| s2_sdn_x60 | 22538 | 39 | 74 | 140 | 13 (0.1 %) | 2 | 0/22538 | 0 |
| s2_sdn_x50i50 | 17898 | 18 | 22 | 33 | 0 (0.0 %) | 0 | 0/17898 | 0 |
| s2_sdn_x80i50 | 59893 | 20 | 26 | 56 | 0 (0.0 %) | 0 | 0/59893 | 0 |
| s2_sdn_x45dnh3 | 18210 | 31 | 55 | 105 | 0 (0.0 %) | 0 | 0/2113 | 0 |
| s2_sdn_x50dnh3 | 22917 | 34 | 57 | 105 | 0 (0.0 %) | 0 | 0/0 | 0 |
| s2_sdn_x60dnh3 | 26407 | 37 | 78 | 161 | 46 (0.2 %) | 2 | 0/4753 | 0 |
| s2_sdn_x80i50dnh | 49419 | 23 | 30 | 70 | 0 (0.0 %) | 0 | 0/0 | 0 |

## e) Hop change of moved nodes and queue drops against the same-seed baseline (t >= 150 s)

| scenario | moves with a confirmed ACT res=0 | hop before (120 s) | hop after (120 s) | moves with hop +1 or more | same | less | qdrop SDN / base (mean per run) | seeds with SDN > base |
|---|---|---|---|---|---|---|---|---|
| s2_sdn_x45 | 15 | 1.33 | 2.00 | 10 | 5 | 0 | 3724 / 865 | 6/6 |
| s2_sdn_x50 | 12 | 1.25 | 2.00 | 9 | 3 | 0 | 6785 / 2337 | 6/6 |
| s2_sdn_x60 | 9 | 1.33 | 2.00 | 6 | 3 | 0 | 10153 / 6934 | 5/6 |
| s2_sdn_x50i50 | 5 | 1.00 | 2.00 | 5 | 0 | 0 | 1030 / 812 | 2/3 |
| s2_sdn_x80i50 | 16 | 1.19 | 2.00 | 13 | 3 | 0 | 9776 / 8250 | 6/10 |
| s2_sdn_x45dnh3 | 32 | 1.56 | 1.59 | 4 | 25 | 3 | 1423 / 865 | 4/6 |
| s2_sdn_x50dnh3 | 22 | 2.00 | 2.09 | 2 | 20 | 0 | 1756 / 2337 | 2/6 |
| s2_sdn_x60dnh3 | 28 | 1.86 | 1.93 | 3 | 24 | 1 | 7106 / 6934 | 2/6 |
| s2_sdn_x80i50dnh | 37 | 2.00 | 2.00 | 0 | 37 | 0 | 6033 / 8250 | 2/10 |
