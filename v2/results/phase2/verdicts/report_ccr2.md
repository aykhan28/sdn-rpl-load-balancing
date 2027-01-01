# Phase 2 energy: arm vs base (parameters `ccr2`)

Lifetime to the first client battery; seed-paired; Holm within group and arm. Rule: docs/PHASE2_PLAN.md.

## EA: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 301 | 248 | -15.9 % [-20.4, -9.2] | 0.0005 | 1.0000 | +0.00 | 0/20 | 12.40 -> 13.75 | 0.988 -> 0.971 | SDN loses |
| ea_i100_x5 | 198 | 181 | -9.0 % [-11.1, -6.4] | 0.0009 | 1.0000 | +0.00 | 0/20 | 2.98 -> 3.20 | 0.957 -> 0.938 | not demonstrated |
| ea_i100_x10 | 138 | 135 | -7.1 % [-10.5, -4.5] | 0.0008 | 1.0000 | +0.00 | 0/20 | 1.77 -> 1.94 | 0.926 -> 0.903 | not demonstrated |
| ea_i100_x20 | 83 | 79 | -4.6 % [-9.6, -4.2] | 0.0008 | 1.0000 | +0.00 | 0/20 | 1.17 -> 1.37 | 0.830 -> 0.843 | not demonstrated |
| ea_i100_x30 | 58 | 55 | -8.5 % [-13.5, -6.6] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.00 -> 1.20 | 0.783 -> 0.791 | not demonstrated |
| ea_i75_x1 | 295 | 257 | -13.6 % [-18.3, -6.7] | 0.0004 | 1.0000 | +0.00 | 0/20 | 12.45 -> 13.40 | 0.987 -> 0.969 | SDN loses |
| ea_i75_x5 | 194 | 184 | -7.0 % [-12.1, -4.4] | 0.0057 | 1.0000 | +0.00 | 0/20 | 2.91 -> 3.16 | 0.956 -> 0.945 | not demonstrated |
| ea_i75_x10 | 142 | 140 | -4.1 % [-8.0, -3.4] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.72 -> 1.86 | 0.922 -> 0.914 | not demonstrated |
| ea_i75_x20 | 84 | 78 | -7.1 % [-10.8, -4.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.11 -> 1.30 | 0.820 -> 0.828 | not demonstrated |
| ea_i75_x30 | 61 | 58 | -5.6 % [-9.4, -1.4] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.94 -> 1.11 | 0.767 -> 0.780 | not demonstrated |
| ea_i50_x1 | 301 | 257 | -14.1 % [-20.9, -10.2] | 0.0001 | 1.0000 | +0.00 | 0/20 | 12.30 -> 13.34 | 0.986 -> 0.967 | SDN loses |
| ea_i50_x5 | 198 | 179 | -9.5 % [-13.2, -7.3] | 0.0008 | 1.0000 | +0.00 | 0/20 | 2.89 -> 3.15 | 0.957 -> 0.935 | not demonstrated |
| ea_i50_x10 | 140 | 136 | -3.2 % [-5.6, +0.5] | 0.0215 | 1.0000 | +0.00 | 0/20 | 1.69 -> 1.84 | 0.912 -> 0.905 | not demonstrated |
| ea_i50_x20 | 86 | 83 | -3.2 % [-5.7, -1.4] | 0.0081 | 0.7905 | +0.00 | 0/20 | 1.11 -> 1.25 | 0.817 -> 0.833 | not demonstrated |
| ea_i50_x30 | 62 | 61 | -3.1 % [-5.4, -0.3] | 0.0084 | 1.0000 | +0.00 | 0/20 | 0.91 -> 1.06 | 0.760 -> 0.773 | not demonstrated |

## EA: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 301 | 248 | -15.9 % [-20.4, -9.2] | 0.0005 | 1.0000 | +0.00 | 0/20 | 12.40 -> 13.75 | 0.988 -> 0.971 | SDN loses |
| ea_i100_x5 | 198 | 181 | -9.0 % [-11.1, -6.4] | 0.0009 | 1.0000 | +0.00 | 0/20 | 2.98 -> 3.20 | 0.957 -> 0.938 | not demonstrated |
| ea_i100_x10 | 138 | 135 | -7.1 % [-10.5, -4.5] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.77 -> 1.94 | 0.926 -> 0.903 | not demonstrated |
| ea_i100_x20 | 83 | 79 | -5.5 % [-9.9, -4.2] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.17 -> 1.36 | 0.830 -> 0.843 | not demonstrated |
| ea_i100_x30 | 58 | 55 | -8.5 % [-13.5, -6.6] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.00 -> 1.20 | 0.783 -> 0.791 | not demonstrated |
| ea_i75_x1 | 295 | 257 | -13.6 % [-18.3, -6.7] | 0.0004 | 1.0000 | +0.00 | 0/20 | 12.45 -> 13.40 | 0.987 -> 0.969 | SDN loses |
| ea_i75_x5 | 194 | 184 | -7.0 % [-12.1, -4.4] | 0.0057 | 1.0000 | +0.00 | 0/20 | 2.91 -> 3.16 | 0.956 -> 0.945 | not demonstrated |
| ea_i75_x10 | 142 | 140 | -4.1 % [-8.0, -3.4] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.72 -> 1.86 | 0.922 -> 0.914 | not demonstrated |
| ea_i75_x20 | 84 | 78 | -7.1 % [-10.8, -4.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.11 -> 1.30 | 0.820 -> 0.828 | not demonstrated |
| ea_i75_x30 | 61 | 58 | -5.6 % [-9.4, -1.4] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.94 -> 1.11 | 0.767 -> 0.780 | not demonstrated |
| ea_i50_x1 | 301 | 257 | -14.1 % [-20.1, -10.2] | 0.0001 | 1.0000 | +0.00 | 0/20 | 12.30 -> 13.34 | 0.986 -> 0.967 | SDN loses |
| ea_i50_x5 | 198 | 178 | -10.6 % [-13.5, -7.3] | 0.0006 | 1.0000 | +0.00 | 0/20 | 2.89 -> 3.17 | 0.957 -> 0.935 | SDN loses |
| ea_i50_x10 | 140 | 136 | -3.2 % [-5.6, +0.5] | 0.0215 | 1.0000 | +0.00 | 0/20 | 1.69 -> 1.84 | 0.912 -> 0.905 | not demonstrated |
| ea_i50_x20 | 86 | 83 | -3.2 % [-5.7, -1.4] | 0.0081 | 0.7905 | +0.00 | 0/20 | 1.11 -> 1.25 | 0.817 -> 0.833 | not demonstrated |
| ea_i50_x30 | 62 | 61 | -3.1 % [-5.4, -0.3] | 0.0084 | 1.0000 | +0.00 | 0/20 | 0.91 -> 1.06 | 0.760 -> 0.773 | not demonstrated |

## EA: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 301 | 277 | -12.7 % [-15.1, -5.7] | 0.0023 | 1.0000 | +0.00 | 0/20 | 12.40 -> 13.03 | 0.988 -> 0.977 | SDN loses |
| ea_i100_x5 | 198 | 197 | -0.2 % [-2.0, +1.9] | 1.0000 | 0.0058 | +0.00 | 0/20 | 2.98 -> 3.09 | 0.957 -> 0.953 | equivalent |
| ea_i100_x10 | 138 | 139 | +0.0 % [-0.7, +1.5] | 1.0000 | 0.0005 | +0.00 | 0/20 | 1.77 -> 1.83 | 0.926 -> 0.928 | equivalent |
| ea_i100_x20 | 83 | 81 | -1.1 % [-3.2, +0.0] | 0.2934 | 0.0057 | +0.00 | 0/20 | 1.17 -> 1.26 | 0.830 -> 0.831 | equivalent |
| ea_i100_x30 | 58 | 57 | -1.6 % [-4.5, -0.2] | 0.0742 | 0.3841 | +0.00 | 0/20 | 1.00 -> 1.12 | 0.783 -> 0.802 | not demonstrated |
| ea_i75_x1 | 295 | 270 | -9.4 % [-13.0, -4.1] | 0.0004 | 1.0000 | +0.00 | 0/20 | 12.45 -> 13.07 | 0.987 -> 0.976 | not demonstrated |
| ea_i75_x5 | 194 | 191 | -2.0 % [-3.9, +1.0] | 1.0000 | 0.4049 | +0.00 | 0/20 | 2.91 -> 3.10 | 0.956 -> 0.950 | not demonstrated |
| ea_i75_x10 | 142 | 141 | -0.6 % [-2.6, +1.7] | 1.0000 | 0.0007 | +0.00 | 0/20 | 1.72 -> 1.81 | 0.922 -> 0.927 | equivalent |
| ea_i75_x20 | 84 | 84 | -0.3 % [-1.7, +0.2] | 1.0000 | 0.0003 | +0.00 | 0/20 | 1.11 -> 1.21 | 0.820 -> 0.834 | equivalent |
| ea_i75_x30 | 61 | 60 | -0.2 % [-2.1, +0.4] | 1.0000 | 0.0031 | +0.00 | 0/20 | 0.94 -> 1.02 | 0.767 -> 0.789 | equivalent |
| ea_i50_x1 | 301 | 275 | -5.5 % [-9.5, -4.0] | 0.0076 | 1.0000 | +0.00 | 0/20 | 12.30 -> 12.95 | 0.986 -> 0.977 | not demonstrated |
| ea_i50_x5 | 198 | 198 | -0.2 % [-1.9, +0.3] | 1.0000 | 0.1200 | +0.00 | 0/20 | 2.89 -> 3.05 | 0.957 -> 0.952 | not demonstrated |
| ea_i50_x10 | 140 | 142 | +0.7 % [+0.1, +2.2] | 1.0000 | 0.0029 | +0.00 | 0/20 | 1.69 -> 1.78 | 0.912 -> 0.914 | equivalent |
| ea_i50_x20 | 86 | 85 | +0.1 % [-0.8, +0.8] | 1.0000 | 0.0001 | +0.00 | 0/20 | 1.11 -> 1.15 | 0.817 -> 0.831 | equivalent |
| ea_i50_x30 | 62 | 63 | +0.3 % [-1.6, +2.0] | 1.0000 | 0.0001 | +0.00 | 0/20 | 0.91 -> 0.98 | 0.760 -> 0.794 | equivalent |

## EA: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 301 | 311 | +1.8 % [+0.0, +6.4] | 0.0308 | 0.1980 | +0.00 | 0/20 | 12.40 -> 12.71 | 0.988 -> 0.987 | not demonstrated |
| ea_i100_x5 | 198 | 232 | +18.6 % [+12.3, +23.1] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.98 -> 3.01 | 0.957 -> 0.968 | SDN wins |
| ea_i100_x10 | 138 | 177 | +25.2 % [+0.0, +32.5] | 0.0059 | 1.0000 | +0.00 | 0/20 | 1.77 -> 1.75 | 0.926 -> 0.942 | SDN wins |
| ea_i100_x20 | 83 | 115 | +38.0 % [+27.8, +42.4] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.17 -> 1.19 | 0.830 -> 0.892 | SDN wins |
| ea_i100_x30 | 58 | 81 | +39.7 % [+0.0, +41.2] | 0.0044 | 1.0000 | +0.00 | 0/20 | 1.00 -> 1.01 | 0.783 -> 0.855 | SDN wins |
| ea_i75_x1 | 295 | 310 | +1.3 % [+0.0, +7.1] | 0.0308 | 1.0000 | +0.00 | 0/20 | 12.45 -> 12.55 | 0.987 -> 0.987 | not demonstrated |
| ea_i75_x5 | 194 | 239 | +21.7 % [+18.6, +23.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.91 -> 2.97 | 0.956 -> 0.970 | SDN wins |
| ea_i75_x10 | 142 | 181 | +16.2 % [+0.0, +30.6] | 0.0059 | 1.0000 | +0.00 | 0/20 | 1.72 -> 1.75 | 0.922 -> 0.940 | SDN wins |
| ea_i75_x20 | 84 | 117 | +34.3 % [+29.4, +35.9] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.11 -> 1.14 | 0.820 -> 0.883 | SDN wins |
| ea_i75_x30 | 61 | 84 | +35.3 % [+0.0, +42.1] | 0.0044 | 1.0000 | +0.00 | 0/20 | 0.94 -> 0.96 | 0.767 -> 0.838 | SDN wins |
| ea_i50_x1 | 301 | 308 | +0.2 % [+0.0, +4.9] | 0.1354 | 0.3057 | +0.00 | 0/20 | 12.30 -> 12.37 | 0.986 -> 0.985 | not demonstrated |
| ea_i50_x5 | 198 | 242 | +21.7 % [+11.5, +25.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.89 -> 2.95 | 0.957 -> 0.970 | SDN wins |
| ea_i50_x10 | 140 | 180 | +20.8 % [+0.0, +32.9] | 0.0059 | 1.0000 | +0.00 | 0/20 | 1.69 -> 1.69 | 0.912 -> 0.941 | SDN wins |
| ea_i50_x20 | 86 | 120 | +38.4 % [+32.7, +43.1] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.11 -> 1.12 | 0.817 -> 0.883 | SDN wins |
| ea_i50_x30 | 62 | 88 | +37.8 % [+0.0, +43.6] | 0.0044 | 1.0000 | +0.00 | 0/20 | 0.91 -> 0.92 | 0.760 -> 0.836 | SDN wins |

## EB: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 182 | 176 | -1.6 % [-5.1, +2.1] | 1.0000 | 1.0000 | -0.04 | 0/20 | 7.58 -> 8.35 | 0.935 -> 0.934 | not demonstrated |
| eb_grid25_x5 | 124 | 124 | -1.3 % [-7.3, +7.1] | 1.0000 | 1.0000 | -0.03 | 0/20 | 3.82 -> 4.24 | 0.895 -> 0.894 | not demonstrated |
| eb_grid25_x10 | 78 | 75 | +0.0 % [-9.3, +10.3] | 1.0000 | 1.0000 | -0.21 | 0/20 | 2.84 -> 3.07 | 0.853 -> 0.859 | not demonstrated |
| eb_rand25lo_x2 | 276 | 196 | -22.5 % [-27.1, -17.7] | 0.0000 | 1.0000 | -0.11 | 0/20 | 6.29 -> 7.40 | 0.983 -> 0.944 | SDN loses |
| eb_rand25lo_x5 | 227 | 147 | -31.5 % [-39.7, -21.9] | 0.0003 | 1.0000 | -0.05 | 0/20 | 2.81 -> 3.44 | 0.974 -> 0.909 | SDN loses |
| eb_rand25lo_x10 | 166 | 115 | -30.2 % [-34.0, -10.1] | 0.0015 | 1.0000 | -0.04 | 0/20 | 1.78 -> 2.09 | 0.943 -> 0.896 | SDN loses |
| eb_rand25hi_x2 | 236 | 192 | -19.0 % [-26.0, -7.2] | 0.0006 | 1.0000 | -0.08 | 0/20 | 6.57 -> 7.55 | 0.973 -> 0.944 | SDN loses |
| eb_rand25hi_x5 | 177 | 133 | -25.4 % [-31.7, -16.6] | 0.0003 | 1.0000 | -0.07 | 0/20 | 3.08 -> 3.55 | 0.942 -> 0.913 | SDN loses |
| eb_rand25hi_x10 | 119 | 90 | -26.0 % [-33.1, -21.5] | 0.0000 | 1.0000 | -0.05 | 0/20 | 2.02 -> 2.36 | 0.915 -> 0.858 | SDN loses |
| eb_rand50hi_x2 | 148 | 126 | -13.5 % [-22.2, -6.0] | 0.0319 | 1.0000 | -0.14 | 0/20 | 7.45 -> 8.56 | 0.921 -> 0.899 | SDN loses |
| eb_rand50hi_x5 | 80 | 76 | -11.9 % [-25.5, +0.0] | 0.0600 | 1.0000 | -0.10 | 0/20 | 4.20 -> 4.57 | 0.837 -> 0.818 | not demonstrated |
| eb_rand50hi_x10 | 41 | 37 | -9.4 % [-22.6, +0.0] | 0.0183 | 1.0000 | -0.16 | 17/20 | 3.75 -> 4.11 | 0.757 -> 0.749 | not demonstrated (saturated) |

## EB: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 182 | 176 | -1.6 % [-5.1, +2.1] | 1.0000 | 1.0000 | -0.04 | 0/20 | 7.58 -> 8.35 | 0.935 -> 0.934 | not demonstrated |
| eb_grid25_x5 | 124 | 124 | -1.3 % [-7.3, +7.1] | 1.0000 | 1.0000 | -0.03 | 0/20 | 3.82 -> 4.24 | 0.895 -> 0.894 | not demonstrated |
| eb_grid25_x10 | 78 | 75 | +0.0 % [-9.3, +10.3] | 1.0000 | 1.0000 | -0.21 | 0/20 | 2.84 -> 3.07 | 0.853 -> 0.859 | not demonstrated |
| eb_rand25lo_x2 | 276 | 196 | -22.5 % [-27.1, -17.7] | 0.0000 | 1.0000 | -0.11 | 0/20 | 6.29 -> 7.40 | 0.983 -> 0.944 | SDN loses |
| eb_rand25lo_x5 | 227 | 147 | -31.5 % [-39.7, -21.9] | 0.0003 | 1.0000 | -0.05 | 0/20 | 2.81 -> 3.44 | 0.974 -> 0.909 | SDN loses |
| eb_rand25lo_x10 | 166 | 115 | -30.2 % [-34.0, -10.1] | 0.0015 | 1.0000 | -0.04 | 0/20 | 1.78 -> 2.09 | 0.943 -> 0.896 | SDN loses |
| eb_rand25hi_x2 | 236 | 192 | -19.0 % [-26.0, -7.2] | 0.0006 | 1.0000 | -0.08 | 0/20 | 6.57 -> 7.55 | 0.973 -> 0.944 | SDN loses |
| eb_rand25hi_x5 | 177 | 133 | -25.4 % [-31.7, -16.6] | 0.0003 | 1.0000 | -0.07 | 0/20 | 3.08 -> 3.55 | 0.942 -> 0.913 | SDN loses |
| eb_rand25hi_x10 | 119 | 90 | -26.0 % [-33.1, -21.5] | 0.0000 | 1.0000 | -0.05 | 0/20 | 2.02 -> 2.36 | 0.915 -> 0.858 | SDN loses |
| eb_rand50hi_x2 | 148 | 126 | -13.5 % [-22.2, -6.0] | 0.0319 | 1.0000 | -0.14 | 0/20 | 7.45 -> 8.56 | 0.921 -> 0.899 | SDN loses |
| eb_rand50hi_x5 | 80 | 76 | -11.9 % [-25.5, +0.0] | 0.0600 | 1.0000 | -0.10 | 0/20 | 4.20 -> 4.57 | 0.837 -> 0.818 | not demonstrated |
| eb_rand50hi_x10 | 41 | 37 | -9.4 % [-22.6, +0.0] | 0.0183 | 1.0000 | -0.13 | 17/20 | 3.75 -> 4.11 | 0.757 -> 0.749 | not demonstrated (saturated) |

## EB: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 182 | 187 | +2.4 % [-0.2, +9.7] | 0.1858 | 1.0000 | +0.00 | 0/20 | 7.58 -> 7.79 | 0.935 -> 0.942 | not demonstrated |
| eb_grid25_x5 | 124 | 136 | +12.0 % [+2.5, +22.5] | 0.0334 | 1.0000 | +0.00 | 0/20 | 3.82 -> 3.92 | 0.895 -> 0.908 | SDN wins |
| eb_grid25_x10 | 78 | 85 | +9.1 % [+4.0, +11.9] | 0.0064 | 1.0000 | +0.00 | 0/20 | 2.84 -> 2.75 | 0.853 -> 0.871 | not demonstrated |
| eb_rand25lo_x2 | 276 | 259 | -2.0 % [-9.9, +0.0] | 0.1208 | 1.0000 | +0.00 | 0/20 | 6.29 -> 6.53 | 0.983 -> 0.978 | not demonstrated |
| eb_rand25lo_x5 | 227 | 225 | +0.0 % [-5.2, +0.0] | 0.6055 | 1.0000 | +0.00 | 0/20 | 2.81 -> 2.88 | 0.974 -> 0.973 | not demonstrated |
| eb_rand25lo_x10 | 166 | 150 | +0.0 % [-10.4, +2.6] | 0.6055 | 1.0000 | +0.00 | 0/20 | 1.78 -> 1.80 | 0.943 -> 0.936 | not demonstrated |
| eb_rand25hi_x2 | 236 | 206 | -7.4 % [-20.5, +0.2] | 0.1858 | 1.0000 | -0.08 | 0/20 | 6.57 -> 7.10 | 0.973 -> 0.959 | not demonstrated |
| eb_rand25hi_x5 | 177 | 166 | -9.0 % [-13.2, -1.5] | 0.3190 | 1.0000 | +0.00 | 0/20 | 3.08 -> 3.24 | 0.942 -> 0.943 | not demonstrated |
| eb_rand25hi_x10 | 119 | 111 | -7.5 % [-11.5, -1.4] | 0.0218 | 1.0000 | +0.00 | 0/20 | 2.02 -> 2.09 | 0.915 -> 0.906 | not demonstrated |
| eb_rand50hi_x2 | 148 | 148 | -4.3 % [-8.0, +4.9] | 0.6055 | 1.0000 | -0.03 | 0/20 | 7.45 -> 7.90 | 0.921 -> 0.917 | not demonstrated |
| eb_rand50hi_x5 | 80 | 82 | +1.5 % [-1.7, +14.0] | 0.3270 | 1.0000 | -0.01 | 0/20 | 4.20 -> 4.22 | 0.837 -> 0.843 | not demonstrated |
| eb_rand50hi_x10 | 41 | 41 | +0.0 % [+0.0, +2.7] | 0.6055 | 1.0000 | +0.00 | 17/20 | 3.75 -> 3.92 | 0.757 -> 0.759 | not demonstrated (saturated) |

## EB: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 182 | 191 | +4.9 % [-2.4, +10.3] | 0.4016 | 1.0000 | +0.00 | 0/20 | 7.58 -> 8.20 | 0.935 -> 0.946 | not demonstrated |
| eb_grid25_x5 | 124 | 139 | +14.1 % [+5.9, +22.9] | 0.0029 | 1.0000 | -0.02 | 0/20 | 3.82 -> 4.11 | 0.895 -> 0.913 | SDN wins |
| eb_grid25_x10 | 78 | 91 | +18.7 % [+8.9, +31.7] | 0.0004 | 1.0000 | -0.09 | 0/20 | 2.84 -> 3.02 | 0.853 -> 0.883 | SDN wins |
| eb_rand25lo_x2 | 276 | 279 | +1.1 % [+0.0, +6.2] | 0.4016 | 1.0000 | +0.00 | 0/20 | 6.29 -> 6.45 | 0.983 -> 0.983 | not demonstrated |
| eb_rand25lo_x5 | 227 | 227 | +0.0 % [-1.3, +0.0] | 0.6377 | 1.0000 | +0.00 | 0/20 | 2.81 -> 2.89 | 0.974 -> 0.971 | not demonstrated |
| eb_rand25lo_x10 | 166 | 166 | +1.6 % [+0.0, +11.4] | 0.0078 | 1.0000 | +0.00 | 0/20 | 1.78 -> 1.79 | 0.943 -> 0.949 | not demonstrated |
| eb_rand25hi_x2 | 236 | 242 | +5.3 % [-2.5, +9.0] | 0.4287 | 1.0000 | +0.00 | 0/20 | 6.57 -> 6.83 | 0.973 -> 0.971 | not demonstrated |
| eb_rand25hi_x5 | 177 | 193 | +6.9 % [-0.0, +17.6] | 0.0971 | 1.0000 | +0.00 | 0/20 | 3.08 -> 3.20 | 0.942 -> 0.950 | not demonstrated |
| eb_rand25hi_x10 | 119 | 142 | +15.2 % [+8.6, +23.5] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.02 -> 2.11 | 0.915 -> 0.930 | SDN wins |
| eb_rand50hi_x2 | 148 | 159 | +8.4 % [+0.8, +11.3] | 0.0971 | 1.0000 | -0.00 | 0/20 | 7.45 -> 7.95 | 0.921 -> 0.926 | not demonstrated |
| eb_rand50hi_x5 | 80 | 101 | +17.6 % [+8.2, +28.7] | 0.0005 | 1.0000 | -0.01 | 0/20 | 4.20 -> 4.40 | 0.837 -> 0.868 | SDN wins |
| eb_rand50hi_x10 | 41 | 42 | +4.8 % [-2.1, +13.3] | 0.4323 | 1.0000 | -0.27 | 17/20 | 3.75 -> 4.63 | 0.757 -> 0.791 | not demonstrated (saturated) |

## EB2: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 117 | 98 | -10.6 % [-17.9, -1.6] | 0.0115 | 1.0000 | -0.19 | 0/20 | 8.29 -> 9.09 | 0.869 -> 0.845 | SDN loses |
| eb2_rand50sp_x5 | 69 | 59 | -9.3 % [-21.8, -0.8] | 0.0349 | 1.0000 | -0.06 | 0/20 | 4.64 -> 5.17 | 0.778 -> 0.751 | not demonstrated |
| eb2_rand50sp_x10 | 27 | 26 | +0.0 % [-13.4, +4.4] | 0.5995 | 1.0000 | -0.25 | 17/20 | 4.78 -> 5.84 | 0.695 -> 0.686 | not demonstrated (saturated) |
| eb2_rand50dn_x2 | 197 | 163 | -19.2 % [-27.2, -8.4] | 0.0004 | 1.0000 | -0.10 | 0/20 | 6.93 -> 8.08 | 0.966 -> 0.933 | SDN loses |
| eb2_rand50dn_x5 | 122 | 105 | -9.7 % [-27.4, -6.8] | 0.0079 | 1.0000 | -0.09 | 0/20 | 3.57 -> 4.17 | 0.912 -> 0.873 | not demonstrated |
| eb2_rand50dn_x10 | 75 | 54 | -23.4 % [-33.9, -6.2] | 0.0014 | 1.0000 | -0.15 | 16/20 | 2.77 -> 3.32 | 0.860 -> 0.814 | SDN loses (saturated) |

## EB2: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 117 | 98 | -10.6 % [-17.9, -1.6] | 0.0115 | 1.0000 | -0.19 | 0/20 | 8.29 -> 9.09 | 0.869 -> 0.845 | SDN loses |
| eb2_rand50sp_x5 | 69 | 59 | -9.3 % [-21.8, -0.8] | 0.0349 | 1.0000 | -0.06 | 0/20 | 4.64 -> 5.17 | 0.778 -> 0.751 | not demonstrated |
| eb2_rand50sp_x10 | 27 | 27 | +0.0 % [-15.1, +4.4] | 0.5619 | 1.0000 | -0.56 | 17/20 | 4.78 -> 5.79 | 0.695 -> 0.692 | not demonstrated (saturated) |
| eb2_rand50dn_x2 | 197 | 163 | -19.2 % [-27.2, -8.4] | 0.0004 | 1.0000 | -0.10 | 0/20 | 6.93 -> 8.08 | 0.966 -> 0.933 | SDN loses |
| eb2_rand50dn_x5 | 122 | 105 | -9.7 % [-27.4, -6.8] | 0.0079 | 1.0000 | -0.09 | 0/20 | 3.57 -> 4.17 | 0.912 -> 0.873 | not demonstrated |
| eb2_rand50dn_x10 | 75 | 54 | -23.4 % [-33.9, -6.2] | 0.0014 | 1.0000 | -0.15 | 16/20 | 2.77 -> 3.32 | 0.860 -> 0.814 | SDN loses (saturated) |

## EB2: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 117 | 121 | +0.4 % [+0.0, +9.8] | 0.0806 | 0.9921 | +0.00 | 0/20 | 8.29 -> 8.35 | 0.869 -> 0.872 | not demonstrated |
| eb2_rand50sp_x5 | 69 | 78 | +0.4 % [+0.0, +8.1] | 0.2396 | 0.9921 | +0.00 | 0/20 | 4.64 -> 4.58 | 0.778 -> 0.804 | not demonstrated |
| eb2_rand50sp_x10 | 27 | 28 | +0.0 % [+0.0, +2.9] | 0.8647 | 0.9083 | +0.00 | 17/20 | 4.78 -> 4.72 | 0.695 -> 0.674 | not demonstrated (saturated) |
| eb2_rand50dn_x2 | 197 | 190 | -2.6 % [-10.9, +3.8] | 0.8647 | 0.9921 | +0.00 | 0/20 | 6.93 -> 7.40 | 0.966 -> 0.957 | not demonstrated |
| eb2_rand50dn_x5 | 122 | 128 | +1.0 % [-5.6, +7.3] | 0.8647 | 0.6073 | -0.00 | 0/20 | 3.57 -> 3.61 | 0.912 -> 0.918 | not demonstrated |
| eb2_rand50dn_x10 | 75 | 78 | +0.0 % [-1.2, +7.4] | 0.8647 | 0.9921 | +0.00 | 16/20 | 2.77 -> 2.70 | 0.860 -> 0.867 | not demonstrated (saturated) |

## EB2: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 117 | 128 | +10.3 % [+2.0, +18.4] | 0.0192 | 1.0000 | -0.03 | 0/20 | 8.29 -> 8.85 | 0.869 -> 0.881 | SDN wins |
| eb2_rand50sp_x5 | 69 | 75 | +12.9 % [+5.5, +23.2] | 0.0039 | 1.0000 | -0.01 | 0/20 | 4.64 -> 4.81 | 0.778 -> 0.792 | SDN wins |
| eb2_rand50sp_x10 | 27 | 30 | +14.7 % [+2.2, +36.2] | 0.0093 | 1.0000 | -0.16 | 17/20 | 4.78 -> 4.96 | 0.695 -> 0.733 | SDN wins (saturated) |
| eb2_rand50dn_x2 | 197 | 223 | +9.4 % [-2.3, +17.2] | 0.0655 | 1.0000 | +0.00 | 0/20 | 6.93 -> 7.22 | 0.966 -> 0.962 | not demonstrated |
| eb2_rand50dn_x5 | 122 | 148 | +19.2 % [+9.8, +29.5] | 0.0004 | 1.0000 | +0.00 | 0/20 | 3.57 -> 3.62 | 0.912 -> 0.931 | SDN wins |
| eb2_rand50dn_x10 | 75 | 84 | +18.6 % [-2.8, +22.7] | 0.0655 | 1.0000 | -0.01 | 16/20 | 2.77 -> 2.91 | 0.860 -> 0.874 | not demonstrated (saturated) |

## EC: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 188 | 168 | -10.4 % [-15.1, -3.5] | 0.0000 | 1.0000 | +0.00 | 0/20 | 3.22 -> 3.44 | 0.961 -> 0.944 | SDN loses |
| ec_r90_x10 | 124 | 119 | -6.2 % [-9.8, -3.6] | 0.0006 | 1.0000 | +0.00 | 0/20 | 1.93 -> 2.13 | 0.914 -> 0.896 | not demonstrated |
| ec_r70_x5 | 152 | 140 | -7.1 % [-19.7, +0.6] | 0.0121 | 1.0000 | +0.00 | 0/20 | 4.16 -> 4.45 | 0.948 -> 0.937 | not demonstrated |
| ec_r70_x10 | 105 | 96 | -6.6 % [-13.8, -3.6] | 0.0029 | 1.0000 | +0.00 | 0/20 | 2.62 -> 2.87 | 0.919 -> 0.917 | not demonstrated |

## EC: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 188 | 168 | -10.4 % [-15.1, -3.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 3.22 -> 3.44 | 0.961 -> 0.944 | SDN loses |
| ec_r90_x10 | 124 | 119 | -6.2 % [-9.8, -3.6] | 0.0008 | 1.0000 | +0.00 | 0/20 | 1.93 -> 2.13 | 0.914 -> 0.898 | not demonstrated |
| ec_r70_x5 | 152 | 140 | -7.1 % [-19.7, +0.6] | 0.0121 | 1.0000 | +0.00 | 0/20 | 4.16 -> 4.45 | 0.948 -> 0.937 | not demonstrated |
| ec_r70_x10 | 105 | 96 | -6.6 % [-13.8, -3.6] | 0.0029 | 1.0000 | +0.00 | 0/20 | 2.62 -> 2.87 | 0.919 -> 0.917 | not demonstrated |

## EC: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 188 | 187 | +0.2 % [-6.9, +2.7] | 0.6760 | 0.1581 | +0.00 | 0/20 | 3.22 -> 3.43 | 0.961 -> 0.960 | not demonstrated |
| ec_r90_x10 | 124 | 124 | -2.2 % [-4.3, +0.6] | 0.4166 | 0.1274 | +0.00 | 0/20 | 1.93 -> 2.04 | 0.914 -> 0.912 | not demonstrated |
| ec_r70_x5 | 152 | 152 | -4.4 % [-7.5, +3.9] | 0.6760 | 0.2455 | +0.00 | 0/20 | 4.16 -> 4.27 | 0.948 -> 0.947 | not demonstrated |
| ec_r70_x10 | 105 | 101 | -1.6 % [-7.1, +1.8] | 0.6760 | 0.2455 | +0.00 | 0/20 | 2.62 -> 2.82 | 0.919 -> 0.924 | not demonstrated |

## EC: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 188 | 212 | +12.4 % [+0.9, +16.8] | 0.0023 | 1.0000 | +0.00 | 0/20 | 3.22 -> 3.26 | 0.961 -> 0.964 | SDN wins |
| ec_r90_x10 | 124 | 157 | +22.4 % [+3.6, +29.3] | 0.0004 | 1.0000 | +0.00 | 0/20 | 1.93 -> 1.94 | 0.914 -> 0.938 | SDN wins |
| ec_r70_x5 | 152 | 156 | +0.0 % [+0.0, +4.6] | 0.1353 | 0.2988 | +0.00 | 0/20 | 4.16 -> 4.30 | 0.948 -> 0.952 | not demonstrated |
| ec_r70_x10 | 105 | 122 | +13.6 % [+10.8, +17.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 2.62 -> 2.67 | 0.919 -> 0.932 | SDN wins |

## ED: jain vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 194 | 152 | -20.2 % [-25.8, -15.2] | 0.0000 | 1.0000 | -0.02 | 0/20 | 1.51 -> 1.76 | 0.935 -> 0.882 | SDN loses |
| ed_rep_x10 | 194 | 124 | -36.6 % [-49.8, -28.5] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.57 -> 2.08 | 0.951 -> 0.863 | SDN loses |
| ed_once_x20 | 122 | 85 | -16.4 % [-30.3, -10.4] | 0.0000 | 1.0000 | -0.01 | 0/20 | 1.04 -> 1.28 | 0.873 -> 0.793 | SDN loses |
| ed_rep_x20 | 122 | 82 | -27.9 % [-40.7, -20.0] | 0.0000 | 1.0000 | -0.21 | 0/20 | 1.07 -> 1.48 | 0.902 -> 0.829 | SDN loses |

## ED: dnh vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 194 | 152 | -20.2 % [-25.8, -15.2] | 0.0000 | 1.0000 | -0.02 | 0/20 | 1.51 -> 1.76 | 0.935 -> 0.882 | SDN loses |
| ed_rep_x10 | 194 | 124 | -36.6 % [-49.8, -28.5] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.57 -> 2.08 | 0.951 -> 0.863 | SDN loses |
| ed_once_x20 | 122 | 86 | -13.5 % [-29.5, -9.4] | 0.0000 | 1.0000 | -0.01 | 0/20 | 1.04 -> 1.27 | 0.873 -> 0.793 | SDN loses |
| ed_rep_x20 | 122 | 82 | -27.9 % [-40.7, -20.0] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.07 -> 1.52 | 0.902 -> 0.842 | SDN loses |

## ED: fixed vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 194 | 192 | -2.3 % [-4.2, -0.3] | 0.0146 | 0.1460 | -0.01 | 0/20 | 1.51 -> 1.65 | 0.935 -> 0.928 | not demonstrated |
| ed_rep_x10 | 194 | 161 | -18.1 % [-23.9, -14.1] | 0.0000 | 1.0000 | -0.05 | 0/20 | 1.57 -> 1.86 | 0.951 -> 0.919 | SDN loses |
| ed_once_x20 | 122 | 119 | -1.8 % [-4.1, +1.0] | 0.1893 | 0.0592 | -0.00 | 0/20 | 1.04 -> 1.15 | 0.873 -> 0.879 | not demonstrated |
| ed_rep_x20 | 122 | 116 | -3.4 % [-4.7, -0.5] | 0.0142 | 0.3073 | -0.05 | 0/20 | 1.07 -> 1.28 | 0.902 -> 0.900 | not demonstrated |

## ED: energy vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 194 | 196 | +0.0 % [+0.0, +2.2] | 0.3804 | 0.1586 | +0.00 | 0/20 | 1.51 -> 1.51 | 0.935 -> 0.936 | not demonstrated |
| ed_rep_x10 | 194 | 222 | +11.8 % [+0.0, +18.2] | 0.0015 | 1.0000 | +0.00 | 0/20 | 1.57 -> 1.58 | 0.951 -> 0.965 | SDN wins |
| ed_once_x20 | 122 | 124 | +1.5 % [+0.0, +17.4] | 0.0111 | 1.0000 | +0.00 | 0/20 | 1.04 -> 1.05 | 0.873 -> 0.883 | not demonstrated |
| ed_rep_x20 | 122 | 150 | +24.6 % [+17.9, +32.0] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.07 -> 1.09 | 0.902 -> 0.936 | SDN wins |

## EE: jain vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 84 | 87 | +3.1 % [-3.5, +9.8] | 0.3537 | 1.0000 | +0.05 | 0/20 | 26.00 -> 25.29 | 0.674 -> 0.690 | not demonstrated |
| ee_kill1_x10 | 48 | 49 | +3.0 % [-4.6, +7.7] | 0.4749 | 0.3787 | +0.11 | 0/20 | 3.93 -> 3.82 | 0.650 -> 0.649 | not demonstrated |
| ee_kill2_x1 | 64 | 62 | -3.5 % [-13.8, +0.0] | 0.0886 | 1.0000 | -1.88 | 0/20 | 28.00 -> 31.73 | 0.640 -> 0.653 | not demonstrated |
| ee_kill2_x10 | 63 | 42 | -30.9 % [-61.7, +0.0] | 0.0183 | 1.0000 | -5.03 | 0/20 | 3.26 -> 5.48 | 0.743 -> 0.737 | SDN loses |

## EE: dnh vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 84 | 87 | +3.1 % [-3.5, +9.8] | 0.3537 | 1.0000 | +0.05 | 0/20 | 26.00 -> 25.29 | 0.674 -> 0.690 | not demonstrated |
| ee_kill1_x10 | 48 | 49 | +3.0 % [-4.6, +7.7] | 0.4749 | 0.3787 | +0.11 | 0/20 | 3.93 -> 3.82 | 0.650 -> 0.649 | not demonstrated |
| ee_kill2_x1 | 64 | 62 | -3.5 % [-13.8, +0.0] | 0.0886 | 1.0000 | -1.88 | 0/20 | 28.00 -> 31.73 | 0.640 -> 0.653 | not demonstrated |
| ee_kill2_x10 | 63 | 42 | -30.9 % [-61.7, +0.0] | 0.0183 | 1.0000 | -5.03 | 0/20 | 3.26 -> 5.48 | 0.743 -> 0.737 | SDN loses |

## EE: fixed vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 84 | 86 | +0.0 % [-1.6, +3.6] | 1.0000 | 0.0474 | -0.00 | 0/20 | 26.00 -> 25.13 | 0.674 -> 0.682 | equivalent |
| ee_kill1_x10 | 48 | 48 | +0.0 % [+0.0, +0.1] | 1.0000 | 0.0112 | -0.00 | 0/20 | 3.93 -> 3.90 | 0.650 -> 0.650 | equivalent |
| ee_kill2_x1 | 64 | 64 | +0.0 % [+0.0, +0.0] | 1.0000 | 0.0005 | -0.21 | 0/20 | 28.00 -> 28.03 | 0.640 -> 0.654 | equivalent |
| ee_kill2_x10 | 63 | 64 | +0.0 % [-2.9, +0.0] | 1.0000 | 0.0797 | -0.13 | 0/20 | 3.26 -> 3.46 | 0.743 -> 0.745 | not demonstrated |

## EE: energy vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 84 | 84 | +0.0 % [-5.4, +2.2] | 1.0000 | 0.2258 | -0.03 | 0/20 | 26.00 -> 26.26 | 0.674 -> 0.681 | not demonstrated |
| ee_kill1_x10 | 48 | 48 | +0.0 % [-2.5, +3.3] | 1.0000 | 0.0833 | +0.00 | 0/20 | 3.93 -> 3.86 | 0.650 -> 0.657 | not demonstrated |
| ee_kill2_x1 | 64 | 64 | +0.0 % [+0.0, +0.0] | 1.0000 | 0.0001 | -0.06 | 0/20 | 28.00 -> 28.22 | 0.640 -> 0.645 | equivalent |
| ee_kill2_x10 | 63 | 67 | +0.0 % [+0.0, +0.6] | 1.0000 | 0.0833 | -0.04 | 0/20 | 3.26 -> 3.32 | 0.743 -> 0.750 | not demonstrated |

## EF: jain vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 323 | 270 | -21.2 % [-24.0, -9.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 11.45 -> 11.71 | 0.980 -> 0.949 | SDN loses |
| ef_ctrl_x10 | 146 | 168 | +13.4 % [+2.3, +19.9] | 0.0009 | 1.0000 | +0.00 | 0/20 | 1.68 -> 1.69 | 0.913 -> 0.924 | SDN wins |

## EF: dnh vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 323 | 270 | -21.2 % [-24.0, -9.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 11.45 -> 11.71 | 0.980 -> 0.949 | SDN loses |
| ef_ctrl_x10 | 146 | 168 | +13.4 % [+2.3, +19.9] | 0.0009 | 1.0000 | +0.00 | 0/20 | 1.68 -> 1.69 | 0.913 -> 0.924 | SDN wins |

## EF: fixed vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 323 | 270 | -18.7 % [-21.8, -9.5] | 0.0004 | 0.9979 | +0.00 | 0/20 | 11.45 -> 11.73 | 0.980 -> 0.960 | SDN loses |
| ef_ctrl_x10 | 146 | 148 | +0.0 % [+0.0, +1.5] | 0.3203 | 0.0017 | +0.00 | 0/20 | 1.68 -> 1.69 | 0.913 -> 0.913 | equivalent |

## EF: energy vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 323 | 348 | +0.4 % [+0.0, +12.6] | 0.0833 | 1.0000 | +0.00 | 0/20 | 11.45 -> 11.40 | 0.980 -> 0.986 | not demonstrated |
| ef_ctrl_x10 | 146 | 182 | +22.2 % [+0.0, +40.1] | 0.0020 | 1.0000 | +0.00 | 0/20 | 1.68 -> 1.67 | 0.913 -> 0.939 | SDN wins |

## EX: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 89 | 83 | -8.1 % [-11.3, -6.6] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.22 -> 2.50 | 0.849 -> 0.826 | not demonstrated |
| ex_i100_x30 | 31 | 29 | -17.4 % [-27.6, -8.2] | 0.0009 | 1.0000 | -0.28 | 0/20 | 1.67 -> 2.35 | 0.733 -> 0.775 | SDN loses |
| ex_i50_x10 | 93 | 89 | -6.0 % [-8.9, -2.7] | 0.0002 | 1.0000 | -0.00 | 0/20 | 2.07 -> 2.38 | 0.833 -> 0.843 | not demonstrated |
| ex_i50_x30 | 34 | 33 | -2.6 % [-6.2, -1.3] | 0.0002 | 0.9498 | -0.04 | 0/20 | 1.36 -> 1.67 | 0.650 -> 0.700 | not demonstrated |

## EX: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 89 | 83 | -8.1 % [-11.3, -6.6] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.22 -> 2.50 | 0.849 -> 0.826 | not demonstrated |
| ex_i100_x30 | 31 | 39 | +13.8 % [-8.7, +22.0] | 0.4610 | 1.0000 | -0.04 | 0/20 | 1.67 -> 2.08 | 0.733 -> 0.830 | not demonstrated |
| ex_i50_x10 | 93 | 89 | -6.0 % [-8.9, -2.7] | 0.0002 | 1.0000 | -0.00 | 0/20 | 2.07 -> 2.38 | 0.833 -> 0.843 | not demonstrated |
| ex_i50_x30 | 34 | 41 | -0.4 % [-2.7, +0.8] | 0.8695 | 0.1392 | -0.02 | 0/20 | 1.36 -> 1.58 | 0.650 -> 0.740 | not demonstrated |

## EX: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 89 | 88 | -1.7 % [-5.3, -0.1] | 0.0247 | 0.0362 | +0.00 | 0/20 | 2.22 -> 2.34 | 0.849 -> 0.851 | equivalent |
| ex_i100_x30 | 31 | 40 | +14.2 % [-7.3, +30.8] | 0.4949 | 0.6629 | -0.04 | 0/20 | 1.67 -> 2.09 | 0.733 -> 0.827 | not demonstrated |
| ex_i50_x10 | 93 | 91 | -0.2 % [-1.5, +0.8] | 0.4949 | 0.0013 | +0.00 | 0/20 | 2.07 -> 2.22 | 0.833 -> 0.846 | equivalent |
| ex_i50_x30 | 34 | 34 | +0.7 % [-0.6, +1.7] | 0.4949 | 0.0000 | +0.00 | 0/20 | 1.36 -> 1.49 | 0.650 -> 0.698 | equivalent |

## EX: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 89 | 122 | +33.4 % [+0.0, +36.0] | 0.0007 | 1.0000 | +0.00 | 0/20 | 2.22 -> 2.26 | 0.849 -> 0.895 | SDN wins |
| ex_i100_x30 | 31 | 45 | +35.4 % [+0.6, +46.1] | 0.0007 | 1.0000 | +0.01 | 0/20 | 1.67 -> 1.68 | 0.733 -> 0.828 | SDN wins |
| ex_i50_x10 | 93 | 128 | +36.8 % [+0.0, +40.0] | 0.0010 | 1.0000 | +0.00 | 0/20 | 2.07 -> 2.12 | 0.833 -> 0.887 | SDN wins |
| ex_i50_x30 | 34 | 51 | +47.4 % [+0.0, +51.0] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.36 -> 1.37 | 0.650 -> 0.753 | SDN wins |

## AB: fixedno1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 138 | 137 | -8.0 % [-9.5, -3.0] | 0.0014 | 1.0000 | +0.00 | 0/20 | 1.77 -> 1.95 | 0.926 -> 0.912 | not demonstrated |
| ab_ea_i100_x30 | 58 | 56 | -7.0 % [-10.4, -4.3] | 0.0014 | 1.0000 | -0.00 | 0/20 | 1.00 -> 1.22 | 0.783 -> 0.801 | not demonstrated |
| ab_eb_rand25hi_x5 | 177 | 129 | -28.4 % [-32.4, -9.2] | 0.0008 | 1.0000 | -0.06 | 0/20 | 3.08 -> 3.58 | 0.942 -> 0.909 | SDN loses |
| ab_ec_r70_x10 | 105 | 103 | -3.9 % [-8.6, +2.0] | 0.1231 | 0.9960 | +0.00 | 0/20 | 2.62 -> 2.80 | 0.919 -> 0.931 | not demonstrated |

## AB: fixedno2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 138 | 139 | +0.0 % [-0.7, +1.5] | 0.9265 | 0.0002 | +0.00 | 0/20 | 1.77 -> 1.83 | 0.926 -> 0.928 | equivalent |
| ab_ea_i100_x30 | 58 | 57 | -1.6 % [-4.5, -0.2] | 0.0247 | 0.2305 | +0.00 | 0/20 | 1.00 -> 1.12 | 0.783 -> 0.802 | not demonstrated |
| ab_eb_rand25hi_x5 | 177 | 166 | -7.5 % [-13.2, +0.9] | 0.1748 | 0.7738 | +0.00 | 0/20 | 3.08 -> 3.24 | 0.942 -> 0.946 | not demonstrated |
| ab_ec_r70_x10 | 105 | 104 | -0.9 % [-7.1, +3.1] | 0.5870 | 0.2455 | -0.01 | 0/20 | 2.62 -> 2.83 | 0.919 -> 0.924 | not demonstrated |

## AB: fixedno3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 138 | 139 | +0.0 % [-0.7, +1.5] | 0.9265 | 0.0002 | +0.00 | 0/20 | 1.77 -> 1.83 | 0.926 -> 0.928 | equivalent |
| ab_ea_i100_x30 | 58 | 57 | -1.6 % [-4.5, -0.2] | 0.0247 | 0.2305 | +0.00 | 0/20 | 1.00 -> 1.12 | 0.783 -> 0.802 | not demonstrated |
| ab_eb_rand25hi_x5 | 177 | 166 | -9.0 % [-13.2, -1.5] | 0.1595 | 0.8695 | +0.00 | 0/20 | 3.08 -> 3.24 | 0.942 -> 0.943 | not demonstrated |
| ab_ec_r70_x10 | 105 | 101 | -1.6 % [-7.1, +1.8] | 0.4506 | 0.2455 | +0.00 | 0/20 | 2.62 -> 2.82 | 0.919 -> 0.924 | not demonstrated |

## AB: fixedno4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 138 | 139 | +0.3 % [-0.2, +2.5] | 1.0000 | 0.0188 | +0.00 | 0/20 | 1.77 -> 1.83 | 0.926 -> 0.925 | equivalent |
| ab_ea_i100_x30 | 58 | 57 | -2.3 % [-3.5, +0.2] | 0.3820 | 0.0188 | +0.00 | 0/20 | 1.00 -> 1.10 | 0.783 -> 0.810 | equivalent |
| ab_eb_rand25hi_x5 | 177 | 165 | -5.3 % [-17.9, +3.8] | 0.3820 | 0.6629 | +0.00 | 0/20 | 3.08 -> 3.26 | 0.942 -> 0.946 | not demonstrated |
| ab_ec_r70_x10 | 105 | 104 | -0.6 % [-5.1, +4.2] | 1.0000 | 0.1231 | +0.00 | 0/20 | 2.62 -> 2.68 | 0.919 -> 0.929 | not demonstrated |

## AB: fixedno5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 138 | 139 | +0.0 % [-0.7, +1.5] | 0.9265 | 0.0002 | +0.00 | 0/20 | 1.77 -> 1.83 | 0.926 -> 0.928 | equivalent |
| ab_ea_i100_x30 | 58 | 57 | -1.6 % [-4.5, -0.2] | 0.0247 | 0.2305 | +0.00 | 0/20 | 1.00 -> 1.12 | 0.783 -> 0.802 | not demonstrated |
| ab_eb_rand25hi_x5 | 177 | 166 | -9.0 % [-13.2, -1.5] | 0.1595 | 0.8695 | +0.00 | 0/20 | 3.08 -> 3.24 | 0.942 -> 0.943 | not demonstrated |
| ab_ec_r70_x10 | 105 | 101 | -1.6 % [-7.1, +1.8] | 0.4506 | 0.2455 | +0.00 | 0/20 | 2.62 -> 2.82 | 0.919 -> 0.924 | not demonstrated |

## AB: fixedno6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 138 | 139 | +0.0 % [-0.7, +1.5] | 0.9265 | 0.0002 | +0.00 | 0/20 | 1.77 -> 1.83 | 0.926 -> 0.928 | equivalent |
| ab_ea_i100_x30 | 58 | 57 | -1.6 % [-4.5, -0.2] | 0.0247 | 0.2305 | +0.00 | 0/20 | 1.00 -> 1.12 | 0.783 -> 0.802 | not demonstrated |
| ab_eb_rand25hi_x5 | 177 | 166 | -9.0 % [-13.2, -1.5] | 0.1595 | 0.8695 | +0.00 | 0/20 | 3.08 -> 3.24 | 0.942 -> 0.943 | not demonstrated |
| ab_ec_r70_x10 | 105 | 101 | -1.6 % [-7.1, +1.8] | 0.4506 | 0.2455 | +0.00 | 0/20 | 2.62 -> 2.82 | 0.919 -> 0.924 | not demonstrated |

## AB: dnhp1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 138 | 139 | +0.3 % [-0.2, +2.5] | 1.0000 | 0.0188 | +0.00 | 0/20 | 1.77 -> 1.83 | 0.926 -> 0.925 | equivalent |
| ab_ea_i100_x30 | 58 | 57 | -2.3 % [-3.5, +0.2] | 0.3820 | 0.0188 | +0.00 | 0/20 | 1.00 -> 1.10 | 0.783 -> 0.810 | equivalent |
| ab_eb_rand25hi_x5 | 177 | 168 | -5.3 % [-17.9, +5.3] | 0.3820 | 0.6357 | +0.00 | 0/20 | 3.08 -> 3.26 | 0.942 -> 0.946 | not demonstrated |
| ab_ec_r70_x10 | 105 | 104 | -1.2 % [-7.6, +4.2] | 1.0000 | 0.2611 | +0.00 | 0/20 | 2.62 -> 2.70 | 0.919 -> 0.928 | not demonstrated |

## AB: dnhp2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 138 | 135 | -7.1 % [-10.5, -3.6] | 0.0005 | 1.0000 | +0.00 | 0/20 | 1.77 -> 1.95 | 0.926 -> 0.903 | not demonstrated |
| ab_ea_i100_x30 | 58 | 55 | -7.2 % [-11.4, -5.3] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.00 -> 1.19 | 0.783 -> 0.795 | not demonstrated |
| ab_eb_rand25hi_x5 | 177 | 138 | -23.6 % [-28.2, -12.6] | 0.0001 | 1.0000 | -0.06 | 0/20 | 3.08 -> 3.54 | 0.942 -> 0.910 | SDN loses |
| ab_ec_r70_x10 | 105 | 101 | -4.5 % [-13.3, +2.8] | 0.1536 | 1.0000 | -0.01 | 0/20 | 2.62 -> 2.82 | 0.919 -> 0.923 | not demonstrated |

## AB: dnhp3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 138 | 135 | -7.1 % [-10.5, -4.5] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.77 -> 1.94 | 0.926 -> 0.903 | not demonstrated |
| ab_ea_i100_x30 | 58 | 55 | -8.5 % [-13.5, -6.6] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.00 -> 1.20 | 0.783 -> 0.791 | not demonstrated |
| ab_eb_rand25hi_x5 | 177 | 133 | -25.4 % [-31.7, -16.6] | 0.0001 | 1.0000 | -0.07 | 0/20 | 3.08 -> 3.55 | 0.942 -> 0.913 | SDN loses |
| ab_ec_r70_x10 | 105 | 96 | -6.6 % [-13.8, -3.6] | 0.0014 | 1.0000 | +0.00 | 0/20 | 2.62 -> 2.87 | 0.919 -> 0.917 | not demonstrated |

## AB: dnhp4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 138 | 137 | -8.5 % [-10.1, -4.7] | 0.0003 | 1.0000 | +0.00 | 0/20 | 1.77 -> 1.96 | 0.926 -> 0.912 | not demonstrated |
| ab_ea_i100_x30 | 58 | 55 | -7.9 % [-10.4, -5.1] | 0.0003 | 1.0000 | -0.00 | 0/20 | 1.00 -> 1.22 | 0.783 -> 0.801 | not demonstrated |
| ab_eb_rand25hi_x5 | 177 | 129 | -29.9 % [-33.2, -9.2] | 0.0003 | 1.0000 | -0.07 | 0/20 | 3.08 -> 3.58 | 0.942 -> 0.907 | SDN loses |
| ab_ec_r70_x10 | 105 | 94 | -12.3 % [-17.6, -7.7] | 0.0001 | 1.0000 | +0.00 | 0/20 | 2.62 -> 2.94 | 0.919 -> 0.907 | SDN loses |

## AB: dnhp5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 138 | 135 | -7.1 % [-10.5, -4.5] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.77 -> 1.94 | 0.926 -> 0.903 | not demonstrated |
| ab_ea_i100_x30 | 58 | 55 | -8.5 % [-13.5, -6.6] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.00 -> 1.20 | 0.783 -> 0.791 | not demonstrated |
| ab_eb_rand25hi_x5 | 177 | 133 | -25.4 % [-31.7, -16.6] | 0.0001 | 1.0000 | -0.07 | 0/20 | 3.08 -> 3.55 | 0.942 -> 0.913 | SDN loses |
| ab_ec_r70_x10 | 105 | 96 | -6.6 % [-13.8, -3.6] | 0.0014 | 1.0000 | +0.00 | 0/20 | 2.62 -> 2.87 | 0.919 -> 0.917 | not demonstrated |

## AB: dnhp6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 138 | 135 | -7.1 % [-10.5, -4.5] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.77 -> 1.94 | 0.926 -> 0.903 | not demonstrated |
| ab_ea_i100_x30 | 58 | 55 | -8.5 % [-13.5, -6.6] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.00 -> 1.20 | 0.783 -> 0.791 | not demonstrated |
| ab_eb_rand25hi_x5 | 177 | 133 | -25.4 % [-31.7, -16.6] | 0.0001 | 1.0000 | -0.07 | 0/20 | 3.08 -> 3.55 | 0.942 -> 0.913 | SDN loses |
| ab_ec_r70_x10 | 105 | 96 | -6.6 % [-13.8, -3.6] | 0.0014 | 1.0000 | +0.00 | 0/20 | 2.62 -> 2.87 | 0.919 -> 0.917 | not demonstrated |

## AB: energyraw vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 138 | 176 | +25.5 % [+0.0, +30.0] | 0.0020 | 1.0000 | +0.00 | 0/20 | 1.77 -> 1.76 | 0.926 -> 0.943 | SDN wins |
| ab_ea_i100_x30 | 58 | 82 | +37.2 % [+0.0, +42.3] | 0.0015 | 1.0000 | +0.00 | 0/20 | 1.00 -> 1.01 | 0.783 -> 0.857 | SDN wins |
| ab_eb_rand25hi_x5 | 177 | 189 | +6.2 % [+2.4, +15.5] | 0.0020 | 1.0000 | +0.00 | 0/20 | 3.08 -> 3.23 | 0.942 -> 0.952 | not demonstrated |
| ab_ec_r70_x10 | 105 | 124 | +19.2 % [+9.0, +21.7] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.62 -> 2.63 | 0.919 -> 0.942 | SDN wins |

