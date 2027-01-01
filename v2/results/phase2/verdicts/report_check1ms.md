# Phase 2 energy: arm vs base (parameters `check1ms`)

Lifetime to the first client battery; seed-paired; Holm within group and arm. Rule: docs/PHASE2_PLAN.md.

## EA: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 363 | 339 | -6.7 % [-9.0, -3.9] | 0.0002 | 1.0000 | +0.00 | 0/20 | 10.94 -> 11.48 | 0.996 -> 0.992 | not demonstrated |
| ea_i100_x5 | 224 | 217 | -3.7 % [-4.3, -2.2] | 0.0003 | 0.1638 | +0.00 | 0/20 | 2.63 -> 2.77 | 0.963 -> 0.955 | not demonstrated |
| ea_i100_x10 | 150 | 149 | -3.5 % [-5.0, -2.6] | 0.0001 | 0.5539 | +0.00 | 0/20 | 1.57 -> 1.72 | 0.913 -> 0.911 | not demonstrated |
| ea_i100_x20 | 88 | 85 | -4.1 % [-5.3, -3.2] | 0.0000 | 0.9138 | +0.00 | 0/20 | 1.06 -> 1.23 | 0.814 -> 0.825 | not demonstrated |
| ea_i100_x30 | 60 | 57 | -6.6 % [-9.2, -5.5] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.91 -> 1.10 | 0.753 -> 0.774 | not demonstrated |
| ea_i75_x1 | 359 | 344 | -6.1 % [-7.8, -2.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 10.92 -> 11.37 | 0.996 -> 0.991 | not demonstrated |
| ea_i75_x5 | 223 | 219 | -2.4 % [-4.4, -1.5] | 0.0041 | 0.0176 | +0.00 | 0/20 | 2.61 -> 2.77 | 0.963 -> 0.959 | equivalent |
| ea_i75_x10 | 153 | 152 | -2.2 % [-3.2, -0.8] | 0.0013 | 0.0053 | +0.00 | 0/20 | 1.55 -> 1.65 | 0.914 -> 0.914 | equivalent |
| ea_i75_x20 | 90 | 87 | -3.5 % [-4.0, -2.0] | 0.0000 | 0.1182 | +0.00 | 0/20 | 1.03 -> 1.18 | 0.811 -> 0.823 | not demonstrated |
| ea_i75_x30 | 63 | 62 | -2.7 % [-4.3, -1.4] | 0.0001 | 0.9138 | +0.00 | 0/20 | 0.87 -> 1.03 | 0.748 -> 0.768 | not demonstrated |
| ea_i50_x1 | 362 | 342 | -4.8 % [-7.8, -2.9] | 0.0002 | 1.0000 | +0.00 | 0/20 | 10.90 -> 11.33 | 0.996 -> 0.992 | not demonstrated |
| ea_i50_x5 | 224 | 216 | -3.4 % [-4.7, -2.5] | 0.0008 | 0.5716 | +0.00 | 0/20 | 2.60 -> 2.76 | 0.963 -> 0.953 | not demonstrated |
| ea_i50_x10 | 151 | 151 | -1.4 % [-1.9, +0.2] | 0.0306 | 0.0060 | +0.00 | 0/20 | 1.54 -> 1.67 | 0.909 -> 0.913 | equivalent |
| ea_i50_x20 | 91 | 90 | -1.2 % [-1.8, -0.9] | 0.0041 | 0.0725 | +0.00 | 0/20 | 1.02 -> 1.15 | 0.811 -> 0.829 | not demonstrated |
| ea_i50_x30 | 64 | 64 | -0.7 % [-1.5, +0.2] | 0.0583 | 0.9138 | +0.00 | 0/20 | 0.85 -> 0.99 | 0.745 -> 0.765 | not demonstrated |

## EA: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 363 | 339 | -6.7 % [-9.0, -3.9] | 0.0002 | 1.0000 | +0.00 | 0/20 | 10.94 -> 11.48 | 0.996 -> 0.992 | not demonstrated |
| ea_i100_x5 | 224 | 217 | -3.7 % [-4.3, -2.2] | 0.0003 | 0.1638 | +0.00 | 0/20 | 2.63 -> 2.77 | 0.963 -> 0.955 | not demonstrated |
| ea_i100_x10 | 150 | 149 | -3.5 % [-5.0, -2.6] | 0.0001 | 0.5539 | +0.00 | 0/20 | 1.57 -> 1.72 | 0.913 -> 0.911 | not demonstrated |
| ea_i100_x20 | 88 | 84 | -4.5 % [-5.4, -3.2] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.06 -> 1.22 | 0.814 -> 0.825 | not demonstrated |
| ea_i100_x30 | 60 | 57 | -6.6 % [-9.2, -5.5] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.91 -> 1.10 | 0.753 -> 0.774 | not demonstrated |
| ea_i75_x1 | 359 | 344 | -6.1 % [-7.8, -2.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 10.92 -> 11.37 | 0.996 -> 0.991 | not demonstrated |
| ea_i75_x5 | 223 | 219 | -2.4 % [-4.4, -1.5] | 0.0041 | 0.0176 | +0.00 | 0/20 | 2.61 -> 2.77 | 0.963 -> 0.959 | equivalent |
| ea_i75_x10 | 153 | 152 | -2.2 % [-3.2, -0.8] | 0.0013 | 0.0053 | +0.00 | 0/20 | 1.55 -> 1.65 | 0.914 -> 0.914 | equivalent |
| ea_i75_x20 | 90 | 87 | -3.5 % [-4.0, -2.0] | 0.0000 | 0.1182 | +0.00 | 0/20 | 1.03 -> 1.18 | 0.811 -> 0.823 | not demonstrated |
| ea_i75_x30 | 63 | 62 | -2.7 % [-4.3, -1.4] | 0.0001 | 0.9138 | +0.00 | 0/20 | 0.87 -> 1.03 | 0.748 -> 0.768 | not demonstrated |
| ea_i50_x1 | 362 | 343 | -4.8 % [-7.0, -2.9] | 0.0002 | 1.0000 | +0.00 | 0/20 | 10.90 -> 11.33 | 0.996 -> 0.992 | not demonstrated |
| ea_i50_x5 | 224 | 216 | -3.5 % [-4.8, -2.5] | 0.0008 | 0.7574 | +0.00 | 0/20 | 2.60 -> 2.77 | 0.963 -> 0.953 | not demonstrated |
| ea_i50_x10 | 151 | 151 | -1.4 % [-1.9, +0.2] | 0.0306 | 0.0060 | +0.00 | 0/20 | 1.54 -> 1.67 | 0.909 -> 0.913 | equivalent |
| ea_i50_x20 | 91 | 90 | -1.2 % [-1.8, -0.9] | 0.0041 | 0.0725 | +0.00 | 0/20 | 1.02 -> 1.15 | 0.811 -> 0.829 | not demonstrated |
| ea_i50_x30 | 64 | 64 | -0.7 % [-1.5, +0.2] | 0.0583 | 0.9138 | +0.00 | 0/20 | 0.85 -> 0.99 | 0.745 -> 0.765 | not demonstrated |

## EA: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 363 | 354 | -4.2 % [-6.0, -1.5] | 0.0029 | 0.1650 | +0.00 | 0/20 | 10.94 -> 11.23 | 0.996 -> 0.993 | not demonstrated |
| ea_i100_x5 | 224 | 223 | -0.3 % [-1.3, +0.2] | 1.0000 | 0.0000 | +0.00 | 0/20 | 2.63 -> 2.71 | 0.963 -> 0.963 | equivalent |
| ea_i100_x10 | 150 | 150 | -0.3 % [-0.7, +0.0] | 0.3982 | 0.0000 | +0.00 | 0/20 | 1.57 -> 1.63 | 0.913 -> 0.916 | equivalent |
| ea_i100_x20 | 88 | 86 | -1.6 % [-2.3, -0.4] | 0.0029 | 0.0000 | +0.00 | 0/20 | 1.06 -> 1.13 | 0.814 -> 0.821 | equivalent |
| ea_i100_x30 | 60 | 60 | -2.9 % [-4.2, -1.5] | 0.0001 | 0.0021 | +0.00 | 0/20 | 0.91 -> 1.00 | 0.753 -> 0.770 | equivalent |
| ea_i75_x1 | 359 | 354 | -2.4 % [-4.2, -1.1] | 0.0031 | 0.0037 | +0.00 | 0/20 | 10.92 -> 11.24 | 0.996 -> 0.993 | equivalent |
| ea_i75_x5 | 223 | 222 | -0.5 % [-1.2, +0.1] | 1.0000 | 0.0000 | +0.00 | 0/20 | 2.61 -> 2.71 | 0.963 -> 0.963 | equivalent |
| ea_i75_x10 | 153 | 152 | -0.2 % [-1.2, +0.3] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.55 -> 1.62 | 0.914 -> 0.919 | equivalent |
| ea_i75_x20 | 90 | 89 | -0.5 % [-0.8, -0.0] | 0.0658 | 0.0000 | +0.00 | 0/20 | 1.03 -> 1.10 | 0.811 -> 0.825 | equivalent |
| ea_i75_x30 | 63 | 62 | -1.0 % [-1.6, -0.4] | 0.0616 | 0.0014 | +0.00 | 0/20 | 0.87 -> 0.94 | 0.748 -> 0.771 | equivalent |
| ea_i50_x1 | 362 | 360 | -1.2 % [-2.2, +0.2] | 0.2899 | 0.0003 | +0.00 | 0/20 | 10.90 -> 11.18 | 0.996 -> 0.994 | equivalent |
| ea_i50_x5 | 224 | 225 | -0.1 % [-0.7, +0.4] | 1.0000 | 0.0000 | +0.00 | 0/20 | 2.60 -> 2.69 | 0.963 -> 0.962 | equivalent |
| ea_i50_x10 | 151 | 152 | +0.7 % [-0.1, +0.9] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.54 -> 1.60 | 0.909 -> 0.914 | equivalent |
| ea_i50_x20 | 91 | 90 | +0.1 % [-0.3, +0.3] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.02 -> 1.06 | 0.811 -> 0.824 | equivalent |
| ea_i50_x30 | 64 | 64 | +0.4 % [-0.0, +0.8] | 0.2069 | 0.0000 | +0.00 | 0/20 | 0.85 -> 0.92 | 0.745 -> 0.773 | equivalent |

## EA: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 363 | 382 | +4.5 % [+2.1, +6.1] | 0.0007 | 1.0000 | +0.00 | 0/20 | 10.94 -> 11.06 | 0.996 -> 0.996 | not demonstrated |
| ea_i100_x5 | 224 | 271 | +20.5 % [+18.0, +23.1] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.63 -> 2.65 | 0.963 -> 0.975 | SDN wins |
| ea_i100_x10 | 150 | 198 | +30.7 % [+0.0, +33.1] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.57 -> 1.57 | 0.913 -> 0.943 | SDN wins |
| ea_i100_x20 | 88 | 124 | +41.1 % [+37.2, +42.6] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.06 -> 1.07 | 0.814 -> 0.878 | SDN wins |
| ea_i100_x30 | 60 | 87 | +41.9 % [+0.0, +43.1] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.91 -> 0.92 | 0.753 -> 0.831 | SDN wins |
| ea_i75_x1 | 359 | 383 | +5.9 % [+1.3, +7.0] | 0.0007 | 1.0000 | +0.00 | 0/20 | 10.92 -> 10.98 | 0.996 -> 0.996 | not demonstrated |
| ea_i75_x5 | 223 | 273 | +22.0 % [+20.8, +23.5] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.61 -> 2.64 | 0.963 -> 0.976 | SDN wins |
| ea_i75_x10 | 153 | 201 | +27.1 % [+0.0, +31.8] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.55 -> 1.56 | 0.914 -> 0.941 | SDN wins |
| ea_i75_x20 | 90 | 126 | +39.2 % [+38.1, +40.8] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.03 -> 1.04 | 0.811 -> 0.876 | SDN wins |
| ea_i75_x30 | 63 | 89 | +41.2 % [+0.0, +44.2] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.87 -> 0.88 | 0.748 -> 0.825 | SDN wins |
| ea_i50_x1 | 362 | 382 | +5.0 % [+2.1, +5.8] | 0.0007 | 1.0000 | +0.00 | 0/20 | 10.90 -> 10.94 | 0.996 -> 0.996 | not demonstrated |
| ea_i50_x5 | 224 | 274 | +22.2 % [+18.5, +23.1] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.60 -> 2.62 | 0.963 -> 0.976 | SDN wins |
| ea_i50_x10 | 151 | 201 | +29.9 % [+0.0, +33.7] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.54 -> 1.54 | 0.909 -> 0.942 | SDN wins |
| ea_i50_x20 | 91 | 129 | +41.8 % [+40.3, +43.4] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.02 -> 1.03 | 0.811 -> 0.877 | SDN wins |
| ea_i50_x30 | 64 | 93 | +44.8 % [+0.0, +46.3] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.85 -> 0.86 | 0.745 -> 0.826 | SDN wins |

## EB: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 239 | 237 | +0.0 % [-2.2, +5.8] | 1.0000 | 0.4169 | -0.04 | 0/20 | 6.50 -> 6.88 | 0.967 -> 0.967 | not demonstrated |
| eb_grid25_x5 | 147 | 155 | +0.3 % [-1.9, +6.5] | 1.0000 | 1.0000 | -0.03 | 0/20 | 3.26 -> 3.48 | 0.909 -> 0.914 | not demonstrated |
| eb_grid25_x10 | 89 | 91 | +0.0 % [-6.7, +10.6] | 1.0000 | 0.9560 | -0.21 | 0/20 | 2.31 -> 2.47 | 0.846 -> 0.856 | not demonstrated |
| eb_rand25lo_x2 | 324 | 266 | -14.4 % [-18.9, -8.5] | 0.0058 | 1.0000 | -0.11 | 0/20 | 5.73 -> 6.21 | 0.995 -> 0.980 | SDN loses |
| eb_rand25lo_x5 | 264 | 174 | -23.2 % [-33.1, -20.2] | 0.0007 | 1.0000 | -0.05 | 0/20 | 2.57 -> 2.90 | 0.982 -> 0.939 | SDN loses |
| eb_rand25lo_x10 | 185 | 135 | -21.2 % [-30.1, -7.3] | 0.0058 | 1.0000 | -0.04 | 0/20 | 1.59 -> 1.74 | 0.952 -> 0.917 | SDN loses |
| eb_rand25hi_x2 | 290 | 256 | -10.6 % [-17.4, -0.4] | 0.0320 | 1.0000 | -0.08 | 0/20 | 5.81 -> 6.18 | 0.987 -> 0.976 | SDN loses |
| eb_rand25hi_x5 | 201 | 159 | -19.8 % [-25.6, -10.6] | 0.0008 | 1.0000 | -0.07 | 0/20 | 2.73 -> 2.94 | 0.957 -> 0.935 | SDN loses |
| eb_rand25hi_x10 | 135 | 104 | -24.9 % [-28.4, -20.4] | 0.0001 | 1.0000 | -0.05 | 0/20 | 1.76 -> 1.96 | 0.920 -> 0.865 | SDN loses |
| eb_rand50hi_x2 | 187 | 179 | -9.0 % [-13.0, -1.3] | 0.0566 | 1.0000 | -0.14 | 0/20 | 6.57 -> 7.00 | 0.956 -> 0.948 | not demonstrated |
| eb_rand50hi_x5 | 96 | 97 | -9.2 % [-20.6, +0.0] | 0.0697 | 1.0000 | -0.10 | 0/20 | 3.43 -> 3.67 | 0.858 -> 0.846 | not demonstrated |
| eb_rand50hi_x10 | 51 | 46 | -3.9 % [-10.7, +0.0] | 0.0671 | 1.0000 | -0.16 | 1/20 | 2.81 -> 2.95 | 0.760 -> 0.755 | not demonstrated |

## EB: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 239 | 237 | +0.0 % [-2.2, +5.8] | 1.0000 | 0.4169 | -0.04 | 0/20 | 6.50 -> 6.88 | 0.967 -> 0.967 | not demonstrated |
| eb_grid25_x5 | 147 | 155 | +0.3 % [-1.9, +6.5] | 1.0000 | 1.0000 | -0.03 | 0/20 | 3.26 -> 3.48 | 0.909 -> 0.914 | not demonstrated |
| eb_grid25_x10 | 89 | 91 | +0.0 % [-6.7, +10.6] | 1.0000 | 0.9560 | -0.21 | 0/20 | 2.31 -> 2.47 | 0.846 -> 0.856 | not demonstrated |
| eb_rand25lo_x2 | 324 | 266 | -14.4 % [-18.9, -8.5] | 0.0058 | 1.0000 | -0.11 | 0/20 | 5.73 -> 6.21 | 0.995 -> 0.980 | SDN loses |
| eb_rand25lo_x5 | 264 | 174 | -23.2 % [-33.1, -20.2] | 0.0007 | 1.0000 | -0.05 | 0/20 | 2.57 -> 2.90 | 0.982 -> 0.939 | SDN loses |
| eb_rand25lo_x10 | 185 | 135 | -21.2 % [-30.1, -7.3] | 0.0058 | 1.0000 | -0.04 | 0/20 | 1.59 -> 1.74 | 0.952 -> 0.917 | SDN loses |
| eb_rand25hi_x2 | 290 | 256 | -10.6 % [-17.4, -0.4] | 0.0320 | 1.0000 | -0.08 | 0/20 | 5.81 -> 6.18 | 0.987 -> 0.976 | SDN loses |
| eb_rand25hi_x5 | 201 | 159 | -19.8 % [-25.6, -10.6] | 0.0008 | 1.0000 | -0.07 | 0/20 | 2.73 -> 2.94 | 0.957 -> 0.935 | SDN loses |
| eb_rand25hi_x10 | 135 | 104 | -24.9 % [-28.4, -20.4] | 0.0001 | 1.0000 | -0.05 | 0/20 | 1.76 -> 1.96 | 0.920 -> 0.865 | SDN loses |
| eb_rand50hi_x2 | 187 | 179 | -9.0 % [-13.0, -1.3] | 0.0472 | 1.0000 | -0.14 | 0/20 | 6.57 -> 7.00 | 0.956 -> 0.948 | not demonstrated |
| eb_rand50hi_x5 | 96 | 97 | -9.2 % [-20.6, +0.0] | 0.0697 | 1.0000 | -0.10 | 0/20 | 3.43 -> 3.67 | 0.858 -> 0.846 | not demonstrated |
| eb_rand50hi_x10 | 51 | 46 | -4.2 % [-16.9, +0.0] | 0.0403 | 1.0000 | -0.13 | 1/20 | 2.81 -> 2.95 | 0.760 -> 0.755 | not demonstrated |

## EB: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 239 | 254 | +6.5 % [+0.4, +11.8] | 0.0038 | 1.0000 | +0.00 | 0/20 | 6.50 -> 6.63 | 0.967 -> 0.973 | not demonstrated |
| eb_grid25_x5 | 147 | 166 | +12.3 % [+3.2, +19.7] | 0.0037 | 1.0000 | +0.00 | 0/20 | 3.26 -> 3.30 | 0.909 -> 0.922 | SDN wins |
| eb_grid25_x10 | 89 | 99 | +9.6 % [+4.0, +15.2] | 0.0013 | 1.0000 | +0.00 | 0/20 | 2.31 -> 2.29 | 0.846 -> 0.858 | not demonstrated |
| eb_rand25lo_x2 | 324 | 320 | +0.0 % [-4.0, +0.5] | 0.9686 | 0.1237 | +0.00 | 0/20 | 5.73 -> 5.84 | 0.995 -> 0.993 | not demonstrated |
| eb_rand25lo_x5 | 264 | 261 | +0.0 % [-0.3, +0.0] | 0.9686 | 0.2306 | +0.00 | 0/20 | 2.57 -> 2.61 | 0.982 -> 0.980 | not demonstrated |
| eb_rand25lo_x10 | 185 | 172 | -1.2 % [-3.7, +0.0] | 0.5913 | 0.1934 | +0.00 | 0/20 | 1.59 -> 1.60 | 0.952 -> 0.946 | not demonstrated |
| eb_rand25hi_x2 | 290 | 275 | -3.3 % [-8.0, +2.8] | 0.9686 | 1.0000 | -0.08 | 0/20 | 5.81 -> 6.11 | 0.987 -> 0.985 | not demonstrated |
| eb_rand25hi_x5 | 201 | 196 | -4.7 % [-10.6, +2.2] | 0.9686 | 1.0000 | +0.00 | 0/20 | 2.73 -> 2.82 | 0.957 -> 0.963 | not demonstrated |
| eb_rand25hi_x10 | 135 | 132 | -3.0 % [-10.7, +1.8] | 0.7964 | 1.0000 | +0.00 | 0/20 | 1.76 -> 1.80 | 0.920 -> 0.911 | not demonstrated |
| eb_rand50hi_x2 | 187 | 194 | +0.6 % [-0.3, +5.3] | 0.9686 | 0.7958 | -0.03 | 0/20 | 6.57 -> 6.71 | 0.956 -> 0.957 | not demonstrated |
| eb_rand50hi_x5 | 96 | 103 | +3.3 % [+0.0, +12.3] | 0.5913 | 1.0000 | -0.01 | 0/20 | 3.43 -> 3.44 | 0.858 -> 0.866 | not demonstrated |
| eb_rand50hi_x10 | 51 | 51 | +0.0 % [+0.0, +3.5] | 0.3516 | 1.0000 | +0.00 | 1/20 | 2.81 -> 2.84 | 0.760 -> 0.762 | not demonstrated |

## EB: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 239 | 260 | +12.8 % [+3.0, +16.7] | 0.0003 | 1.0000 | +0.00 | 0/20 | 6.50 -> 6.83 | 0.967 -> 0.973 | SDN wins |
| eb_grid25_x5 | 147 | 175 | +18.4 % [+12.9, +28.6] | 0.0000 | 1.0000 | -0.02 | 0/20 | 3.26 -> 3.38 | 0.909 -> 0.932 | SDN wins |
| eb_grid25_x10 | 89 | 109 | +20.8 % [+15.2, +30.7] | 0.0000 | 1.0000 | -0.09 | 0/20 | 2.31 -> 2.45 | 0.846 -> 0.874 | SDN wins |
| eb_rand25lo_x2 | 324 | 340 | +3.3 % [+0.0, +5.5] | 0.0037 | 1.0000 | +0.00 | 0/20 | 5.73 -> 5.83 | 0.995 -> 0.995 | not demonstrated |
| eb_rand25lo_x5 | 264 | 268 | +0.0 % [+0.0, +8.4] | 0.0186 | 1.0000 | +0.00 | 0/20 | 2.57 -> 2.59 | 0.982 -> 0.982 | not demonstrated |
| eb_rand25lo_x10 | 185 | 188 | +0.0 % [+0.0, +13.0] | 0.0186 | 1.0000 | +0.00 | 0/20 | 1.59 -> 1.59 | 0.952 -> 0.952 | not demonstrated |
| eb_rand25hi_x2 | 290 | 317 | +10.0 % [+6.3, +10.8] | 0.0001 | 1.0000 | +0.00 | 0/20 | 5.81 -> 5.93 | 0.987 -> 0.990 | not demonstrated |
| eb_rand25hi_x5 | 201 | 236 | +12.7 % [+5.3, +21.8] | 0.0001 | 1.0000 | +0.00 | 0/20 | 2.73 -> 2.79 | 0.957 -> 0.969 | SDN wins |
| eb_rand25hi_x10 | 135 | 164 | +22.1 % [+10.1, +29.0] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.76 -> 1.78 | 0.920 -> 0.935 | SDN wins |
| eb_rand50hi_x2 | 187 | 217 | +13.3 % [+6.1, +19.7] | 0.0000 | 1.0000 | -0.00 | 0/20 | 6.57 -> 6.81 | 0.956 -> 0.961 | SDN wins |
| eb_rand50hi_x5 | 96 | 132 | +18.0 % [+13.1, +34.4] | 0.0000 | 1.0000 | -0.01 | 0/20 | 3.43 -> 3.56 | 0.858 -> 0.895 | SDN wins |
| eb_rand50hi_x10 | 51 | 60 | +20.1 % [+7.2, +26.9] | 0.0010 | 1.0000 | -0.27 | 1/20 | 2.81 -> 3.15 | 0.760 -> 0.805 | SDN wins |

## EB2: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 167 | 148 | -3.0 % [-12.6, +0.0] | 0.2404 | 1.0000 | -0.19 | 0/20 | 6.89 -> 7.29 | 0.923 -> 0.903 | not demonstrated |
| eb2_rand50sp_x5 | 85 | 78 | -4.1 % [-23.0, +0.1] | 0.1938 | 1.0000 | -0.06 | 0/20 | 3.77 -> 4.12 | 0.808 -> 0.775 | not demonstrated |
| eb2_rand50sp_x10 | 36 | 34 | -1.1 % [-9.2, +0.0] | 0.2404 | 1.0000 | -0.25 | 1/20 | 3.31 -> 3.99 | 0.689 -> 0.654 | not demonstrated |
| eb2_rand50dn_x2 | 237 | 215 | -7.6 % [-12.1, -2.3] | 0.0061 | 1.0000 | -0.10 | 0/20 | 6.33 -> 6.79 | 0.980 -> 0.971 | not demonstrated |
| eb2_rand50dn_x5 | 147 | 135 | -7.8 % [-14.8, -0.6] | 0.1938 | 1.0000 | -0.09 | 0/20 | 3.11 -> 3.40 | 0.929 -> 0.918 | not demonstrated |
| eb2_rand50dn_x10 | 87 | 69 | -17.6 % [-26.1, -3.9] | 0.0333 | 1.0000 | -0.15 | 0/20 | 2.18 -> 2.50 | 0.879 -> 0.846 | SDN loses |

## EB2: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 167 | 148 | -3.0 % [-12.6, +0.0] | 0.2404 | 1.0000 | -0.19 | 0/20 | 6.89 -> 7.29 | 0.923 -> 0.903 | not demonstrated |
| eb2_rand50sp_x5 | 85 | 78 | -4.1 % [-23.0, +0.1] | 0.1938 | 1.0000 | -0.06 | 0/20 | 3.77 -> 4.12 | 0.808 -> 0.775 | not demonstrated |
| eb2_rand50sp_x10 | 36 | 35 | -2.9 % [-8.3, +0.0] | 0.2404 | 1.0000 | -0.56 | 1/20 | 3.31 -> 3.93 | 0.689 -> 0.669 | not demonstrated |
| eb2_rand50dn_x2 | 237 | 215 | -7.6 % [-12.1, -2.3] | 0.0061 | 1.0000 | -0.10 | 0/20 | 6.33 -> 6.79 | 0.980 -> 0.971 | not demonstrated |
| eb2_rand50dn_x5 | 147 | 135 | -7.8 % [-14.8, -0.6] | 0.1938 | 1.0000 | -0.09 | 0/20 | 3.11 -> 3.40 | 0.929 -> 0.918 | not demonstrated |
| eb2_rand50dn_x10 | 87 | 69 | -17.6 % [-26.1, -3.9] | 0.0333 | 1.0000 | -0.15 | 0/20 | 2.18 -> 2.50 | 0.879 -> 0.846 | SDN loses |

## EB2: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 167 | 176 | +1.4 % [+0.0, +8.8] | 0.0029 | 1.0000 | +0.00 | 0/20 | 6.89 -> 6.93 | 0.923 -> 0.934 | not demonstrated |
| eb2_rand50sp_x5 | 85 | 94 | +0.4 % [+0.0, +4.3] | 0.6057 | 0.2095 | +0.00 | 0/20 | 3.77 -> 3.76 | 0.808 -> 0.824 | not demonstrated |
| eb2_rand50sp_x10 | 36 | 37 | +0.0 % [+0.0, +1.6] | 1.0000 | 0.1517 | +0.00 | 1/20 | 3.31 -> 3.28 | 0.689 -> 0.678 | not demonstrated |
| eb2_rand50dn_x2 | 237 | 245 | +0.9 % [-5.9, +5.7] | 1.0000 | 0.0983 | +0.00 | 0/20 | 6.33 -> 6.50 | 0.980 -> 0.980 | not demonstrated |
| eb2_rand50dn_x5 | 147 | 156 | +3.0 % [-1.2, +8.8] | 0.2228 | 1.0000 | -0.00 | 0/20 | 3.11 -> 3.14 | 0.929 -> 0.938 | not demonstrated |
| eb2_rand50dn_x10 | 87 | 90 | +0.0 % [-0.9, +6.8] | 0.6489 | 0.5793 | +0.00 | 0/20 | 2.18 -> 2.19 | 0.879 -> 0.885 | not demonstrated |

## EB2: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 167 | 189 | +19.9 % [+8.7, +26.6] | 0.0000 | 1.0000 | -0.03 | 0/20 | 6.89 -> 7.06 | 0.923 -> 0.934 | SDN wins |
| eb2_rand50sp_x5 | 85 | 107 | +24.7 % [+6.3, +32.2] | 0.0000 | 1.0000 | -0.01 | 0/20 | 3.77 -> 3.87 | 0.808 -> 0.830 | SDN wins |
| eb2_rand50sp_x10 | 36 | 41 | +12.5 % [+5.0, +27.0] | 0.0007 | 1.0000 | -0.16 | 1/20 | 3.31 -> 3.54 | 0.689 -> 0.724 | SDN wins |
| eb2_rand50dn_x2 | 237 | 269 | +10.4 % [+7.2, +15.6] | 0.0000 | 1.0000 | +0.00 | 0/20 | 6.33 -> 6.48 | 0.980 -> 0.983 | SDN wins |
| eb2_rand50dn_x5 | 147 | 182 | +21.8 % [+14.5, +35.3] | 0.0000 | 1.0000 | +0.00 | 0/20 | 3.11 -> 3.18 | 0.929 -> 0.951 | SDN wins |
| eb2_rand50dn_x10 | 87 | 107 | +21.5 % [+6.3, +26.2] | 0.0003 | 1.0000 | -0.01 | 0/20 | 2.18 -> 2.28 | 0.879 -> 0.890 | SDN wins |

## EC: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 212 | 203 | -4.3 % [-6.2, -2.0] | 0.0010 | 1.0000 | +0.00 | 0/20 | 2.74 -> 2.91 | 0.962 -> 0.956 | not demonstrated |
| ec_r90_x10 | 138 | 135 | -3.7 % [-5.0, -2.0] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.66 -> 1.81 | 0.904 -> 0.897 | not demonstrated |
| ec_r70_x5 | 184 | 179 | -5.5 % [-10.8, +0.9] | 0.0385 | 1.0000 | +0.00 | 0/20 | 3.12 -> 3.34 | 0.955 -> 0.944 | not demonstrated |
| ec_r70_x10 | 120 | 117 | -5.4 % [-10.4, -0.7] | 0.0385 | 1.0000 | +0.00 | 0/20 | 1.97 -> 2.20 | 0.904 -> 0.900 | not demonstrated |

## EC: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 212 | 203 | -4.2 % [-5.9, -2.0] | 0.0018 | 0.9960 | +0.00 | 0/20 | 2.74 -> 2.91 | 0.962 -> 0.956 | not demonstrated |
| ec_r90_x10 | 138 | 135 | -3.7 % [-5.0, -2.0] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.66 -> 1.81 | 0.904 -> 0.899 | not demonstrated |
| ec_r70_x5 | 184 | 179 | -5.5 % [-10.8, +0.9] | 0.0385 | 1.0000 | +0.00 | 0/20 | 3.12 -> 3.34 | 0.955 -> 0.944 | not demonstrated |
| ec_r70_x10 | 120 | 117 | -5.4 % [-10.4, -0.7] | 0.0385 | 1.0000 | +0.00 | 0/20 | 1.97 -> 2.20 | 0.904 -> 0.900 | not demonstrated |

## EC: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 212 | 212 | +0.4 % [-1.3, +1.0] | 1.0000 | 0.0000 | +0.00 | 0/20 | 2.74 -> 2.86 | 0.962 -> 0.963 | equivalent |
| ec_r90_x10 | 138 | 138 | -0.7 % [-1.6, +0.3] | 0.3497 | 0.0000 | +0.00 | 0/20 | 1.66 -> 1.74 | 0.904 -> 0.906 | equivalent |
| ec_r70_x5 | 184 | 185 | +0.2 % [-2.5, +1.2] | 1.0000 | 0.0010 | +0.00 | 0/20 | 3.12 -> 3.22 | 0.955 -> 0.953 | equivalent |
| ec_r70_x10 | 120 | 121 | -0.0 % [-2.8, +3.6] | 1.0000 | 0.0164 | +0.00 | 0/20 | 1.97 -> 2.11 | 0.904 -> 0.908 | equivalent |

## EC: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 212 | 253 | +18.2 % [+10.4, +20.2] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.74 -> 2.76 | 0.962 -> 0.972 | SDN wins |
| ec_r90_x10 | 138 | 183 | +26.9 % [+9.6, +32.7] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.66 -> 1.66 | 0.904 -> 0.934 | SDN wins |
| ec_r70_x5 | 184 | 215 | +12.7 % [+1.4, +17.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 3.12 -> 3.17 | 0.955 -> 0.964 | SDN wins |
| ec_r70_x10 | 120 | 147 | +18.8 % [+12.3, +22.3] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.97 -> 2.00 | 0.904 -> 0.927 | SDN wins |

## ED: jain vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 203 | 156 | -18.5 % [-24.0, -7.7] | 0.0000 | 1.0000 | -0.02 | 0/20 | 1.47 -> 1.67 | 0.939 -> 0.906 | SDN loses |
| ed_rep_x10 | 206 | 165 | -21.1 % [-33.6, -13.3] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.50 -> 1.82 | 0.956 -> 0.922 | SDN loses |
| ed_once_x20 | 126 | 91 | -12.1 % [-27.4, -6.2] | 0.0000 | 1.0000 | -0.01 | 0/20 | 1.00 -> 1.22 | 0.867 -> 0.809 | SDN loses |
| ed_rep_x20 | 128 | 103 | -19.5 % [-28.9, -8.5] | 0.0000 | 1.0000 | -0.21 | 0/20 | 1.02 -> 1.29 | 0.904 -> 0.868 | SDN loses |

## ED: dnh vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 203 | 156 | -18.5 % [-24.0, -7.7] | 0.0000 | 1.0000 | -0.02 | 0/20 | 1.47 -> 1.67 | 0.939 -> 0.906 | SDN loses |
| ed_rep_x10 | 206 | 165 | -21.1 % [-33.6, -13.3] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.50 -> 1.82 | 0.956 -> 0.922 | SDN loses |
| ed_once_x20 | 126 | 91 | -8.6 % [-26.8, -5.9] | 0.0000 | 1.0000 | -0.01 | 0/20 | 1.00 -> 1.22 | 0.867 -> 0.812 | not demonstrated |
| ed_rep_x20 | 128 | 101 | -19.6 % [-28.9, -8.5] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.02 -> 1.33 | 0.904 -> 0.868 | SDN loses |

## ED: fixed vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 203 | 205 | -0.7 % [-1.1, +1.4] | 0.7841 | 0.0107 | -0.01 | 0/20 | 1.47 -> 1.57 | 0.939 -> 0.942 | equivalent |
| ed_rep_x10 | 206 | 202 | -1.7 % [-3.7, -0.1] | 0.0286 | 0.0063 | -0.05 | 0/20 | 1.50 -> 1.63 | 0.956 -> 0.957 | equivalent |
| ed_once_x20 | 126 | 124 | -1.5 % [-2.4, -0.7] | 0.0430 | 0.0107 | -0.00 | 0/20 | 1.00 -> 1.09 | 0.867 -> 0.880 | equivalent |
| ed_rep_x20 | 128 | 124 | -2.1 % [-3.4, -0.8] | 0.0286 | 0.0020 | -0.05 | 0/20 | 1.02 -> 1.14 | 0.904 -> 0.915 | equivalent |

## ED: energy vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 203 | 204 | +0.0 % [+0.0, +0.5] | 0.2661 | 0.1448 | +0.00 | 0/20 | 1.47 -> 1.48 | 0.939 -> 0.942 | not demonstrated |
| ed_rep_x10 | 206 | 240 | +16.0 % [+0.0, +18.6] | 0.0015 | 1.0000 | +0.00 | 0/20 | 1.50 -> 1.50 | 0.956 -> 0.970 | SDN wins |
| ed_once_x20 | 126 | 127 | +0.8 % [+0.1, +18.9] | 0.0093 | 1.0000 | +0.00 | 0/20 | 1.00 -> 1.01 | 0.867 -> 0.877 | not demonstrated |
| ed_rep_x20 | 128 | 157 | +23.4 % [+21.1, +31.3] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.02 -> 1.02 | 0.904 -> 0.936 | SDN wins |

## EE: jain vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 183 | 188 | +0.6 % [-1.9, +4.1] | 0.5547 | 0.0956 | +0.05 | 0/20 | 15.57 -> 15.22 | 0.886 -> 0.894 | not demonstrated |
| ee_kill1_x10 | 63 | 64 | -0.0 % [-1.4, +2.7] | 0.5547 | 0.0001 | +0.11 | 0/20 | 2.91 -> 2.80 | 0.645 -> 0.649 | equivalent |
| ee_kill2_x1 | 181 | 173 | -4.8 % [-16.8, +0.0] | 0.0229 | 1.0000 | -1.88 | 0/20 | 15.62 -> 16.88 | 0.893 -> 0.880 | not demonstrated |
| ee_kill2_x10 | 140 | 95 | -30.5 % [-52.4, -14.1] | 0.0000 | 1.0000 | -5.03 | 0/20 | 2.16 -> 2.84 | 0.895 -> 0.859 | SDN loses |

## EE: dnh vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 183 | 188 | +0.6 % [-1.9, +4.1] | 0.5547 | 0.0956 | +0.05 | 0/20 | 15.57 -> 15.22 | 0.886 -> 0.894 | not demonstrated |
| ee_kill1_x10 | 63 | 64 | -0.0 % [-1.4, +2.7] | 0.5547 | 0.0001 | +0.11 | 0/20 | 2.91 -> 2.80 | 0.645 -> 0.649 | equivalent |
| ee_kill2_x1 | 181 | 173 | -4.8 % [-16.8, +0.0] | 0.0229 | 1.0000 | -1.88 | 0/20 | 15.62 -> 16.88 | 0.893 -> 0.880 | not demonstrated |
| ee_kill2_x10 | 140 | 95 | -30.5 % [-52.4, -14.1] | 0.0000 | 1.0000 | -5.03 | 0/20 | 2.16 -> 2.84 | 0.895 -> 0.859 | SDN loses |

## EE: fixed vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 183 | 185 | +0.0 % [-1.4, +2.4] | 1.0000 | 0.0041 | -0.00 | 0/20 | 15.57 -> 15.21 | 0.886 -> 0.893 | equivalent |
| ee_kill1_x10 | 63 | 63 | +0.0 % [-0.2, +0.0] | 1.0000 | 0.0000 | -0.00 | 0/20 | 2.91 -> 2.88 | 0.645 -> 0.649 | equivalent |
| ee_kill2_x1 | 181 | 181 | +0.0 % [+0.0, +0.0] | 1.0000 | 0.0006 | -0.21 | 0/20 | 15.62 -> 15.67 | 0.893 -> 0.898 | equivalent |
| ee_kill2_x10 | 140 | 132 | -0.6 % [-8.2, +0.0] | 0.0068 | 0.4057 | -0.13 | 0/20 | 2.16 -> 2.23 | 0.895 -> 0.886 | not demonstrated |

## EE: energy vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 183 | 185 | +0.0 % [-0.9, +1.4] | 1.0000 | 0.0031 | -0.03 | 0/20 | 15.57 -> 15.63 | 0.886 -> 0.889 | equivalent |
| ee_kill1_x10 | 63 | 63 | +0.0 % [-1.4, +0.1] | 1.0000 | 0.0000 | +0.00 | 0/20 | 2.91 -> 2.82 | 0.645 -> 0.661 | equivalent |
| ee_kill2_x1 | 181 | 182 | +0.0 % [+0.0, +0.8] | 0.7734 | 0.0000 | -0.06 | 0/20 | 15.62 -> 15.75 | 0.893 -> 0.895 | equivalent |
| ee_kill2_x10 | 140 | 139 | +0.0 % [-2.2, +0.6] | 1.0000 | 0.0004 | -0.04 | 0/20 | 2.16 -> 2.17 | 0.895 -> 0.905 | equivalent |

## EF: jain vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 377 | 376 | -1.3 % [-4.4, +0.5] | 0.3683 | 0.0172 | +0.00 | 0/20 | 10.70 -> 10.82 | 0.996 -> 0.994 | equivalent |
| ef_ctrl_x10 | 152 | 157 | +3.2 % [+0.9, +5.4] | 0.0020 | 0.0220 | +0.00 | 0/20 | 1.54 -> 1.56 | 0.911 -> 0.923 | equivalent |

## EF: dnh vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 377 | 376 | -1.3 % [-4.4, +0.5] | 0.3683 | 0.0172 | +0.00 | 0/20 | 10.70 -> 10.82 | 0.996 -> 0.994 | equivalent |
| ef_ctrl_x10 | 152 | 157 | +3.2 % [+0.9, +5.4] | 0.0020 | 0.0220 | +0.00 | 0/20 | 1.54 -> 1.56 | 0.911 -> 0.923 | equivalent |

## EF: fixed vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 377 | 379 | +0.2 % [-3.1, +1.8] | 0.9563 | 0.0004 | +0.00 | 0/20 | 10.70 -> 10.76 | 0.996 -> 0.995 | equivalent |
| ef_ctrl_x10 | 152 | 153 | +0.0 % [+0.0, +0.5] | 0.3496 | 0.0000 | +0.00 | 0/20 | 1.54 -> 1.55 | 0.911 -> 0.915 | equivalent |

## EF: energy vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 377 | 405 | +5.4 % [+0.0, +11.5] | 0.0017 | 1.0000 | +0.00 | 0/20 | 10.70 -> 10.70 | 0.996 -> 0.997 | not demonstrated |
| ef_ctrl_x10 | 152 | 201 | +30.5 % [+0.0, +36.1] | 0.0017 | 1.0000 | +0.00 | 0/20 | 1.54 -> 1.54 | 0.911 -> 0.942 | SDN wins |

## EX: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 93 | 90 | -3.7 % [-4.9, -2.9] | 0.0000 | 0.3682 | +0.00 | 0/20 | 2.01 -> 2.29 | 0.820 -> 0.818 | not demonstrated |
| ex_i100_x30 | 32 | 30 | -15.6 % [-30.1, -4.7] | 0.0036 | 0.9893 | -0.28 | 0/20 | 1.49 -> 2.09 | 0.665 -> 0.724 | SDN loses |
| ex_i50_x10 | 95 | 94 | -1.2 % [-2.8, -0.2] | 0.0040 | 0.5958 | -0.00 | 0/20 | 1.94 -> 2.21 | 0.818 -> 0.833 | not demonstrated |
| ex_i50_x30 | 34 | 34 | -1.1 % [-2.0, -0.1] | 0.0040 | 0.1517 | -0.04 | 0/20 | 1.30 -> 1.61 | 0.631 -> 0.681 | not demonstrated |

## EX: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 93 | 90 | -3.7 % [-4.9, -2.9] | 0.0000 | 0.3682 | +0.00 | 0/20 | 2.01 -> 2.29 | 0.820 -> 0.818 | not demonstrated |
| ex_i100_x30 | 32 | 43 | +21.7 % [-5.8, +33.9] | 0.2108 | 0.7955 | -0.04 | 0/20 | 1.49 -> 1.82 | 0.665 -> 0.789 | not demonstrated |
| ex_i50_x10 | 95 | 94 | -1.2 % [-2.8, -0.2] | 0.0095 | 0.5958 | -0.00 | 0/20 | 1.94 -> 2.21 | 0.818 -> 0.833 | not demonstrated |
| ex_i50_x30 | 34 | 42 | +0.1 % [-0.3, +1.6] | 0.3683 | 0.1274 | -0.02 | 0/20 | 1.30 -> 1.49 | 0.631 -> 0.726 | not demonstrated |

## EX: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 93 | 92 | -0.7 % [-2.0, -0.2] | 0.0008 | 0.0000 | +0.00 | 0/20 | 2.01 -> 2.13 | 0.820 -> 0.832 | equivalent |
| ex_i100_x30 | 32 | 43 | +14.6 % [-7.3, +37.3] | 0.2280 | 0.7271 | -0.04 | 0/20 | 1.49 -> 1.83 | 0.665 -> 0.787 | not demonstrated |
| ex_i50_x10 | 95 | 95 | -0.1 % [-0.5, +0.6] | 0.8983 | 0.0000 | +0.00 | 0/20 | 1.94 -> 2.06 | 0.818 -> 0.832 | equivalent |
| ex_i50_x30 | 34 | 35 | +0.4 % [-0.1, +1.0] | 0.1322 | 0.0000 | +0.00 | 0/20 | 1.30 -> 1.42 | 0.631 -> 0.674 | equivalent |

## EX: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 93 | 132 | +40.7 % [+0.0, +41.9] | 0.0007 | 1.0000 | +0.00 | 0/20 | 2.01 -> 2.02 | 0.820 -> 0.881 | SDN wins |
| ex_i100_x30 | 32 | 47 | +39.6 % [+0.2, +49.8] | 0.0007 | 1.0000 | +0.01 | 0/20 | 1.49 -> 1.51 | 0.665 -> 0.776 | SDN wins |
| ex_i50_x10 | 95 | 135 | +41.5 % [+0.0, +42.7] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.94 -> 1.96 | 0.818 -> 0.880 | SDN wins |
| ex_i50_x30 | 34 | 53 | +46.5 % [+0.0, +53.5] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.30 -> 1.31 | 0.631 -> 0.740 | SDN wins |

## AB: fixedno1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 150 | 148 | -3.3 % [-4.5, -2.2] | 0.0001 | 0.1794 | +0.00 | 0/20 | 1.57 -> 1.70 | 0.913 -> 0.911 | not demonstrated |
| ab_ea_i100_x30 | 60 | 58 | -6.1 % [-7.5, -5.1] | 0.0010 | 1.0000 | -0.00 | 0/20 | 0.91 -> 1.11 | 0.753 -> 0.771 | not demonstrated |
| ab_eb_rand25hi_x5 | 201 | 164 | -17.5 % [-28.2, -7.7] | 0.0012 | 1.0000 | -0.06 | 0/20 | 2.73 -> 2.95 | 0.957 -> 0.940 | SDN loses |
| ab_ec_r70_x10 | 120 | 119 | -2.1 % [-9.4, +0.9] | 0.0696 | 0.8188 | +0.00 | 0/20 | 1.97 -> 2.11 | 0.904 -> 0.909 | not demonstrated |

## AB: fixedno2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 150 | 150 | -0.3 % [-0.7, +0.0] | 0.1707 | 0.0000 | +0.00 | 0/20 | 1.57 -> 1.63 | 0.913 -> 0.916 | equivalent |
| ab_ea_i100_x30 | 60 | 60 | -2.9 % [-4.2, -1.5] | 0.0000 | 0.0021 | +0.00 | 0/20 | 0.91 -> 1.00 | 0.753 -> 0.770 | equivalent |
| ab_eb_rand25hi_x5 | 201 | 201 | -4.7 % [-10.6, +5.3] | 0.7768 | 0.3371 | +0.00 | 0/20 | 2.73 -> 2.82 | 0.957 -> 0.963 | not demonstrated |
| ab_ec_r70_x10 | 120 | 121 | +1.1 % [-2.8, +3.6] | 1.0000 | 0.0266 | -0.01 | 0/20 | 1.97 -> 2.11 | 0.904 -> 0.908 | equivalent |

## AB: fixedno3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 150 | 150 | -0.3 % [-0.7, +0.0] | 0.1707 | 0.0000 | +0.00 | 0/20 | 1.57 -> 1.63 | 0.913 -> 0.916 | equivalent |
| ab_ea_i100_x30 | 60 | 60 | -2.9 % [-4.2, -1.5] | 0.0000 | 0.0021 | +0.00 | 0/20 | 0.91 -> 1.00 | 0.753 -> 0.770 | equivalent |
| ab_eb_rand25hi_x5 | 201 | 196 | -4.7 % [-10.6, +2.2] | 0.5547 | 0.3921 | +0.00 | 0/20 | 2.73 -> 2.82 | 0.957 -> 0.963 | not demonstrated |
| ab_ec_r70_x10 | 120 | 121 | -0.0 % [-2.8, +3.6] | 0.8906 | 0.0328 | +0.00 | 0/20 | 1.97 -> 2.11 | 0.904 -> 0.908 | equivalent |

## AB: fixedno4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 150 | 150 | -0.1 % [-1.1, +0.1] | 0.4363 | 0.0000 | +0.00 | 0/20 | 1.57 -> 1.62 | 0.913 -> 0.916 | equivalent |
| ab_ea_i100_x30 | 60 | 60 | -2.5 % [-3.2, -1.3] | 0.0157 | 0.0003 | +0.00 | 0/20 | 0.91 -> 1.00 | 0.753 -> 0.773 | equivalent |
| ab_eb_rand25hi_x5 | 201 | 200 | -3.3 % [-11.4, +8.1] | 1.0000 | 0.2262 | +0.00 | 0/20 | 2.73 -> 2.81 | 0.957 -> 0.963 | not demonstrated |
| ab_ec_r70_x10 | 120 | 118 | +0.0 % [-3.4, +5.9] | 1.0000 | 0.0897 | +0.00 | 0/20 | 1.97 -> 2.06 | 0.904 -> 0.908 | not demonstrated |

## AB: fixedno5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 150 | 150 | -0.3 % [-0.7, +0.0] | 0.1707 | 0.0000 | +0.00 | 0/20 | 1.57 -> 1.63 | 0.913 -> 0.916 | equivalent |
| ab_ea_i100_x30 | 60 | 60 | -2.9 % [-4.2, -1.5] | 0.0000 | 0.0021 | +0.00 | 0/20 | 0.91 -> 1.00 | 0.753 -> 0.770 | equivalent |
| ab_eb_rand25hi_x5 | 201 | 196 | -4.7 % [-10.6, +2.2] | 0.5547 | 0.3921 | +0.00 | 0/20 | 2.73 -> 2.82 | 0.957 -> 0.963 | not demonstrated |
| ab_ec_r70_x10 | 120 | 121 | -0.0 % [-2.8, +3.6] | 0.8906 | 0.0328 | +0.00 | 0/20 | 1.97 -> 2.11 | 0.904 -> 0.908 | equivalent |

## AB: fixedno6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 150 | 150 | -0.3 % [-0.7, +0.0] | 0.1707 | 0.0000 | +0.00 | 0/20 | 1.57 -> 1.63 | 0.913 -> 0.916 | equivalent |
| ab_ea_i100_x30 | 60 | 60 | -2.9 % [-4.2, -1.5] | 0.0000 | 0.0021 | +0.00 | 0/20 | 0.91 -> 1.00 | 0.753 -> 0.770 | equivalent |
| ab_eb_rand25hi_x5 | 201 | 196 | -4.7 % [-10.6, +2.2] | 0.5547 | 0.3921 | +0.00 | 0/20 | 2.73 -> 2.82 | 0.957 -> 0.963 | not demonstrated |
| ab_ec_r70_x10 | 120 | 121 | -0.0 % [-2.8, +3.6] | 0.8906 | 0.0328 | +0.00 | 0/20 | 1.97 -> 2.11 | 0.904 -> 0.908 | equivalent |

## AB: dnhp1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 150 | 150 | -0.1 % [-1.1, +0.1] | 0.4363 | 0.0000 | +0.00 | 0/20 | 1.57 -> 1.62 | 0.913 -> 0.916 | equivalent |
| ab_ea_i100_x30 | 60 | 60 | -2.5 % [-3.2, -1.3] | 0.0157 | 0.0003 | +0.00 | 0/20 | 0.91 -> 1.00 | 0.753 -> 0.773 | equivalent |
| ab_eb_rand25hi_x5 | 201 | 203 | -3.3 % [-11.4, +9.3] | 1.0000 | 0.2262 | +0.00 | 0/20 | 2.73 -> 2.81 | 0.957 -> 0.963 | not demonstrated |
| ab_ec_r70_x10 | 120 | 118 | +0.0 % [-5.9, +6.1] | 1.0000 | 0.0897 | +0.00 | 0/20 | 1.97 -> 2.06 | 0.904 -> 0.909 | not demonstrated |

## AB: dnhp2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 150 | 149 | -3.0 % [-5.0, -2.0] | 0.0000 | 0.2108 | +0.00 | 0/20 | 1.57 -> 1.72 | 0.913 -> 0.911 | not demonstrated |
| ab_ea_i100_x30 | 60 | 57 | -6.2 % [-8.3, -4.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.91 -> 1.10 | 0.753 -> 0.774 | not demonstrated |
| ab_eb_rand25hi_x5 | 201 | 171 | -14.6 % [-25.6, -7.5] | 0.0002 | 1.0000 | -0.06 | 0/20 | 2.73 -> 2.94 | 0.957 -> 0.937 | SDN loses |
| ab_ec_r70_x10 | 120 | 117 | +0.3 % [-6.9, +3.0] | 0.6477 | 0.5524 | -0.01 | 0/20 | 1.97 -> 2.12 | 0.904 -> 0.908 | not demonstrated |

## AB: dnhp3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 150 | 149 | -3.5 % [-5.0, -2.6] | 0.0000 | 0.2462 | +0.00 | 0/20 | 1.57 -> 1.72 | 0.913 -> 0.911 | not demonstrated |
| ab_ea_i100_x30 | 60 | 57 | -6.6 % [-9.2, -5.5] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.91 -> 1.10 | 0.753 -> 0.774 | not demonstrated |
| ab_eb_rand25hi_x5 | 201 | 159 | -19.8 % [-25.6, -10.6] | 0.0002 | 1.0000 | -0.07 | 0/20 | 2.73 -> 2.94 | 0.957 -> 0.935 | SDN loses |
| ab_ec_r70_x10 | 120 | 117 | -5.4 % [-10.4, -0.7] | 0.0192 | 1.0000 | +0.00 | 0/20 | 1.97 -> 2.20 | 0.904 -> 0.900 | not demonstrated |

## AB: dnhp4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 150 | 148 | -3.5 % [-4.7, -2.7] | 0.0000 | 0.2108 | +0.00 | 0/20 | 1.57 -> 1.71 | 0.913 -> 0.911 | not demonstrated |
| ab_ea_i100_x30 | 60 | 57 | -6.3 % [-7.5, -5.6] | 0.0010 | 1.0000 | -0.00 | 0/20 | 0.91 -> 1.11 | 0.753 -> 0.774 | not demonstrated |
| ab_eb_rand25hi_x5 | 201 | 161 | -22.5 % [-28.2, -7.7] | 0.0010 | 1.0000 | -0.07 | 0/20 | 2.73 -> 2.95 | 0.957 -> 0.937 | SDN loses |
| ab_ec_r70_x10 | 120 | 113 | -11.3 % [-13.7, -4.9] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.97 -> 2.24 | 0.904 -> 0.882 | SDN loses |

## AB: dnhp5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 150 | 149 | -3.5 % [-5.0, -2.6] | 0.0000 | 0.2462 | +0.00 | 0/20 | 1.57 -> 1.72 | 0.913 -> 0.911 | not demonstrated |
| ab_ea_i100_x30 | 60 | 57 | -6.6 % [-9.2, -5.5] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.91 -> 1.10 | 0.753 -> 0.774 | not demonstrated |
| ab_eb_rand25hi_x5 | 201 | 159 | -19.8 % [-25.6, -10.6] | 0.0002 | 1.0000 | -0.07 | 0/20 | 2.73 -> 2.94 | 0.957 -> 0.935 | SDN loses |
| ab_ec_r70_x10 | 120 | 117 | -5.4 % [-10.4, -0.7] | 0.0192 | 1.0000 | +0.00 | 0/20 | 1.97 -> 2.20 | 0.904 -> 0.900 | not demonstrated |

## AB: dnhp6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 150 | 149 | -3.5 % [-5.0, -2.6] | 0.0000 | 0.2462 | +0.00 | 0/20 | 1.57 -> 1.72 | 0.913 -> 0.911 | not demonstrated |
| ab_ea_i100_x30 | 60 | 57 | -6.6 % [-9.2, -5.5] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.91 -> 1.10 | 0.753 -> 0.774 | not demonstrated |
| ab_eb_rand25hi_x5 | 201 | 159 | -19.8 % [-25.6, -10.6] | 0.0002 | 1.0000 | -0.07 | 0/20 | 2.73 -> 2.94 | 0.957 -> 0.935 | SDN loses |
| ab_ec_r70_x10 | 120 | 117 | -5.4 % [-10.4, -0.7] | 0.0192 | 1.0000 | +0.00 | 0/20 | 1.97 -> 2.20 | 0.904 -> 0.900 | not demonstrated |

## AB: energyraw vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 150 | 198 | +30.9 % [+0.0, +33.5] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.57 -> 1.57 | 0.913 -> 0.943 | SDN wins |
| ab_ea_i100_x30 | 60 | 87 | +41.7 % [+0.0, +45.6] | 0.0010 | 1.0000 | +0.00 | 0/20 | 0.91 -> 0.92 | 0.753 -> 0.831 | SDN wins |
| ab_eb_rand25hi_x5 | 201 | 242 | +17.3 % [+7.9, +25.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.73 -> 2.76 | 0.957 -> 0.968 | SDN wins |
| ab_ec_r70_x10 | 120 | 152 | +25.1 % [+17.2, +30.0] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.97 -> 2.00 | 0.904 -> 0.929 | SDN wins |

