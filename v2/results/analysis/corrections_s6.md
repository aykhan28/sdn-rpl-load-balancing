
## 6. Report corrections (§6)

| # | Issue | Corrected value / status |
|---|---|---|
| 1 | "about 13/14 node share" for PDR 96.2-96.3% | Wrong. The reason is node 9 (it hears only R2; its nearest node is 55 m away, beyond the 50 m range). Its share of offered load is 0.0333/0.9333 = 3.6%, so expected PDR is about 96.4%. Measured 96.2-96.3%, which agrees. |
| 2 | S4 "SDN 35.6% faster" | Withdrawn. In every seed the baseline's R2 nodes are all also in SDN's R2 tree (7 common nodes); SDN additionally has the nodes it moved there (13, or 10 and 14). Those nodes still hear R1 directly, so they return quickly and pull the median down. Common set: migration rate 85.7% vs 85.7%, median 45.3±9.6 s vs 38.3±15.3 s, paired difference -0.8±32.7 s (median -11.4 s), Wilcoxon p=0.23 (n=18), not significant. Full set (biased): 45.3 vs 29.1 s. Source: fix6.md (A). |
| 3 | Energy metric | Carries no information (radio always on, 61.8 mW constant). Remove it from the paper, or give it as a secondary note using TX airtime. |
| 4 | Convergence quantized by 60 s bins | Fine-grained measure (30 s window, 5 s step, J>=0.90 held for 30 s): initial balance 70±10 s (old 80±35), post-flip 153±42 s (old 220±35). Source: fix6.md (B). |
| 5 | "M >= 15-20" | Not measured; marked as an estimate in the report. |
| 6 | Jain over only 2 roots | The congested-regime tables add PDR, delay, queue drops and control. Relay fairness is not yet added. |
| 7 | 3 seeds, no ablation | Congested regime: 6 seeds for baseline, Jain-SDN and DNH-SDN; hotspot-threshold ablation and interference-range diagnosis (INT=50 m, 3 seeds) added. Second topology and alternative baseline: not done. |
| 8 | Light load, so SDN only improves J | Congested regime added: Jain-SDN loses 8-12 points of PDR (K=45-60); DNH-SDN stays at baseline level at K=50 and 60, with a residual cost at K=45. |
| 9 | "nodes 10 and 13 were moved" | Seeds 1 and 3: 13, 10. Seed 2: 10, 14. |
