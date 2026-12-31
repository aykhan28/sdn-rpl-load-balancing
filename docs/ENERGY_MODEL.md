# Count-based energy model (written before any energy result was looked at)

The simulated MAC (CSMA without duty cycling) keeps every radio on, so measured energy is the same in all arms and
says nothing about load balancing. This model asks a narrower question: if the same traffic, as counted frame by
frame in each run, were carried by a low-power-listening MAC of the ContikiMAC kind, how much would each node spend,
and how long would the first battery last? Script: `v2/scripts/energy_model.py`; comparison:
`v2/scripts/energy_compare.py`. The Phase 1 logs are used as they are; no simulation is re-run.

## Inputs (all already in the Phase 1 logs)

- `STAT`/`RSTAT` every 30 s per node: MAC frames put on air and their bytes per traffic class (data, echo, RPL,
  command, other; retransmissions included), echoes received (`srx`).
- `TEL` per delivered data packet: the sender's preferred parent at send time.
- `ACT ... type=PIN`: commands received.
- Node positions and the transmission range from the run's `.csc` (neighbours = nodes within range).

## Radio-on time per frame

Wake-up interval `Tw = 1/ccr`. Packet time `t_pkt = (MAC bytes per frame + 8) x 32 us` (SHR, PHR, FCS added).

| Event | Sender | Others |
|---|---|---|
| unicast frame, phase lock (default) | TX `t_pkt + 2 ms`, then 0.5 ms waiting for the ACK | receiver: RX `1.5 t_pkt`, TX ACK; each other neighbour wakes during the strobe with probability `min(1, strobe x ccr)` and receives `t_oh x t_pkt` |
| unicast frame, no phase lock | TX `Tw/2 + t_pkt` | as above |
| broadcast frame (RPL class, default) | TX `Tw + t_pkt` | every neighbour: RX `1.5 t_pkt` |
| idle | RX `ccr x t_check` per second | |

Receivers: data frames go to the sender's parent at that time (from `TEL`); echo and command frames received by a node
are its own echoes and commands plus the downward frames it forwards.

Current: `I = I_sleep + f_RX I_RX + f_TX I_TX + (f_RX + f_TX) I_MCU` with CC2420 RX 18.8 mA and TX 17.4 mA at 0 dBm
(CC2420 datasheet), MSP430 active 1.8 mA and standby 5.1 uA (Tmote Sky datasheet). Battery 2 x AA, 2600 mAh, linear.
Roots are mains powered and excluded.

## Parameters and sensitivity

Default: `ccr` 8 Hz, `t_check` 0.5 ms, phase lock on, RPL frames as broadcasts, overhearing on with `t_oh` = 1 packet.
Sensitivity sets, each changing one value: `ccr` 2, 4, 16 Hz; no phase lock; `t_check` 0.25 and 1 ms; RPL frames as
unicasts; no overhearing; overhearing 2 packet times. ContikiMAC's published defaults (Dunkels, SICS T2011:13) are
8 Hz and a sub-millisecond check; the ranges cover the values used in the literature.

## Metrics per run

Window: the primary window of the group in Phase 1 (`all` for S-A, S-X, S-B, S-C; `fail` for S-E; `late`,
450-890 s, for S-F; `flips` for S-D).

- **Primary: network lifetime** to the first client battery, from the highest average client current (bottleneck).
- Secondary: energy per delivered packet, total client energy, Jain index of client currents, mean current of the
  root's one-hop neighbours.

## Validity filter (LPL saturation)

Under LPL a node's neighbourhood is busy while anyone strobes. A run is **saturated** when, for some client, its own
plus its neighbours' strobing time exceeds 50 % of the window (default parameters). A cell is **valid** when at
least 8 of the 10 base seeds are unsaturated. Verdicts of invalid cells are reported but not interpreted: the counted
traffic could not be carried by such a MAC.

## Decision rule (per cell, arm vs base, seed-paired)

`r = ln(L_arm / L_base)` per seed.

| Verdict | Condition |
|---|---|
| SDN wins (energy) | Holm p < 0.05 (exact two-sided Wilcoxon on r) and median lifetime gain >= +10 %, and the Phase 1 PDR guard holds (lower 95 % CI bound of the PDR difference > -1 point) |
| SDN loses (energy) | Holm p < 0.05 and median lifetime change <= -10 % |
| Equivalent | TOST with +-5 % margin: both one-sided exact Wilcoxon tests (r - ln 1.05 < 0 and r + ln 1.05 > 0), Holm-corrected max p < 0.05 |
| Not demonstrated | everything else |

Families: one per group and arm for the two-sided tests, one per group and arm for TOST. Results are reported for the
default parameters; the sensitivity sets report how many verdicts stay the same.

## Limits

- The traffic (collisions, retransmissions, queueing, delays) comes from an always-on MAC. A real LPL MAC would
  delay, lose and retransmit differently, mostly under load; the saturation filter removes the worst cases but not the
  difference itself.
- Downward receptions and RPL frame types are approximated (see above); the sensitivity sets cover the main choices.
- The controller's decisions were taken on always-on dynamics; under LPL the same decisions might not be taken.
