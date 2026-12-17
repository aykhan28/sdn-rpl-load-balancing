# Nihai ozet: SDN destekli iki koklu RPL yuk dengeleme

Hucre: ortalama ± std (seed); p: Welch t-testi, ayni K'deki taban cizgiye gore. Jain-SDN = POLICY=jain; DNH-SDN = POLICY=bn + zarar verme (DR_TH=0.2, Q_TH=8; nihai denetleyici).

## 1. Hafif yuk (K=1, 0.93 pkt/s). DNH-SDN burada Jain-SDN ile sayisal olarak ozdes (sicak nokta hic yok)

| kosul | n | Jain | PDR % | gecikme ms | hop | kontrol pkt/dk |
|---|---|---|---|---|---|---|
| taban (s1) | 3 | 0.801 ± 0.006 | 100.0 ± 0.0 | 32 ± 0 | 1.29 ± 0.00 | 19.3 ± 0.4 |
| SDN (s2) | 3 | 0.974 ± 0.015 | 100.0 ± 0.0 | 37 ± 2 | 1.49 ± 0.08 | 23.8 ± 1.2 |
| taban flip-sonrasi (s3) | 3 | 0.808 ± 0.005 | 100.0 ± 0.0 | 33 ± 0 | 1.28 ± 0.00 | 16.0 ± 0.4 |
| SDN flip-sonrasi (s3) | 3 | 0.989 ± 0.003 | 100.0 ± 0.1 | 43 ± 5 | 1.66 ± 0.18 | 23.9 ± 0.5 |
| taban kok arizasi sonrasi (s4) | 3 | 0.500 ± 0.000 | 96.2 ± 0.4 | 41 ± 1 | 1.63 ± 0.00 | 14.7 ± 0.2 |
| SDN kok arizasi sonrasi (s4) | 3 | 0.500 ± 0.000 | 96.3 ± 0.3 | 42 ± 1 | 1.64 ± 0.00 | 15.1 ± 1.1 |

## 2. Tikanik rejim (INT=100 m)

| yuk | denetleyici | n | PDR % | gecikme ms | kuyruk kaybi | kontrol pkt/dk | hop | Jain |
|---|---|---|---|---|---|---|---|---|
| K=45 (42 pkt/s) | taban | 6 | 99.3 ± 0.8 | 286 ± 163 | 865 ± 361 | 24.5 ± 2.9 | 1.30 ± 0.01 | 0.805 ± 0.007 |
| K=45 (42 pkt/s) | Jain-SDN | 6 | 91.8 ± 3.0 (p=0.00) | 1963 ± 325 (p=0.00) | 3724 ± 1674 (p=0.01) | 40.4 ± 4.7 (p=0.00) | 1.43 ± 0.05 (p=0.00) | 0.965 ± 0.035 (p=0.00) |
| K=45 (42 pkt/s) | DNH-SDN | 6 | 97.7 ± 1.6 (p=0.06) | 672 ± 323 (p=0.03) | 1423 ± 1168 (p=0.31) | 31.4 ± 1.4 (p=0.00) | 1.33 ± 0.03 (p=0.08) | 0.835 ± 0.024 (p=0.03) |
| K=50 (47 pkt/s) | taban | 6 | 96.2 ± 1.3 | 1326 ± 251 | 2337 ± 699 | 27.3 ± 3.8 | 1.28 ± 0.01 | 0.818 ± 0.006 |
| K=50 (47 pkt/s) | Jain-SDN | 6 | 84.0 ± 4.7 (p=0.00) | 3025 ± 756 (p=0.00) | 6785 ± 1779 (p=0.00) | 45.6 ± 11.0 (p=0.01) | 1.44 ± 0.04 (p=0.00) | 0.987 ± 0.018 (p=0.00) |
| K=50 (47 pkt/s) | DNH-SDN | 6 | 96.5 ± 1.9 (p=0.74) | 1269 ± 175 (p=0.66) | 1756 ± 1054 (p=0.29) | 29.7 ± 2.8 (p=0.24) | 1.30 ± 0.01 (p=0.00) | 0.818 ± 0.005 (p=0.97) |
| K=60 (56 pkt/s) | taban | 6 | 83.3 ± 4.2 | 2396 ± 623 | 6934 ± 1534 | 38.2 ± 6.7 | 1.26 ± 0.03 | 0.871 ± 0.064 |
| K=60 (56 pkt/s) | Jain-SDN | 6 | 75.3 ± 1.8 (p=0.00) | 4093 ± 1020 (p=0.01) | 10153 ± 2046 (p=0.01) | 47.9 ± 5.9 (p=0.02) | 1.33 ± 0.04 (p=0.00) | 0.983 ± 0.013 (p=0.01) |
| K=60 (56 pkt/s) | DNH-SDN | 6 | 82.9 ± 6.8 (p=0.90) | 2521 ± 277 (p=0.67) | 7106 ± 3051 (p=0.91) | 39.2 ± 4.4 (p=0.76) | 1.26 ± 0.03 (p=0.97) | 0.859 ± 0.043 (p=0.71) |

## 3. Ablasyon: sicak nokta esigi (DNH-SDN)

| yuk | esik | n | PDR % | gecikme ms | kuyruk kaybi | kontrol pkt/dk |
|---|---|---|---|---|---|---|
| K=45 | DR_TH=0.2, Q_TH=8 (varsayilan) | 6 | 97.7 ± 1.6 (p=0.06) | 672 ± 323 (p=0.03) | 1423 ± 1168 (p=0.31) | 31.4 ± 1.4 (p=0.00) |
| K=45 | DR_TH=0.5, Q_TH=8 | 6 | 97.2 ± 1.5 (p=0.02) | 763 ± 252 (p=0.00) | 1453 ± 1158 (p=0.28) | 34.3 ± 4.5 (p=0.00) |
| K=45 | DR_TH=1.0, Q_TH=8 | 6 | 98.1 ± 1.6 (p=0.13) | 607 ± 311 (p=0.06) | 1172 ± 1149 (p=0.56) | 29.7 ± 1.3 (p=0.00) |
| K=45 | DR_TH=1.0, kuyruk kosulu kapali | 6 | 95.7 ± 1.8 (p=0.00) | 927 ± 407 (p=0.01) | 2066 ± 1126 (p=0.05) | 34.8 ± 4.3 (p=0.00) |
| K=50 | DR_TH=0.2, Q_TH=8 (varsayilan) | 6 | 96.5 ± 1.9 (p=0.74) | 1269 ± 175 (p=0.66) | 1756 ± 1054 (p=0.29) | 29.7 ± 2.8 (p=0.24) |
| K=50 | DR_TH=0.5, Q_TH=8 | 6 | 96.5 ± 1.9 (p=0.74) | 1269 ± 175 (p=0.66) | 1756 ± 1054 (p=0.29) | 29.7 ± 2.8 (p=0.24) |
| K=50 | DR_TH=1.0, Q_TH=8 | 6 | 96.5 ± 1.9 (p=0.74) | 1269 ± 175 (p=0.66) | 1756 ± 1054 (p=0.29) | 29.7 ± 2.8 (p=0.24) |
| K=50 | DR_TH=1.0, kuyruk kosulu kapali | 6 | 96.1 ± 1.6 (p=0.90) | 1321 ± 294 (p=0.97) | 1849 ± 451 (p=0.19) | 34.5 ± 4.4 (p=0.01) |

## 4. Tani: girisim menzili (K=50)

| kosul | n | PDR % | gecikme ms | kuyruk kaybi | kontrol pkt/dk |
|---|---|---|---|---|---|
| taban INT=100 m | 6 | 96.2 ± 1.3 | 1326 ± 251 | 2337 ± 699 | 27.3 ± 3.8 |
| Jain-SDN INT=100 m | 6 | 84.0 ± 4.7 (p=0.00) | 3025 ± 756 (p=0.00) | 6785 ± 1779 (p=0.00) | 45.6 ± 11.0 (p=0.01) |
| taban INT=50 m | 3 | 99.6 ± 0.3 | 88 ± 10 | 812 ± 695 | 19.2 ± 0.8 |
| Jain-SDN INT=50 m | 3 | 99.3 ± 0.0 (p=0.26) | 100 ± 10 (p=0.20) | 1030 ± 287 (p=0.65) | 23.1 ± 1.6 (p=0.03) |

## 5. Nedensellik deneyi: INT=50 m, K=80 (75 pkt/s), DNH parametreleri INT=100 m'deki varsayilanlar (ayarlama yok)

| denetleyici | n | PDR % | gecikme ms | kuyruk kaybi | kontrol pkt/dk | hop | Jain |
|---|---|---|---|---|---|---|---|
| taban | 10 | 88.5 ± 1.8 | 1521 ± 320 | 8250 ± 1596 | 20.4 ± 1.3 | 1.27 ± 0.04 | 0.870 ± 0.036 |
| Jain-SDN | 10 | 87.8 ± 2.1 (p=0.38) | 1603 ± 680 (p=0.74) | 9776 ± 2357 (p=0.11) | 22.8 ± 2.0 (p=0.01) | 1.37 ± 0.04 (p=0.00) | 0.969 ± 0.015 (p=0.00) |
| DNH-SDN | 10 | 91.0 ± 1.4 (p=0.00) | 1856 ± 180 (p=0.01) | 6033 ± 752 (p=0.00) | 25.2 ± 1.3 (p=0.00) | 1.29 ± 0.04 (p=0.28) | 0.856 ± 0.036 (p=0.42) |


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

