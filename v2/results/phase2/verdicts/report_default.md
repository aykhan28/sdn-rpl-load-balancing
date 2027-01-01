# Phase 2 energy: arm vs base (parameters `default`)

Lifetime to the first client battery; seed-paired; Holm within group and arm. Rule: docs/PHASE2_PLAN.md.

## EA: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 502 | 456 | -9.0 % [-12.2, -5.2] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.33 -> 7.84 | 0.991 -> 0.983 | not demonstrated |
| ea_i100_x5 | 271 | 260 | -4.4 % [-5.1, -2.7] | 0.0003 | 1.0000 | +0.00 | 0/20 | 1.89 -> 2.04 | 0.931 -> 0.920 | not demonstrated |
| ea_i100_x10 | 170 | 168 | -4.0 % [-5.6, -2.9] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.20 -> 1.35 | 0.861 -> 0.862 | not demonstrated |
| ea_i100_x20 | 94 | 90 | -4.4 % [-5.7, -3.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.87 -> 1.04 | 0.748 -> 0.769 | not demonstrated |
| ea_i100_x30 | 63 | 59 | -6.9 % [-9.7, -5.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.79 -> 0.98 | 0.695 -> 0.727 | not demonstrated |
| ea_i75_x1 | 493 | 466 | -8.3 % [-10.3, -3.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.31 -> 7.75 | 0.990 -> 0.981 | not demonstrated |
| ea_i75_x5 | 268 | 263 | -2.9 % [-5.2, -1.8] | 0.0041 | 0.6269 | +0.00 | 0/20 | 1.87 -> 2.03 | 0.931 -> 0.926 | not demonstrated |
| ea_i75_x10 | 173 | 171 | -2.4 % [-3.6, -0.9] | 0.0013 | 0.0064 | +0.00 | 0/20 | 1.18 -> 1.28 | 0.861 -> 0.864 | equivalent |
| ea_i75_x20 | 96 | 93 | -3.7 % [-4.3, -2.2] | 0.0000 | 0.3823 | +0.00 | 0/20 | 0.84 -> 1.00 | 0.742 -> 0.768 | not demonstrated |
| ea_i75_x30 | 66 | 65 | -2.9 % [-4.5, -1.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.75 -> 0.91 | 0.686 -> 0.719 | not demonstrated |
| ea_i50_x1 | 499 | 462 | -6.4 % [-10.5, -4.0] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.30 -> 7.70 | 0.990 -> 0.982 | not demonstrated |
| ea_i50_x5 | 270 | 259 | -4.0 % [-5.6, -3.0] | 0.0008 | 1.0000 | +0.00 | 0/20 | 1.86 -> 2.02 | 0.931 -> 0.916 | not demonstrated |
| ea_i50_x10 | 171 | 170 | -1.7 % [-2.2, +0.2] | 0.0306 | 0.0064 | +0.00 | 0/20 | 1.17 -> 1.30 | 0.852 -> 0.863 | equivalent |
| ea_i50_x20 | 97 | 96 | -1.3 % [-2.0, -0.9] | 0.0041 | 0.0785 | +0.00 | 0/20 | 0.84 -> 0.97 | 0.742 -> 0.773 | not demonstrated |
| ea_i50_x30 | 67 | 67 | -0.7 % [-1.5, +0.2] | 0.0583 | 1.0000 | +0.00 | 0/20 | 0.73 -> 0.86 | 0.682 -> 0.712 | not demonstrated |

## EA: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 502 | 456 | -9.0 % [-12.2, -5.2] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.33 -> 7.84 | 0.991 -> 0.983 | not demonstrated |
| ea_i100_x5 | 271 | 260 | -4.4 % [-5.1, -2.7] | 0.0003 | 1.0000 | +0.00 | 0/20 | 1.89 -> 2.04 | 0.931 -> 0.920 | not demonstrated |
| ea_i100_x10 | 170 | 168 | -4.0 % [-5.6, -2.9] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.20 -> 1.35 | 0.861 -> 0.862 | not demonstrated |
| ea_i100_x20 | 94 | 90 | -4.8 % [-5.8, -3.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.87 -> 1.04 | 0.748 -> 0.769 | not demonstrated |
| ea_i100_x30 | 63 | 59 | -6.9 % [-9.7, -5.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.79 -> 0.98 | 0.695 -> 0.727 | not demonstrated |
| ea_i75_x1 | 493 | 466 | -8.3 % [-10.3, -3.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.31 -> 7.75 | 0.990 -> 0.981 | not demonstrated |
| ea_i75_x5 | 268 | 263 | -2.9 % [-5.2, -1.8] | 0.0041 | 0.6269 | +0.00 | 0/20 | 1.87 -> 2.03 | 0.931 -> 0.926 | not demonstrated |
| ea_i75_x10 | 173 | 171 | -2.4 % [-3.6, -0.9] | 0.0013 | 0.0064 | +0.00 | 0/20 | 1.18 -> 1.28 | 0.861 -> 0.864 | equivalent |
| ea_i75_x20 | 96 | 93 | -3.7 % [-4.3, -2.2] | 0.0000 | 0.3823 | +0.00 | 0/20 | 0.84 -> 1.00 | 0.742 -> 0.768 | not demonstrated |
| ea_i75_x30 | 66 | 65 | -2.9 % [-4.5, -1.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.75 -> 0.91 | 0.686 -> 0.719 | not demonstrated |
| ea_i50_x1 | 499 | 464 | -6.4 % [-9.5, -4.0] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.30 -> 7.70 | 0.990 -> 0.982 | not demonstrated |
| ea_i50_x5 | 270 | 259 | -4.2 % [-5.8, -3.0] | 0.0008 | 1.0000 | +0.00 | 0/20 | 1.86 -> 2.03 | 0.931 -> 0.916 | not demonstrated |
| ea_i50_x10 | 171 | 170 | -1.7 % [-2.2, +0.2] | 0.0306 | 0.0064 | +0.00 | 0/20 | 1.17 -> 1.30 | 0.852 -> 0.863 | equivalent |
| ea_i50_x20 | 97 | 96 | -1.3 % [-2.0, -0.9] | 0.0041 | 0.0785 | +0.00 | 0/20 | 0.84 -> 0.97 | 0.742 -> 0.773 | not demonstrated |
| ea_i50_x30 | 67 | 67 | -0.7 % [-1.5, +0.2] | 0.0583 | 1.0000 | +0.00 | 0/20 | 0.73 -> 0.86 | 0.682 -> 0.712 | not demonstrated |

## EA: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 502 | 485 | -5.8 % [-8.1, -2.0] | 0.0023 | 0.6892 | +0.00 | 0/20 | 7.33 -> 7.61 | 0.991 -> 0.985 | not demonstrated |
| ea_i100_x5 | 271 | 269 | -0.3 % [-1.5, +0.3] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.89 -> 1.97 | 0.931 -> 0.931 | equivalent |
| ea_i100_x10 | 170 | 169 | -0.3 % [-0.8, +0.0] | 0.4468 | 0.0000 | +0.00 | 0/20 | 1.20 -> 1.26 | 0.861 -> 0.867 | equivalent |
| ea_i100_x20 | 94 | 92 | -1.7 % [-2.5, -0.5] | 0.0028 | 0.0000 | +0.00 | 0/20 | 0.87 -> 0.95 | 0.748 -> 0.762 | equivalent |
| ea_i100_x30 | 63 | 62 | -3.1 % [-4.4, -1.6] | 0.0001 | 0.0047 | +0.00 | 0/20 | 0.79 -> 0.88 | 0.695 -> 0.721 | equivalent |
| ea_i75_x1 | 493 | 485 | -3.4 % [-5.7, -1.5] | 0.0031 | 0.1893 | +0.00 | 0/20 | 7.31 -> 7.62 | 0.990 -> 0.985 | not demonstrated |
| ea_i75_x5 | 268 | 267 | -0.6 % [-1.5, +0.2] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.87 -> 1.97 | 0.931 -> 0.931 | equivalent |
| ea_i75_x10 | 173 | 172 | -0.2 % [-1.3, +0.3] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.18 -> 1.25 | 0.861 -> 0.872 | equivalent |
| ea_i75_x20 | 96 | 96 | -0.5 % [-0.8, -0.0] | 0.0658 | 0.0000 | +0.00 | 0/20 | 0.84 -> 0.91 | 0.742 -> 0.764 | equivalent |
| ea_i75_x30 | 66 | 65 | -1.1 % [-1.6, -0.4] | 0.0616 | 0.0017 | +0.00 | 0/20 | 0.75 -> 0.82 | 0.686 -> 0.717 | equivalent |
| ea_i50_x1 | 499 | 495 | -1.7 % [-3.1, +0.2] | 0.2899 | 0.0020 | +0.00 | 0/20 | 7.30 -> 7.58 | 0.990 -> 0.986 | equivalent |
| ea_i50_x5 | 270 | 271 | -0.1 % [-0.9, +0.5] | 1.0000 | 0.0001 | +0.00 | 0/20 | 1.86 -> 1.95 | 0.931 -> 0.931 | equivalent |
| ea_i50_x10 | 171 | 172 | +0.8 % [-0.1, +1.0] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.17 -> 1.23 | 0.852 -> 0.862 | equivalent |
| ea_i50_x20 | 97 | 97 | +0.1 % [-0.3, +0.3] | 1.0000 | 0.0000 | +0.00 | 0/20 | 0.84 -> 0.88 | 0.742 -> 0.762 | equivalent |
| ea_i50_x30 | 67 | 67 | +0.4 % [-0.0, +0.8] | 0.2069 | 0.0000 | +0.00 | 0/20 | 0.73 -> 0.79 | 0.682 -> 0.719 | equivalent |

## EA: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 502 | 539 | +6.3 % [+3.0, +8.6] | 0.0007 | 1.0000 | +0.00 | 0/20 | 7.33 -> 7.45 | 0.991 -> 0.991 | not demonstrated |
| ea_i100_x5 | 271 | 341 | +25.8 % [+22.5, +29.1] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.89 -> 1.91 | 0.931 -> 0.954 | SDN wins |
| ea_i100_x10 | 170 | 234 | +36.0 % [+0.0, +39.0] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.20 -> 1.20 | 0.861 -> 0.906 | SDN wins |
| ea_i100_x20 | 94 | 137 | +45.4 % [+40.9, +47.0] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.87 -> 0.88 | 0.748 -> 0.830 | SDN wins |
| ea_i100_x30 | 63 | 93 | +44.8 % [+0.0, +46.1] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.79 -> 0.79 | 0.695 -> 0.786 | SDN wins |
| ea_i75_x1 | 493 | 540 | +8.3 % [+1.8, +9.8] | 0.0007 | 1.0000 | +0.00 | 0/20 | 7.31 -> 7.37 | 0.990 -> 0.991 | not demonstrated |
| ea_i75_x5 | 268 | 345 | +27.8 % [+26.1, +29.7] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.87 -> 1.90 | 0.931 -> 0.955 | SDN wins |
| ea_i75_x10 | 173 | 237 | +31.8 % [+0.0, +37.5] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.18 -> 1.19 | 0.861 -> 0.903 | SDN wins |
| ea_i75_x20 | 96 | 140 | +43.3 % [+42.1, +45.1] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.84 -> 0.85 | 0.742 -> 0.827 | SDN wins |
| ea_i75_x30 | 66 | 96 | +44.2 % [+0.0, +47.4] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.75 -> 0.76 | 0.686 -> 0.777 | SDN wins |
| ea_i50_x1 | 499 | 538 | +7.1 % [+3.0, +8.1] | 0.0007 | 1.0000 | +0.00 | 0/20 | 7.30 -> 7.34 | 0.990 -> 0.990 | not demonstrated |
| ea_i50_x5 | 270 | 347 | +28.1 % [+23.3, +29.2] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.86 -> 1.89 | 0.931 -> 0.956 | SDN wins |
| ea_i50_x10 | 171 | 238 | +35.1 % [+0.0, +39.8] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.17 -> 1.17 | 0.852 -> 0.904 | SDN wins |
| ea_i50_x20 | 97 | 143 | +46.3 % [+44.7, +48.1] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.84 -> 0.84 | 0.742 -> 0.827 | SDN wins |
| ea_i50_x30 | 67 | 100 | +48.2 % [+0.0, +49.8] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.73 -> 0.73 | 0.682 -> 0.776 | SDN wins |

## EB: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 291 | 290 | +0.0 % [-2.7, +7.1] | 1.0000 | 0.9210 | -0.04 | 0/20 | 4.67 -> 4.99 | 0.939 -> 0.939 | not demonstrated |
| eb_grid25_x5 | 165 | 175 | +0.4 % [-2.1, +7.3] | 1.0000 | 1.0000 | -0.03 | 0/20 | 2.52 -> 2.72 | 0.857 -> 0.870 | not demonstrated |
| eb_grid25_x10 | 95 | 97 | +0.0 % [-7.2, +11.4] | 1.0000 | 1.0000 | -0.21 | 0/20 | 1.95 -> 2.10 | 0.795 -> 0.811 | not demonstrated |
| eb_rand25lo_x2 | 430 | 333 | -18.3 % [-23.6, -10.9] | 0.0038 | 1.0000 | -0.11 | 0/20 | 3.94 -> 4.43 | 0.989 -> 0.961 | SDN loses |
| eb_rand25lo_x5 | 330 | 201 | -27.1 % [-39.3, -23.7] | 0.0007 | 1.0000 | -0.05 | 0/20 | 1.85 -> 2.16 | 0.966 -> 0.895 | SDN loses |
| eb_rand25lo_x10 | 216 | 150 | -23.3 % [-33.5, -8.4] | 0.0057 | 1.0000 | -0.04 | 0/20 | 1.22 -> 1.38 | 0.921 -> 0.873 | SDN loses |
| eb_rand25hi_x2 | 373 | 319 | -12.5 % [-21.1, -0.5] | 0.0373 | 1.0000 | -0.08 | 0/20 | 4.08 -> 4.44 | 0.974 -> 0.955 | SDN loses |
| eb_rand25hi_x5 | 237 | 181 | -22.9 % [-28.7, -12.5] | 0.0008 | 1.0000 | -0.07 | 0/20 | 2.02 -> 2.25 | 0.925 -> 0.894 | SDN loses |
| eb_rand25hi_x10 | 151 | 113 | -27.0 % [-30.9, -21.9] | 0.0001 | 1.0000 | -0.05 | 0/20 | 1.40 -> 1.62 | 0.880 -> 0.807 | SDN loses |
| eb_rand50hi_x2 | 218 | 207 | -10.4 % [-15.2, -1.5] | 0.0566 | 1.0000 | -0.14 | 0/20 | 4.74 -> 5.12 | 0.920 -> 0.907 | not demonstrated |
| eb_rand50hi_x5 | 104 | 104 | -10.0 % [-22.1, +0.0] | 0.0697 | 1.0000 | -0.10 | 0/20 | 2.70 -> 2.92 | 0.788 -> 0.774 | not demonstrated |
| eb_rand50hi_x10 | 53 | 48 | -3.9 % [-11.1, +0.0] | 0.0671 | 1.0000 | -0.16 | 1/20 | 2.43 -> 2.59 | 0.707 -> 0.703 | not demonstrated |

## EB: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 291 | 290 | +0.0 % [-2.7, +7.1] | 1.0000 | 0.9210 | -0.04 | 0/20 | 4.67 -> 4.99 | 0.939 -> 0.939 | not demonstrated |
| eb_grid25_x5 | 165 | 175 | +0.4 % [-2.1, +7.3] | 1.0000 | 1.0000 | -0.03 | 0/20 | 2.52 -> 2.72 | 0.857 -> 0.870 | not demonstrated |
| eb_grid25_x10 | 95 | 97 | +0.0 % [-7.2, +11.4] | 1.0000 | 1.0000 | -0.21 | 0/20 | 1.95 -> 2.10 | 0.795 -> 0.811 | not demonstrated |
| eb_rand25lo_x2 | 430 | 333 | -18.3 % [-23.6, -10.9] | 0.0038 | 1.0000 | -0.11 | 0/20 | 3.94 -> 4.43 | 0.989 -> 0.961 | SDN loses |
| eb_rand25lo_x5 | 330 | 201 | -27.1 % [-39.3, -23.7] | 0.0007 | 1.0000 | -0.05 | 0/20 | 1.85 -> 2.16 | 0.966 -> 0.895 | SDN loses |
| eb_rand25lo_x10 | 216 | 150 | -23.3 % [-33.5, -8.4] | 0.0057 | 1.0000 | -0.04 | 0/20 | 1.22 -> 1.38 | 0.921 -> 0.873 | SDN loses |
| eb_rand25hi_x2 | 373 | 319 | -12.5 % [-21.1, -0.5] | 0.0373 | 1.0000 | -0.08 | 0/20 | 4.08 -> 4.44 | 0.974 -> 0.955 | SDN loses |
| eb_rand25hi_x5 | 237 | 181 | -22.9 % [-28.7, -12.5] | 0.0008 | 1.0000 | -0.07 | 0/20 | 2.02 -> 2.25 | 0.925 -> 0.894 | SDN loses |
| eb_rand25hi_x10 | 151 | 113 | -27.0 % [-30.9, -21.9] | 0.0001 | 1.0000 | -0.05 | 0/20 | 1.40 -> 1.62 | 0.880 -> 0.807 | SDN loses |
| eb_rand50hi_x2 | 218 | 207 | -10.4 % [-15.2, -1.5] | 0.0472 | 1.0000 | -0.14 | 0/20 | 4.74 -> 5.12 | 0.920 -> 0.907 | SDN loses |
| eb_rand50hi_x5 | 104 | 104 | -10.0 % [-22.1, +0.0] | 0.0697 | 1.0000 | -0.10 | 0/20 | 2.70 -> 2.92 | 0.788 -> 0.774 | not demonstrated |
| eb_rand50hi_x10 | 53 | 48 | -4.3 % [-17.4, +0.0] | 0.0403 | 1.0000 | -0.13 | 1/20 | 2.43 -> 2.59 | 0.707 -> 0.707 | not demonstrated |

## EB: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 291 | 315 | +8.0 % [+0.5, +14.8] | 0.0038 | 1.0000 | +0.00 | 0/20 | 4.67 -> 4.80 | 0.939 -> 0.951 | not demonstrated |
| eb_grid25_x5 | 165 | 190 | +14.0 % [+3.7, +22.7] | 0.0037 | 1.0000 | +0.00 | 0/20 | 2.52 -> 2.56 | 0.857 -> 0.877 | SDN wins |
| eb_grid25_x10 | 95 | 107 | +10.3 % [+4.3, +16.4] | 0.0013 | 1.0000 | +0.00 | 0/20 | 1.95 -> 1.92 | 0.795 -> 0.809 | SDN wins |
| eb_rand25lo_x2 | 430 | 424 | +0.0 % [-5.0, +0.7] | 0.7964 | 0.5955 | +0.00 | 0/20 | 3.94 -> 4.04 | 0.989 -> 0.986 | not demonstrated |
| eb_rand25lo_x5 | 330 | 326 | +0.0 % [-0.4, +0.0] | 0.9013 | 0.2767 | +0.00 | 0/20 | 1.85 -> 1.88 | 0.966 -> 0.963 | not demonstrated |
| eb_rand25lo_x10 | 216 | 197 | -1.4 % [-4.4, +0.0] | 0.5232 | 0.2846 | +0.00 | 0/20 | 1.22 -> 1.23 | 0.921 -> 0.914 | not demonstrated |
| eb_rand25hi_x2 | 373 | 347 | -4.3 % [-9.5, +3.7] | 0.9013 | 1.0000 | -0.08 | 0/20 | 4.08 -> 4.35 | 0.974 -> 0.970 | not demonstrated |
| eb_rand25hi_x5 | 237 | 231 | -5.4 % [-12.1, +2.7] | 0.9013 | 1.0000 | +0.00 | 0/20 | 2.02 -> 2.10 | 0.925 -> 0.935 | not demonstrated |
| eb_rand25hi_x10 | 151 | 147 | -3.3 % [-11.9, +2.0] | 0.7964 | 1.0000 | +0.00 | 0/20 | 1.40 -> 1.43 | 0.880 -> 0.869 | not demonstrated |
| eb_rand50hi_x2 | 218 | 228 | +0.7 % [-0.4, +6.2] | 0.9013 | 0.9728 | -0.03 | 0/20 | 4.74 -> 4.87 | 0.920 -> 0.922 | not demonstrated |
| eb_rand50hi_x5 | 104 | 111 | +3.6 % [+0.0, +13.2] | 0.5232 | 1.0000 | -0.01 | 0/20 | 2.70 -> 2.71 | 0.788 -> 0.799 | not demonstrated |
| eb_rand50hi_x10 | 53 | 53 | +0.0 % [+0.0, +3.6] | 0.3516 | 1.0000 | +0.00 | 1/20 | 2.43 -> 2.49 | 0.707 -> 0.707 | not demonstrated |

## EB: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 291 | 324 | +16.0 % [+3.8, +21.0] | 0.0003 | 1.0000 | +0.00 | 0/20 | 4.67 -> 5.00 | 0.939 -> 0.950 | SDN wins |
| eb_grid25_x5 | 165 | 201 | +21.1 % [+15.0, +33.4] | 0.0000 | 1.0000 | -0.02 | 0/20 | 2.52 -> 2.64 | 0.857 -> 0.892 | SDN wins |
| eb_grid25_x10 | 95 | 119 | +22.6 % [+16.7, +33.1] | 0.0000 | 1.0000 | -0.09 | 0/20 | 1.95 -> 2.09 | 0.795 -> 0.834 | SDN wins |
| eb_rand25lo_x2 | 430 | 459 | +4.4 % [+0.0, +7.4] | 0.0037 | 1.0000 | +0.00 | 0/20 | 3.94 -> 4.00 | 0.989 -> 0.989 | not demonstrated |
| eb_rand25lo_x5 | 330 | 336 | +0.0 % [+0.0, +10.5] | 0.0186 | 1.0000 | +0.00 | 0/20 | 1.85 -> 1.89 | 0.966 -> 0.966 | not demonstrated |
| eb_rand25lo_x10 | 216 | 220 | +0.0 % [+0.0, +15.2] | 0.0186 | 1.0000 | +0.00 | 0/20 | 1.22 -> 1.22 | 0.921 -> 0.921 | not demonstrated |
| eb_rand25hi_x2 | 373 | 417 | +13.1 % [+8.3, +14.4] | 0.0001 | 1.0000 | +0.00 | 0/20 | 4.08 -> 4.20 | 0.974 -> 0.981 | SDN wins |
| eb_rand25hi_x5 | 237 | 288 | +15.4 % [+6.5, +26.4] | 0.0001 | 1.0000 | +0.00 | 0/20 | 2.02 -> 2.06 | 0.925 -> 0.947 | SDN wins |
| eb_rand25hi_x10 | 151 | 187 | +25.5 % [+11.6, +33.2] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.40 -> 1.42 | 0.880 -> 0.904 | SDN wins |
| eb_rand50hi_x2 | 218 | 261 | +15.6 % [+7.2, +23.5] | 0.0000 | 1.0000 | -0.00 | 0/20 | 4.74 -> 4.96 | 0.920 -> 0.929 | SDN wins |
| eb_rand50hi_x5 | 104 | 147 | +20.4 % [+14.7, +37.9] | 0.0000 | 1.0000 | -0.01 | 0/20 | 2.70 -> 2.80 | 0.788 -> 0.843 | SDN wins |
| eb_rand50hi_x10 | 53 | 63 | +21.0 % [+7.5, +28.0] | 0.0010 | 1.0000 | -0.27 | 1/20 | 2.43 -> 2.78 | 0.707 -> 0.759 | SDN wins |

## EB2: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 191 | 167 | -3.5 % [-14.2, +0.0] | 0.2404 | 1.0000 | -0.19 | 0/20 | 5.10 -> 5.44 | 0.868 -> 0.841 | not demonstrated |
| eb2_rand50sp_x5 | 91 | 83 | -4.3 % [-24.5, +0.1] | 0.1938 | 1.0000 | -0.06 | 0/20 | 3.04 -> 3.36 | 0.737 -> 0.699 | not demonstrated |
| eb2_rand50sp_x10 | 38 | 35 | -1.2 % [-9.5, +0.0] | 0.2404 | 1.0000 | -0.25 | 1/20 | 2.96 -> 3.64 | 0.646 -> 0.607 | not demonstrated |
| eb2_rand50dn_x2 | 289 | 257 | -9.2 % [-14.2, -2.7] | 0.0061 | 1.0000 | -0.10 | 0/20 | 4.49 -> 4.96 | 0.962 -> 0.947 | not demonstrated |
| eb2_rand50dn_x5 | 166 | 150 | -8.7 % [-16.6, -0.6] | 0.1938 | 1.0000 | -0.09 | 0/20 | 2.36 -> 2.69 | 0.886 -> 0.873 | not demonstrated |
| eb2_rand50dn_x10 | 93 | 72 | -18.5 % [-27.5, -4.3] | 0.0333 | 1.0000 | -0.15 | 0/20 | 1.82 -> 2.14 | 0.834 -> 0.807 | SDN loses |

## EB2: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 191 | 167 | -3.5 % [-14.2, +0.0] | 0.2404 | 1.0000 | -0.19 | 0/20 | 5.10 -> 5.44 | 0.868 -> 0.841 | not demonstrated |
| eb2_rand50sp_x5 | 91 | 83 | -4.3 % [-24.5, +0.1] | 0.1938 | 1.0000 | -0.06 | 0/20 | 3.04 -> 3.36 | 0.737 -> 0.699 | not demonstrated |
| eb2_rand50sp_x10 | 38 | 36 | -3.1 % [-8.4, +0.0] | 0.2404 | 1.0000 | -0.56 | 1/20 | 2.96 -> 3.56 | 0.646 -> 0.626 | not demonstrated |
| eb2_rand50dn_x2 | 289 | 257 | -9.2 % [-14.2, -2.7] | 0.0061 | 1.0000 | -0.10 | 0/20 | 4.49 -> 4.96 | 0.962 -> 0.947 | not demonstrated |
| eb2_rand50dn_x5 | 166 | 150 | -8.7 % [-16.6, -0.6] | 0.1938 | 1.0000 | -0.09 | 0/20 | 2.36 -> 2.69 | 0.886 -> 0.873 | not demonstrated |
| eb2_rand50dn_x10 | 93 | 72 | -18.5 % [-27.5, -4.3] | 0.0333 | 1.0000 | -0.15 | 0/20 | 1.82 -> 2.14 | 0.834 -> 0.807 | SDN loses |

## EB2: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 191 | 203 | +1.6 % [+0.0, +9.9] | 0.0029 | 1.0000 | +0.00 | 0/20 | 5.10 -> 5.14 | 0.868 -> 0.887 | not demonstrated |
| eb2_rand50sp_x5 | 91 | 101 | +0.4 % [+0.0, +4.6] | 0.6057 | 0.2640 | +0.00 | 0/20 | 3.04 -> 3.03 | 0.737 -> 0.755 | not demonstrated |
| eb2_rand50sp_x10 | 38 | 39 | +0.0 % [+0.0, +1.7] | 1.0000 | 0.1991 | +0.00 | 1/20 | 2.96 -> 2.93 | 0.646 -> 0.628 | not demonstrated |
| eb2_rand50dn_x2 | 289 | 301 | +1.2 % [-7.1, +6.9] | 1.0000 | 0.1991 | +0.00 | 0/20 | 4.49 -> 4.70 | 0.962 -> 0.962 | not demonstrated |
| eb2_rand50dn_x5 | 166 | 177 | +3.4 % [-1.4, +10.1] | 0.2468 | 1.0000 | -0.00 | 0/20 | 2.36 -> 2.40 | 0.886 -> 0.898 | not demonstrated |
| eb2_rand50dn_x10 | 93 | 96 | +0.0 % [-0.9, +7.3] | 0.6489 | 0.5793 | +0.00 | 0/20 | 1.82 -> 1.82 | 0.834 -> 0.838 | not demonstrated |

## EB2: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 191 | 220 | +23.3 % [+10.2, +30.9] | 0.0000 | 1.0000 | -0.03 | 0/20 | 5.10 -> 5.28 | 0.868 -> 0.888 | SDN wins |
| eb2_rand50sp_x5 | 91 | 116 | +26.7 % [+6.9, +35.4] | 0.0000 | 1.0000 | -0.01 | 0/20 | 3.04 -> 3.13 | 0.737 -> 0.771 | SDN wins |
| eb2_rand50sp_x10 | 38 | 42 | +13.0 % [+5.1, +28.2] | 0.0007 | 1.0000 | -0.16 | 1/20 | 2.96 -> 3.19 | 0.646 -> 0.678 | SDN wins |
| eb2_rand50dn_x2 | 289 | 338 | +13.2 % [+9.2, +19.2] | 0.0000 | 1.0000 | +0.00 | 0/20 | 4.49 -> 4.67 | 0.962 -> 0.968 | SDN wins |
| eb2_rand50dn_x5 | 166 | 211 | +25.2 % [+16.9, +41.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.36 -> 2.42 | 0.886 -> 0.919 | SDN wins |
| eb2_rand50dn_x10 | 93 | 117 | +23.4 % [+6.8, +28.4] | 0.0003 | 1.0000 | -0.01 | 0/20 | 1.82 -> 1.90 | 0.834 -> 0.854 | SDN wins |

## EC: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 253 | 240 | -5.1 % [-7.5, -2.4] | 0.0010 | 1.0000 | +0.00 | 0/20 | 2.00 -> 2.17 | 0.931 -> 0.923 | not demonstrated |
| ec_r90_x10 | 154 | 151 | -4.1 % [-5.5, -2.2] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.28 -> 1.44 | 0.850 -> 0.845 | not demonstrated |
| ec_r70_x5 | 214 | 208 | -6.5 % [-12.4, +1.1] | 0.0344 | 1.0000 | +0.00 | 0/20 | 2.38 -> 2.60 | 0.925 -> 0.910 | not demonstrated |
| ec_r70_x10 | 132 | 128 | -6.0 % [-11.3, -0.8] | 0.0344 | 1.0000 | +0.00 | 0/20 | 1.60 -> 1.83 | 0.862 -> 0.861 | not demonstrated |

## EC: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 253 | 240 | -5.0 % [-7.1, -2.4] | 0.0018 | 1.0000 | +0.00 | 0/20 | 2.00 -> 2.17 | 0.931 -> 0.923 | not demonstrated |
| ec_r90_x10 | 154 | 151 | -4.1 % [-5.5, -2.2] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.28 -> 1.44 | 0.850 -> 0.847 | not demonstrated |
| ec_r70_x5 | 214 | 208 | -6.5 % [-12.4, +1.1] | 0.0344 | 1.0000 | +0.00 | 0/20 | 2.38 -> 2.60 | 0.925 -> 0.910 | not demonstrated |
| ec_r70_x10 | 132 | 128 | -6.0 % [-11.3, -0.8] | 0.0344 | 1.0000 | +0.00 | 0/20 | 1.60 -> 1.83 | 0.862 -> 0.861 | not demonstrated |

## EC: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 253 | 253 | +0.4 % [-1.6, +1.2] | 1.0000 | 0.0001 | +0.00 | 0/20 | 2.00 -> 2.12 | 0.931 -> 0.935 | equivalent |
| ec_r90_x10 | 154 | 154 | -0.8 % [-1.8, +0.3] | 0.3820 | 0.0001 | +0.00 | 0/20 | 1.28 -> 1.37 | 0.850 -> 0.856 | equivalent |
| ec_r70_x5 | 214 | 215 | +0.2 % [-2.9, +1.4] | 1.0000 | 0.0032 | +0.00 | 0/20 | 2.38 -> 2.49 | 0.925 -> 0.924 | equivalent |
| ec_r70_x10 | 132 | 133 | -0.0 % [-3.1, +4.0] | 1.0000 | 0.0242 | +0.00 | 0/20 | 1.60 -> 1.74 | 0.862 -> 0.870 | equivalent |

## EC: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 253 | 314 | +22.4 % [+12.7, +25.1] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.00 -> 2.02 | 0.931 -> 0.948 | SDN wins |
| ec_r90_x10 | 154 | 212 | +31.0 % [+11.2, +38.0] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.28 -> 1.29 | 0.850 -> 0.896 | SDN wins |
| ec_r70_x5 | 214 | 257 | +15.1 % [+1.6, +21.4] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.38 -> 2.42 | 0.925 -> 0.940 | SDN wins |
| ec_r70_x10 | 132 | 165 | +21.0 % [+13.8, +25.2] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.60 -> 1.64 | 0.862 -> 0.894 | SDN wins |

## ED: jain vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 241 | 177 | -21.2 % [-27.3, -9.0] | 0.0000 | 1.0000 | -0.02 | 0/20 | 1.11 -> 1.31 | 0.898 -> 0.855 | SDN loses |
| ed_rep_x10 | 244 | 189 | -24.1 % [-38.3, -15.3] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.13 -> 1.45 | 0.926 -> 0.882 | SDN loses |
| ed_once_x20 | 140 | 97 | -13.0 % [-29.5, -6.7] | 0.0000 | 1.0000 | -0.01 | 0/20 | 0.82 -> 1.04 | 0.814 -> 0.756 | SDN loses |
| ed_rep_x20 | 142 | 111 | -21.0 % [-30.8, -9.4] | 0.0000 | 1.0000 | -0.21 | 0/20 | 0.83 -> 1.11 | 0.863 -> 0.829 | SDN loses |

## ED: dnh vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 241 | 177 | -21.2 % [-27.3, -9.0] | 0.0000 | 1.0000 | -0.02 | 0/20 | 1.11 -> 1.31 | 0.898 -> 0.855 | SDN loses |
| ed_rep_x10 | 244 | 189 | -24.1 % [-38.3, -15.3] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.13 -> 1.45 | 0.926 -> 0.882 | SDN loses |
| ed_once_x20 | 140 | 98 | -9.4 % [-28.8, -6.3] | 0.0000 | 1.0000 | -0.01 | 0/20 | 0.82 -> 1.03 | 0.814 -> 0.759 | not demonstrated |
| ed_rep_x20 | 142 | 109 | -21.2 % [-30.8, -9.4] | 0.0000 | 1.0000 | -0.22 | 0/20 | 0.83 -> 1.15 | 0.863 -> 0.831 | SDN loses |

## ED: fixed vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 241 | 243 | -0.8 % [-1.3, +1.7] | 0.8124 | 0.0160 | -0.01 | 0/20 | 1.11 -> 1.21 | 0.898 -> 0.905 | equivalent |
| ed_rep_x10 | 244 | 238 | -2.0 % [-4.5, -0.1] | 0.0286 | 0.0160 | -0.05 | 0/20 | 1.13 -> 1.27 | 0.926 -> 0.932 | equivalent |
| ed_once_x20 | 140 | 137 | -1.6 % [-2.6, -0.7] | 0.0479 | 0.0160 | -0.00 | 0/20 | 0.82 -> 0.91 | 0.814 -> 0.835 | equivalent |
| ed_rep_x20 | 142 | 137 | -2.3 % [-3.7, -0.9] | 0.0286 | 0.0039 | -0.05 | 0/20 | 0.83 -> 0.96 | 0.863 -> 0.884 | equivalent |

## ED: energy vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 241 | 241 | +0.0 % [+0.0, +0.6] | 0.2661 | 0.1448 | +0.00 | 0/20 | 1.11 -> 1.11 | 0.898 -> 0.902 | not demonstrated |
| ed_rep_x10 | 244 | 293 | +19.5 % [+0.0, +22.8] | 0.0015 | 1.0000 | +0.00 | 0/20 | 1.13 -> 1.14 | 0.926 -> 0.949 | SDN wins |
| ed_once_x20 | 140 | 141 | +0.9 % [+0.1, +20.7] | 0.0093 | 1.0000 | +0.00 | 0/20 | 0.82 -> 0.83 | 0.814 -> 0.828 | not demonstrated |
| ed_rep_x20 | 142 | 178 | +26.6 % [+24.0, +35.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.83 -> 0.84 | 0.863 -> 0.909 | SDN wins |

## EE: jain vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 213 | 220 | +0.7 % [-2.2, +4.7] | 0.5547 | 0.1710 | +0.05 | 0/20 | 11.89 -> 11.62 | 0.820 -> 0.828 | not demonstrated |
| ee_kill1_x10 | 67 | 67 | -0.0 % [-1.5, +2.8] | 0.5547 | 0.0003 | +0.11 | 0/20 | 2.55 -> 2.44 | 0.586 -> 0.584 | equivalent |
| ee_kill2_x1 | 210 | 199 | -5.6 % [-18.8, +0.0] | 0.0229 | 1.0000 | -1.88 | 0/20 | 11.91 -> 13.12 | 0.828 -> 0.817 | not demonstrated |
| ee_kill2_x10 | 157 | 103 | -32.8 % [-55.0, -15.6] | 0.0000 | 1.0000 | -5.03 | 0/20 | 1.79 -> 2.45 | 0.853 -> 0.818 | SDN loses |

## EE: dnh vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 213 | 220 | +0.7 % [-2.2, +4.7] | 0.5547 | 0.1710 | +0.05 | 0/20 | 11.89 -> 11.62 | 0.820 -> 0.828 | not demonstrated |
| ee_kill1_x10 | 67 | 67 | -0.0 % [-1.5, +2.8] | 0.5547 | 0.0003 | +0.11 | 0/20 | 2.55 -> 2.44 | 0.586 -> 0.584 | equivalent |
| ee_kill2_x1 | 210 | 199 | -5.6 % [-18.8, +0.0] | 0.0229 | 1.0000 | -1.88 | 0/20 | 11.91 -> 13.12 | 0.828 -> 0.817 | not demonstrated |
| ee_kill2_x10 | 157 | 103 | -32.8 % [-55.0, -15.6] | 0.0000 | 1.0000 | -5.03 | 0/20 | 1.79 -> 2.45 | 0.853 -> 0.818 | SDN loses |

## EE: fixed vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 213 | 216 | +0.0 % [-1.6, +2.8] | 1.0000 | 0.0071 | -0.00 | 0/20 | 11.89 -> 11.56 | 0.820 -> 0.828 | equivalent |
| ee_kill1_x10 | 67 | 66 | +0.0 % [-0.2, +0.0] | 1.0000 | 0.0000 | -0.00 | 0/20 | 2.55 -> 2.51 | 0.586 -> 0.586 | equivalent |
| ee_kill2_x1 | 210 | 210 | +0.0 % [+0.0, +0.0] | 1.0000 | 0.0008 | -0.21 | 0/20 | 11.91 -> 11.94 | 0.828 -> 0.839 | equivalent |
| ee_kill2_x10 | 157 | 147 | -0.7 % [-9.0, +0.0] | 0.0068 | 0.5365 | -0.13 | 0/20 | 1.79 -> 1.85 | 0.853 -> 0.843 | not demonstrated |

## EE: energy vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 213 | 216 | +0.0 % [-1.1, +1.6] | 1.0000 | 0.0095 | -0.03 | 0/20 | 11.89 -> 11.95 | 0.820 -> 0.823 | equivalent |
| ee_kill1_x10 | 67 | 66 | +0.0 % [-1.5, +0.1] | 1.0000 | 0.0000 | +0.00 | 0/20 | 2.55 -> 2.45 | 0.586 -> 0.601 | equivalent |
| ee_kill2_x1 | 210 | 211 | +0.0 % [+0.0, +1.0] | 0.7734 | 0.0001 | -0.06 | 0/20 | 11.91 -> 12.03 | 0.828 -> 0.833 | equivalent |
| ee_kill2_x10 | 157 | 156 | +0.0 % [-2.4, +0.7] | 1.0000 | 0.0008 | -0.04 | 0/20 | 1.79 -> 1.79 | 0.853 -> 0.867 | equivalent |

## EF: jain vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 529 | 526 | -1.9 % [-6.2, +0.7] | 0.3488 | 0.1536 | +0.00 | 0/20 | 7.06 -> 7.17 | 0.990 -> 0.986 | not demonstrated |
| ef_ctrl_x10 | 172 | 178 | +3.7 % [+1.0, +6.4] | 0.0020 | 0.1536 | +0.00 | 0/20 | 1.17 -> 1.19 | 0.856 -> 0.875 | not demonstrated |

## EF: dnh vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 529 | 526 | -1.9 % [-6.2, +0.7] | 0.3488 | 0.1536 | +0.00 | 0/20 | 7.06 -> 7.17 | 0.990 -> 0.986 | not demonstrated |
| ef_ctrl_x10 | 172 | 178 | +3.7 % [+1.0, +6.4] | 0.0020 | 0.1536 | +0.00 | 0/20 | 1.17 -> 1.19 | 0.856 -> 0.875 | not demonstrated |

## EF: fixed vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 529 | 532 | +0.3 % [-4.4, +2.5] | 0.9563 | 0.0077 | +0.00 | 0/20 | 7.06 -> 7.16 | 0.990 -> 0.988 | equivalent |
| ef_ctrl_x10 | 172 | 173 | +0.0 % [+0.0, +0.6] | 0.3496 | 0.0000 | +0.00 | 0/20 | 1.17 -> 1.18 | 0.856 -> 0.863 | equivalent |

## EF: energy vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 529 | 585 | +7.8 % [+0.0, +16.9] | 0.0017 | 1.0000 | +0.00 | 0/20 | 7.06 -> 7.05 | 0.990 -> 0.994 | not demonstrated |
| ef_ctrl_x10 | 172 | 237 | +36.0 % [+0.0, +42.6] | 0.0017 | 1.0000 | +0.00 | 0/20 | 1.17 -> 1.17 | 0.856 -> 0.905 | SDN wins |

## EX: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 100 | 96 | -4.0 % [-5.3, -3.1] | 0.0000 | 0.6786 | +0.00 | 0/20 | 1.64 -> 1.92 | 0.752 -> 0.756 | not demonstrated |
| ex_i100_x30 | 33 | 31 | -16.0 % [-30.9, -4.8] | 0.0036 | 0.9904 | -0.28 | 0/20 | 1.37 -> 1.96 | 0.626 -> 0.698 | SDN loses |
| ex_i50_x10 | 103 | 102 | -1.3 % [-3.0, -0.2] | 0.0040 | 0.6786 | -0.00 | 0/20 | 1.57 -> 1.84 | 0.746 -> 0.773 | not demonstrated |
| ex_i50_x30 | 35 | 35 | -1.2 % [-2.1, -0.1] | 0.0040 | 0.1517 | -0.04 | 0/20 | 1.18 -> 1.48 | 0.583 -> 0.646 | not demonstrated |

## EX: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 100 | 96 | -4.0 % [-5.3, -3.1] | 0.0000 | 0.6786 | +0.00 | 0/20 | 1.64 -> 1.92 | 0.752 -> 0.756 | not demonstrated |
| ex_i100_x30 | 33 | 44 | +22.5 % [-6.0, +35.0] | 0.2108 | 0.7955 | -0.04 | 0/20 | 1.37 -> 1.70 | 0.626 -> 0.765 | not demonstrated |
| ex_i50_x10 | 103 | 102 | -1.3 % [-3.0, -0.2] | 0.0095 | 0.6786 | -0.00 | 0/20 | 1.57 -> 1.84 | 0.746 -> 0.773 | not demonstrated |
| ex_i50_x30 | 35 | 43 | +0.1 % [-0.3, +1.6] | 0.3683 | 0.1392 | -0.02 | 0/20 | 1.18 -> 1.36 | 0.583 -> 0.692 | not demonstrated |

## EX: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 100 | 99 | -0.7 % [-2.2, -0.2] | 0.0008 | 0.0000 | +0.00 | 0/20 | 1.64 -> 1.76 | 0.752 -> 0.771 | equivalent |
| ex_i100_x30 | 33 | 44 | +15.0 % [-7.6, +38.6] | 0.2108 | 0.7510 | -0.04 | 0/20 | 1.37 -> 1.71 | 0.626 -> 0.763 | not demonstrated |
| ex_i50_x10 | 103 | 102 | -0.1 % [-0.5, +0.7] | 0.8695 | 0.0000 | +0.00 | 0/20 | 1.57 -> 1.69 | 0.746 -> 0.769 | equivalent |
| ex_i50_x30 | 35 | 35 | +0.4 % [-0.1, +1.0] | 0.1453 | 0.0000 | +0.00 | 0/20 | 1.18 -> 1.30 | 0.583 -> 0.634 | equivalent |

## EX: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 100 | 147 | +45.2 % [+0.0, +46.5] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.64 -> 1.65 | 0.752 -> 0.832 | SDN wins |
| ex_i100_x30 | 33 | 48 | +41.0 % [+0.2, +51.7] | 0.0007 | 1.0000 | +0.01 | 0/20 | 1.37 -> 1.38 | 0.626 -> 0.745 | SDN wins |
| ex_i50_x10 | 103 | 150 | +46.2 % [+0.0, +47.6] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.57 -> 1.59 | 0.746 -> 0.829 | SDN wins |
| ex_i50_x30 | 35 | 55 | +48.3 % [+0.0, +55.7] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.18 -> 1.18 | 0.583 -> 0.700 | SDN wins |

## AB: fixedno1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 170 | 167 | -3.8 % [-5.1, -2.6] | 0.0001 | 0.5547 | +0.00 | 0/20 | 1.20 -> 1.33 | 0.861 -> 0.862 | not demonstrated |
| ab_ea_i100_x30 | 63 | 60 | -6.4 % [-8.0, -5.4] | 0.0010 | 1.0000 | -0.00 | 0/20 | 0.79 -> 0.99 | 0.695 -> 0.726 | not demonstrated |
| ab_eb_rand25hi_x5 | 237 | 188 | -19.9 % [-31.9, -9.1] | 0.0014 | 1.0000 | -0.06 | 0/20 | 2.02 -> 2.27 | 0.925 -> 0.901 | SDN loses |
| ab_ec_r70_x10 | 132 | 131 | -2.3 % [-10.2, +0.9] | 0.0696 | 1.0000 | +0.00 | 0/20 | 1.60 -> 1.74 | 0.862 -> 0.871 | not demonstrated |

## AB: fixedno2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 170 | 169 | -0.3 % [-0.8, +0.0] | 0.1915 | 0.0000 | +0.00 | 0/20 | 1.20 -> 1.26 | 0.861 -> 0.867 | equivalent |
| ab_ea_i100_x30 | 63 | 62 | -3.1 % [-4.4, -1.6] | 0.0000 | 0.0047 | +0.00 | 0/20 | 0.79 -> 0.88 | 0.695 -> 0.721 | equivalent |
| ab_eb_rand25hi_x5 | 237 | 237 | -5.4 % [-12.1, +6.4] | 0.7768 | 0.3921 | +0.00 | 0/20 | 2.02 -> 2.10 | 0.925 -> 0.935 | not demonstrated |
| ab_ec_r70_x10 | 132 | 134 | +1.2 % [-3.1, +4.0] | 1.0000 | 0.0400 | -0.01 | 0/20 | 1.60 -> 1.74 | 0.862 -> 0.870 | equivalent |

## AB: fixedno3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 170 | 169 | -0.3 % [-0.8, +0.0] | 0.1915 | 0.0000 | +0.00 | 0/20 | 1.20 -> 1.26 | 0.861 -> 0.867 | equivalent |
| ab_ea_i100_x30 | 63 | 62 | -3.1 % [-4.4, -1.6] | 0.0000 | 0.0047 | +0.00 | 0/20 | 0.79 -> 0.88 | 0.695 -> 0.721 | equivalent |
| ab_eb_rand25hi_x5 | 237 | 231 | -5.4 % [-12.1, +2.7] | 0.5547 | 0.4782 | +0.00 | 0/20 | 2.02 -> 2.10 | 0.925 -> 0.935 | not demonstrated |
| ab_ec_r70_x10 | 132 | 133 | -0.0 % [-3.1, +4.0] | 0.8906 | 0.0484 | +0.00 | 0/20 | 1.60 -> 1.74 | 0.862 -> 0.870 | equivalent |

## AB: fixedno4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 170 | 169 | -0.1 % [-1.2, +0.1] | 0.4363 | 0.0000 | +0.00 | 0/20 | 1.20 -> 1.25 | 0.861 -> 0.866 | equivalent |
| ab_ea_i100_x30 | 63 | 63 | -2.6 % [-3.3, -1.4] | 0.0157 | 0.0005 | +0.00 | 0/20 | 0.79 -> 0.88 | 0.695 -> 0.724 | equivalent |
| ab_eb_rand25hi_x5 | 237 | 235 | -4.0 % [-12.7, +9.6] | 1.0000 | 0.2490 | +0.00 | 0/20 | 2.02 -> 2.10 | 0.925 -> 0.937 | not demonstrated |
| ab_ec_r70_x10 | 132 | 130 | +0.0 % [-3.7, +6.6] | 1.0000 | 0.1231 | +0.00 | 0/20 | 1.60 -> 1.69 | 0.862 -> 0.869 | not demonstrated |

## AB: fixedno5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 170 | 169 | -0.3 % [-0.8, +0.0] | 0.1915 | 0.0000 | +0.00 | 0/20 | 1.20 -> 1.26 | 0.861 -> 0.867 | equivalent |
| ab_ea_i100_x30 | 63 | 62 | -3.1 % [-4.4, -1.6] | 0.0000 | 0.0047 | +0.00 | 0/20 | 0.79 -> 0.88 | 0.695 -> 0.721 | equivalent |
| ab_eb_rand25hi_x5 | 237 | 231 | -5.4 % [-12.1, +2.7] | 0.5547 | 0.4782 | +0.00 | 0/20 | 2.02 -> 2.10 | 0.925 -> 0.935 | not demonstrated |
| ab_ec_r70_x10 | 132 | 133 | -0.0 % [-3.1, +4.0] | 0.8906 | 0.0484 | +0.00 | 0/20 | 1.60 -> 1.74 | 0.862 -> 0.870 | equivalent |

## AB: fixedno6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 170 | 169 | -0.3 % [-0.8, +0.0] | 0.1915 | 0.0000 | +0.00 | 0/20 | 1.20 -> 1.26 | 0.861 -> 0.867 | equivalent |
| ab_ea_i100_x30 | 63 | 62 | -3.1 % [-4.4, -1.6] | 0.0000 | 0.0047 | +0.00 | 0/20 | 0.79 -> 0.88 | 0.695 -> 0.721 | equivalent |
| ab_eb_rand25hi_x5 | 237 | 231 | -5.4 % [-12.1, +2.7] | 0.5547 | 0.4782 | +0.00 | 0/20 | 2.02 -> 2.10 | 0.925 -> 0.935 | not demonstrated |
| ab_ec_r70_x10 | 132 | 133 | -0.0 % [-3.1, +4.0] | 0.8906 | 0.0484 | +0.00 | 0/20 | 1.60 -> 1.74 | 0.862 -> 0.870 | equivalent |

## AB: dnhp1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 170 | 169 | -0.1 % [-1.2, +0.1] | 0.4363 | 0.0000 | +0.00 | 0/20 | 1.20 -> 1.25 | 0.861 -> 0.866 | equivalent |
| ab_ea_i100_x30 | 63 | 63 | -2.6 % [-3.3, -1.4] | 0.0157 | 0.0005 | +0.00 | 0/20 | 0.79 -> 0.88 | 0.695 -> 0.724 | equivalent |
| ab_eb_rand25hi_x5 | 237 | 240 | -4.0 % [-12.7, +11.3] | 1.0000 | 0.2490 | +0.00 | 0/20 | 2.02 -> 2.10 | 0.925 -> 0.936 | not demonstrated |
| ab_ec_r70_x10 | 132 | 130 | +0.0 % [-6.5, +6.8] | 1.0000 | 0.1054 | +0.00 | 0/20 | 1.60 -> 1.69 | 0.862 -> 0.871 | not demonstrated |

## AB: dnhp2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 170 | 168 | -3.5 % [-5.6, -2.3] | 0.0000 | 0.6600 | +0.00 | 0/20 | 1.20 -> 1.35 | 0.861 -> 0.862 | not demonstrated |
| ab_ea_i100_x30 | 63 | 60 | -6.5 % [-8.6, -5.1] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.79 -> 0.98 | 0.695 -> 0.727 | not demonstrated |
| ab_eb_rand25hi_x5 | 237 | 197 | -16.2 % [-28.7, -8.8] | 0.0002 | 1.0000 | -0.06 | 0/20 | 2.02 -> 2.24 | 0.925 -> 0.896 | SDN loses |
| ab_ec_r70_x10 | 132 | 128 | +0.4 % [-7.5, +3.3] | 0.6477 | 0.6600 | -0.01 | 0/20 | 1.60 -> 1.75 | 0.862 -> 0.872 | not demonstrated |

## AB: dnhp3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 170 | 168 | -4.0 % [-5.6, -2.9] | 0.0000 | 0.8609 | +0.00 | 0/20 | 1.20 -> 1.35 | 0.861 -> 0.862 | not demonstrated |
| ab_ea_i100_x30 | 63 | 59 | -6.9 % [-9.7, -5.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.79 -> 0.98 | 0.695 -> 0.727 | not demonstrated |
| ab_eb_rand25hi_x5 | 237 | 181 | -22.9 % [-28.7, -12.5] | 0.0002 | 1.0000 | -0.07 | 0/20 | 2.02 -> 2.25 | 0.925 -> 0.894 | SDN loses |
| ab_ec_r70_x10 | 132 | 128 | -6.0 % [-11.3, -0.8] | 0.0172 | 1.0000 | +0.00 | 0/20 | 1.60 -> 1.83 | 0.862 -> 0.861 | not demonstrated |

## AB: dnhp4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 170 | 167 | -4.0 % [-5.3, -3.1] | 0.0000 | 0.7768 | +0.00 | 0/20 | 1.20 -> 1.34 | 0.861 -> 0.862 | not demonstrated |
| ab_ea_i100_x30 | 63 | 59 | -6.7 % [-8.0, -5.9] | 0.0010 | 1.0000 | -0.00 | 0/20 | 0.79 -> 0.99 | 0.695 -> 0.731 | not demonstrated |
| ab_eb_rand25hi_x5 | 237 | 183 | -25.8 % [-31.9, -9.1] | 0.0010 | 1.0000 | -0.07 | 0/20 | 2.02 -> 2.27 | 0.925 -> 0.896 | SDN loses |
| ab_ec_r70_x10 | 132 | 124 | -12.3 % [-15.0, -5.4] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.60 -> 1.87 | 0.862 -> 0.839 | SDN loses |

## AB: dnhp5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 170 | 168 | -4.0 % [-5.6, -2.9] | 0.0000 | 0.8609 | +0.00 | 0/20 | 1.20 -> 1.35 | 0.861 -> 0.862 | not demonstrated |
| ab_ea_i100_x30 | 63 | 59 | -6.9 % [-9.7, -5.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.79 -> 0.98 | 0.695 -> 0.727 | not demonstrated |
| ab_eb_rand25hi_x5 | 237 | 181 | -22.9 % [-28.7, -12.5] | 0.0002 | 1.0000 | -0.07 | 0/20 | 2.02 -> 2.25 | 0.925 -> 0.894 | SDN loses |
| ab_ec_r70_x10 | 132 | 128 | -6.0 % [-11.3, -0.8] | 0.0172 | 1.0000 | +0.00 | 0/20 | 1.60 -> 1.83 | 0.862 -> 0.861 | not demonstrated |

## AB: dnhp6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 170 | 168 | -4.0 % [-5.6, -2.9] | 0.0000 | 0.8609 | +0.00 | 0/20 | 1.20 -> 1.35 | 0.861 -> 0.862 | not demonstrated |
| ab_ea_i100_x30 | 63 | 59 | -6.9 % [-9.7, -5.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.79 -> 0.98 | 0.695 -> 0.727 | not demonstrated |
| ab_eb_rand25hi_x5 | 237 | 181 | -22.9 % [-28.7, -12.5] | 0.0002 | 1.0000 | -0.07 | 0/20 | 2.02 -> 2.25 | 0.925 -> 0.894 | SDN loses |
| ab_ec_r70_x10 | 132 | 128 | -6.0 % [-11.3, -0.8] | 0.0172 | 1.0000 | +0.00 | 0/20 | 1.60 -> 1.83 | 0.862 -> 0.861 | not demonstrated |

## AB: energyraw vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 170 | 234 | +36.3 % [+0.0, +39.4] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.20 -> 1.20 | 0.861 -> 0.906 | SDN wins |
| ab_ea_i100_x30 | 63 | 93 | +44.7 % [+0.0, +48.9] | 0.0010 | 1.0000 | +0.00 | 0/20 | 0.79 -> 0.79 | 0.695 -> 0.786 | SDN wins |
| ab_eb_rand25hi_x5 | 237 | 297 | +20.9 % [+9.7, +31.2] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.02 -> 2.05 | 0.925 -> 0.944 | SDN wins |
| ab_ec_r70_x10 | 132 | 172 | +28.3 % [+19.3, +33.9] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.60 -> 1.63 | 0.862 -> 0.897 | SDN wins |

