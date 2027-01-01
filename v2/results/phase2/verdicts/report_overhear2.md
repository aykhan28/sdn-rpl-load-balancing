# Phase 2 energy: arm vs base (parameters `overhear2`)

Lifetime to the first client battery; seed-paired; Holm within group and arm. Rule: docs/PHASE2_PLAN.md.

## EA: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 500 | 455 | -9.1 % [-12.3, -5.2] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.35 -> 7.87 | 0.991 -> 0.983 | not demonstrated |
| ea_i100_x5 | 269 | 258 | -4.4 % [-5.1, -2.7] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.91 -> 2.06 | 0.932 -> 0.921 | not demonstrated |
| ea_i100_x10 | 168 | 166 | -4.2 % [-5.8, -2.9] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.22 -> 1.38 | 0.864 -> 0.866 | not demonstrated |
| ea_i100_x20 | 93 | 90 | -4.5 % [-5.7, -3.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.89 -> 1.07 | 0.756 -> 0.778 | not demonstrated |
| ea_i100_x30 | 63 | 59 | -6.9 % [-9.7, -5.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.81 -> 1.01 | 0.705 -> 0.738 | not demonstrated |
| ea_i75_x1 | 492 | 465 | -8.3 % [-10.4, -3.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.33 -> 7.78 | 0.990 -> 0.981 | not demonstrated |
| ea_i75_x5 | 267 | 262 | -3.0 % [-5.2, -1.8] | 0.0036 | 0.5797 | +0.00 | 0/20 | 1.89 -> 2.06 | 0.932 -> 0.928 | not demonstrated |
| ea_i75_x10 | 172 | 170 | -2.6 % [-3.6, -0.9] | 0.0016 | 0.0100 | +0.00 | 0/20 | 1.20 -> 1.30 | 0.864 -> 0.868 | equivalent |
| ea_i75_x20 | 95 | 92 | -3.7 % [-4.4, -2.4] | 0.0000 | 0.4175 | +0.00 | 0/20 | 0.86 -> 1.02 | 0.750 -> 0.776 | not demonstrated |
| ea_i75_x30 | 65 | 64 | -2.9 % [-4.5, -1.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.77 -> 0.93 | 0.696 -> 0.729 | not demonstrated |
| ea_i50_x1 | 498 | 461 | -6.4 % [-10.5, -4.1] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.32 -> 7.73 | 0.990 -> 0.982 | not demonstrated |
| ea_i50_x5 | 269 | 258 | -4.2 % [-5.7, -3.1] | 0.0008 | 1.0000 | +0.00 | 0/20 | 1.88 -> 2.05 | 0.932 -> 0.917 | not demonstrated |
| ea_i50_x10 | 170 | 169 | -1.7 % [-2.3, +0.2] | 0.0242 | 0.0064 | +0.00 | 0/20 | 1.19 -> 1.32 | 0.855 -> 0.866 | equivalent |
| ea_i50_x20 | 96 | 95 | -1.5 % [-2.2, -1.0] | 0.0034 | 0.0785 | +0.00 | 0/20 | 0.86 -> 0.99 | 0.749 -> 0.781 | not demonstrated |
| ea_i50_x30 | 66 | 66 | -0.9 % [-2.0, +0.2] | 0.0362 | 1.0000 | +0.00 | 0/20 | 0.75 -> 0.89 | 0.692 -> 0.723 | not demonstrated |

## EA: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 500 | 455 | -9.1 % [-12.3, -5.2] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.35 -> 7.87 | 0.991 -> 0.983 | not demonstrated |
| ea_i100_x5 | 269 | 258 | -4.4 % [-5.1, -2.7] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.91 -> 2.06 | 0.932 -> 0.921 | not demonstrated |
| ea_i100_x10 | 168 | 166 | -4.2 % [-5.8, -2.9] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.22 -> 1.38 | 0.864 -> 0.866 | not demonstrated |
| ea_i100_x20 | 93 | 89 | -4.9 % [-5.8, -3.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.89 -> 1.07 | 0.756 -> 0.778 | not demonstrated |
| ea_i100_x30 | 63 | 59 | -6.9 % [-9.7, -5.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.81 -> 1.01 | 0.705 -> 0.738 | not demonstrated |
| ea_i75_x1 | 492 | 465 | -8.3 % [-10.4, -3.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.33 -> 7.78 | 0.990 -> 0.981 | not demonstrated |
| ea_i75_x5 | 267 | 262 | -3.0 % [-5.2, -1.8] | 0.0036 | 0.5797 | +0.00 | 0/20 | 1.89 -> 2.06 | 0.932 -> 0.928 | not demonstrated |
| ea_i75_x10 | 172 | 170 | -2.6 % [-3.6, -0.9] | 0.0016 | 0.0100 | +0.00 | 0/20 | 1.20 -> 1.30 | 0.864 -> 0.868 | equivalent |
| ea_i75_x20 | 95 | 92 | -3.7 % [-4.4, -2.4] | 0.0000 | 0.4175 | +0.00 | 0/20 | 0.86 -> 1.02 | 0.750 -> 0.776 | not demonstrated |
| ea_i75_x30 | 65 | 64 | -2.9 % [-4.5, -1.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.77 -> 0.93 | 0.696 -> 0.729 | not demonstrated |
| ea_i50_x1 | 498 | 462 | -6.4 % [-9.6, -4.1] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.32 -> 7.73 | 0.990 -> 0.982 | not demonstrated |
| ea_i50_x5 | 269 | 257 | -4.3 % [-6.0, -3.1] | 0.0008 | 1.0000 | +0.00 | 0/20 | 1.88 -> 2.06 | 0.932 -> 0.917 | not demonstrated |
| ea_i50_x10 | 170 | 169 | -1.7 % [-2.3, +0.2] | 0.0242 | 0.0064 | +0.00 | 0/20 | 1.19 -> 1.32 | 0.855 -> 0.866 | equivalent |
| ea_i50_x20 | 96 | 95 | -1.5 % [-2.2, -1.0] | 0.0034 | 0.0785 | +0.00 | 0/20 | 0.86 -> 0.99 | 0.749 -> 0.781 | not demonstrated |
| ea_i50_x30 | 66 | 66 | -0.9 % [-2.0, +0.2] | 0.0362 | 1.0000 | +0.00 | 0/20 | 0.75 -> 0.89 | 0.692 -> 0.723 | not demonstrated |

## EA: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 500 | 484 | -5.8 % [-8.1, -2.0] | 0.0029 | 0.6762 | +0.00 | 0/20 | 7.35 -> 7.63 | 0.991 -> 0.985 | not demonstrated |
| ea_i100_x5 | 269 | 267 | -0.3 % [-1.5, +0.3] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.91 -> 1.99 | 0.932 -> 0.932 | equivalent |
| ea_i100_x10 | 168 | 168 | -0.2 % [-0.8, +0.0] | 0.3134 | 0.0000 | +0.00 | 0/20 | 1.22 -> 1.28 | 0.864 -> 0.871 | equivalent |
| ea_i100_x20 | 93 | 92 | -1.7 % [-2.5, -0.4] | 0.0029 | 0.0000 | +0.00 | 0/20 | 0.89 -> 0.97 | 0.756 -> 0.770 | equivalent |
| ea_i100_x30 | 63 | 62 | -3.1 % [-4.6, -1.6] | 0.0001 | 0.0055 | +0.00 | 0/20 | 0.81 -> 0.90 | 0.705 -> 0.732 | equivalent |
| ea_i75_x1 | 492 | 484 | -3.3 % [-5.7, -1.5] | 0.0031 | 0.1893 | +0.00 | 0/20 | 7.33 -> 7.64 | 0.990 -> 0.985 | not demonstrated |
| ea_i75_x5 | 267 | 265 | -0.6 % [-1.2, +0.1] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.89 -> 2.00 | 0.932 -> 0.932 | equivalent |
| ea_i75_x10 | 172 | 171 | -0.2 % [-1.3, +0.2] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.20 -> 1.28 | 0.864 -> 0.875 | equivalent |
| ea_i75_x20 | 95 | 95 | -0.5 % [-0.8, -0.0] | 0.0658 | 0.0000 | +0.00 | 0/20 | 0.86 -> 0.94 | 0.750 -> 0.773 | equivalent |
| ea_i75_x30 | 65 | 64 | -1.2 % [-1.8, -0.4] | 0.0616 | 0.0017 | +0.00 | 0/20 | 0.77 -> 0.85 | 0.696 -> 0.727 | equivalent |
| ea_i50_x1 | 498 | 494 | -1.7 % [-3.1, +0.2] | 0.2899 | 0.0020 | +0.00 | 0/20 | 7.32 -> 7.60 | 0.990 -> 0.986 | equivalent |
| ea_i50_x5 | 269 | 270 | -0.1 % [-0.9, +0.5] | 1.0000 | 0.0001 | +0.00 | 0/20 | 1.88 -> 1.97 | 0.932 -> 0.932 | equivalent |
| ea_i50_x10 | 170 | 171 | +0.8 % [-0.1, +1.0] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.19 -> 1.26 | 0.855 -> 0.866 | equivalent |
| ea_i50_x20 | 96 | 96 | +0.1 % [-0.3, +0.3] | 1.0000 | 0.0000 | +0.00 | 0/20 | 0.86 -> 0.90 | 0.749 -> 0.770 | equivalent |
| ea_i50_x30 | 66 | 67 | +0.3 % [-0.1, +0.8] | 0.1112 | 0.0000 | +0.00 | 0/20 | 0.75 -> 0.82 | 0.692 -> 0.730 | equivalent |

## EA: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 500 | 537 | +6.3 % [+2.8, +8.5] | 0.0007 | 1.0000 | +0.00 | 0/20 | 7.35 -> 7.47 | 0.991 -> 0.991 | not demonstrated |
| ea_i100_x5 | 269 | 337 | +25.7 % [+22.1, +28.6] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.91 -> 1.93 | 0.932 -> 0.954 | SDN wins |
| ea_i100_x10 | 168 | 231 | +35.1 % [+0.0, +38.1] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.22 -> 1.22 | 0.864 -> 0.906 | SDN wins |
| ea_i100_x20 | 93 | 135 | +44.8 % [+40.3, +46.6] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.89 -> 0.90 | 0.756 -> 0.833 | SDN wins |
| ea_i100_x30 | 63 | 91 | +43.2 % [+0.0, +45.4] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.81 -> 0.82 | 0.705 -> 0.790 | SDN wins |
| ea_i75_x1 | 492 | 539 | +8.1 % [+1.8, +9.8] | 0.0007 | 1.0000 | +0.00 | 0/20 | 7.33 -> 7.39 | 0.990 -> 0.991 | not demonstrated |
| ea_i75_x5 | 267 | 341 | +27.2 % [+25.8, +29.3] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.89 -> 1.92 | 0.932 -> 0.955 | SDN wins |
| ea_i75_x10 | 172 | 233 | +31.1 % [+0.0, +36.1] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.20 -> 1.21 | 0.864 -> 0.903 | SDN wins |
| ea_i75_x20 | 95 | 138 | +42.7 % [+41.5, +44.8] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.86 -> 0.88 | 0.750 -> 0.829 | SDN wins |
| ea_i75_x30 | 65 | 95 | +43.5 % [+0.0, +46.8] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.77 -> 0.78 | 0.696 -> 0.780 | SDN wins |
| ea_i50_x1 | 498 | 536 | +7.0 % [+2.8, +8.1] | 0.0007 | 1.0000 | +0.00 | 0/20 | 7.32 -> 7.37 | 0.990 -> 0.990 | not demonstrated |
| ea_i50_x5 | 269 | 343 | +27.6 % [+23.2, +28.5] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.88 -> 1.91 | 0.932 -> 0.955 | SDN wins |
| ea_i50_x10 | 170 | 235 | +34.1 % [+0.0, +38.9] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.19 -> 1.19 | 0.855 -> 0.904 | SDN wins |
| ea_i50_x20 | 96 | 140 | +45.4 % [+42.7, +46.6] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.86 -> 0.86 | 0.749 -> 0.829 | SDN wins |
| ea_i50_x30 | 66 | 98 | +46.5 % [+0.0, +48.7] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.75 -> 0.75 | 0.692 -> 0.780 | SDN wins |

## EB: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 290 | 289 | +0.0 % [-2.4, +7.2] | 1.0000 | 1.0000 | -0.04 | 0/20 | 4.73 -> 5.05 | 0.940 -> 0.940 | not demonstrated |
| eb_grid25_x5 | 163 | 174 | +0.5 % [-1.7, +7.5] | 0.9962 | 1.0000 | -0.03 | 0/20 | 2.58 -> 2.79 | 0.863 -> 0.876 | not demonstrated |
| eb_grid25_x10 | 94 | 97 | +0.0 % [-7.0, +11.4] | 1.0000 | 1.0000 | -0.21 | 0/20 | 2.02 -> 2.17 | 0.804 -> 0.821 | not demonstrated |
| eb_rand25lo_x2 | 427 | 331 | -17.9 % [-23.2, -10.8] | 0.0024 | 1.0000 | -0.11 | 0/20 | 3.97 -> 4.48 | 0.989 -> 0.961 | SDN loses |
| eb_rand25lo_x5 | 324 | 200 | -26.3 % [-38.8, -23.0] | 0.0007 | 1.0000 | -0.05 | 0/20 | 1.89 -> 2.21 | 0.966 -> 0.898 | SDN loses |
| eb_rand25lo_x10 | 210 | 149 | -23.0 % [-32.6, -7.6] | 0.0068 | 1.0000 | -0.04 | 0/20 | 1.25 -> 1.43 | 0.922 -> 0.878 | SDN loses |
| eb_rand25hi_x2 | 371 | 318 | -12.3 % [-21.2, -0.5] | 0.0373 | 1.0000 | -0.08 | 0/20 | 4.12 -> 4.50 | 0.974 -> 0.956 | SDN loses |
| eb_rand25hi_x5 | 233 | 180 | -22.5 % [-28.5, -11.9] | 0.0008 | 1.0000 | -0.07 | 0/20 | 2.07 -> 2.30 | 0.926 -> 0.898 | SDN loses |
| eb_rand25hi_x10 | 150 | 112 | -26.3 % [-30.2, -21.0] | 0.0001 | 1.0000 | -0.05 | 0/20 | 1.45 -> 1.68 | 0.884 -> 0.818 | SDN loses |
| eb_rand50hi_x2 | 216 | 207 | -10.3 % [-14.8, -1.4] | 0.0725 | 1.0000 | -0.14 | 0/20 | 4.82 -> 5.20 | 0.921 -> 0.908 | not demonstrated |
| eb_rand50hi_x5 | 103 | 104 | -9.9 % [-21.3, +0.0] | 0.0725 | 1.0000 | -0.10 | 0/20 | 2.78 -> 3.01 | 0.797 -> 0.783 | not demonstrated |
| eb_rand50hi_x10 | 52 | 48 | -3.9 % [-11.0, +0.0] | 0.0725 | 1.0000 | -0.16 | 1/20 | 2.53 -> 2.72 | 0.722 -> 0.716 | not demonstrated |

## EB: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 290 | 289 | +0.0 % [-2.4, +7.2] | 1.0000 | 1.0000 | -0.04 | 0/20 | 4.73 -> 5.05 | 0.940 -> 0.940 | not demonstrated |
| eb_grid25_x5 | 163 | 174 | +0.5 % [-1.7, +7.5] | 0.9962 | 1.0000 | -0.03 | 0/20 | 2.58 -> 2.79 | 0.863 -> 0.876 | not demonstrated |
| eb_grid25_x10 | 94 | 97 | +0.0 % [-7.0, +11.4] | 1.0000 | 1.0000 | -0.21 | 0/20 | 2.02 -> 2.17 | 0.804 -> 0.821 | not demonstrated |
| eb_rand25lo_x2 | 427 | 331 | -17.9 % [-23.2, -10.8] | 0.0024 | 1.0000 | -0.11 | 0/20 | 3.97 -> 4.48 | 0.989 -> 0.961 | SDN loses |
| eb_rand25lo_x5 | 324 | 200 | -26.3 % [-38.8, -23.0] | 0.0007 | 1.0000 | -0.05 | 0/20 | 1.89 -> 2.21 | 0.966 -> 0.898 | SDN loses |
| eb_rand25lo_x10 | 210 | 149 | -23.0 % [-32.6, -7.6] | 0.0068 | 1.0000 | -0.04 | 0/20 | 1.25 -> 1.43 | 0.922 -> 0.878 | SDN loses |
| eb_rand25hi_x2 | 371 | 318 | -12.3 % [-21.2, -0.5] | 0.0373 | 1.0000 | -0.08 | 0/20 | 4.12 -> 4.50 | 0.974 -> 0.956 | SDN loses |
| eb_rand25hi_x5 | 233 | 180 | -22.5 % [-28.5, -11.9] | 0.0008 | 1.0000 | -0.07 | 0/20 | 2.07 -> 2.30 | 0.926 -> 0.898 | SDN loses |
| eb_rand25hi_x10 | 150 | 112 | -26.3 % [-30.2, -21.0] | 0.0001 | 1.0000 | -0.05 | 0/20 | 1.45 -> 1.68 | 0.884 -> 0.818 | SDN loses |
| eb_rand50hi_x2 | 216 | 207 | -10.3 % [-14.8, -1.4] | 0.0604 | 1.0000 | -0.14 | 0/20 | 4.82 -> 5.20 | 0.921 -> 0.908 | not demonstrated |
| eb_rand50hi_x5 | 103 | 104 | -9.9 % [-21.3, +0.0] | 0.0697 | 1.0000 | -0.10 | 0/20 | 2.78 -> 3.01 | 0.797 -> 0.783 | not demonstrated |
| eb_rand50hi_x10 | 52 | 48 | -4.1 % [-17.1, +0.0] | 0.0403 | 1.0000 | -0.13 | 1/20 | 2.53 -> 2.72 | 0.722 -> 0.717 | not demonstrated |

## EB: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 290 | 314 | +8.1 % [+0.8, +14.8] | 0.0032 | 1.0000 | +0.00 | 0/20 | 4.73 -> 4.86 | 0.940 -> 0.952 | not demonstrated |
| eb_grid25_x5 | 163 | 189 | +14.3 % [+3.8, +23.0] | 0.0034 | 1.0000 | +0.00 | 0/20 | 2.58 -> 2.61 | 0.863 -> 0.882 | SDN wins |
| eb_grid25_x10 | 94 | 106 | +10.7 % [+4.3, +16.6] | 0.0009 | 1.0000 | +0.00 | 0/20 | 2.02 -> 1.98 | 0.804 -> 0.820 | SDN wins |
| eb_rand25lo_x2 | 427 | 420 | +0.0 % [-4.7, +0.8] | 0.9185 | 0.5094 | +0.00 | 0/20 | 3.97 -> 4.08 | 0.989 -> 0.986 | not demonstrated |
| eb_rand25lo_x5 | 324 | 319 | +0.0 % [-0.1, +0.0] | 0.9185 | 0.2732 | +0.00 | 0/20 | 1.89 -> 1.91 | 0.966 -> 0.962 | not demonstrated |
| eb_rand25lo_x10 | 210 | 191 | -1.3 % [-4.0, +0.0] | 0.8167 | 0.2846 | +0.00 | 0/20 | 1.25 -> 1.27 | 0.922 -> 0.915 | not demonstrated |
| eb_rand25hi_x2 | 371 | 345 | -4.1 % [-9.3, +3.8] | 0.9185 | 1.0000 | -0.08 | 0/20 | 4.12 -> 4.39 | 0.974 -> 0.971 | not demonstrated |
| eb_rand25hi_x5 | 233 | 229 | -4.7 % [-11.5, +3.2] | 0.9185 | 1.0000 | +0.00 | 0/20 | 2.07 -> 2.15 | 0.926 -> 0.937 | not demonstrated |
| eb_rand25hi_x10 | 150 | 145 | -3.1 % [-11.8, +2.3] | 0.9185 | 1.0000 | +0.00 | 0/20 | 1.45 -> 1.48 | 0.884 -> 0.876 | not demonstrated |
| eb_rand50hi_x2 | 216 | 227 | +0.8 % [-0.3, +6.4] | 0.9185 | 1.0000 | -0.03 | 0/20 | 4.82 -> 4.96 | 0.921 -> 0.924 | not demonstrated |
| eb_rand50hi_x5 | 103 | 110 | +3.5 % [+0.0, +13.6] | 0.5232 | 1.0000 | -0.01 | 0/20 | 2.78 -> 2.79 | 0.797 -> 0.806 | not demonstrated |
| eb_rand50hi_x10 | 52 | 52 | +0.0 % [+0.0, +3.6] | 0.3516 | 1.0000 | +0.00 | 1/20 | 2.53 -> 2.60 | 0.722 -> 0.722 | not demonstrated |

## EB: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 290 | 322 | +15.7 % [+3.7, +21.0] | 0.0005 | 1.0000 | +0.00 | 0/20 | 4.73 -> 5.06 | 0.940 -> 0.951 | SDN wins |
| eb_grid25_x5 | 163 | 200 | +21.1 % [+15.0, +33.1] | 0.0000 | 1.0000 | -0.02 | 0/20 | 2.58 -> 2.70 | 0.863 -> 0.897 | SDN wins |
| eb_grid25_x10 | 94 | 118 | +22.5 % [+16.2, +32.5] | 0.0000 | 1.0000 | -0.09 | 0/20 | 2.02 -> 2.16 | 0.804 -> 0.843 | SDN wins |
| eb_rand25lo_x2 | 427 | 453 | +3.9 % [+0.0, +7.2] | 0.0037 | 1.0000 | +0.00 | 0/20 | 3.97 -> 4.04 | 0.989 -> 0.989 | not demonstrated |
| eb_rand25lo_x5 | 324 | 329 | +0.0 % [+0.0, +9.9] | 0.0244 | 1.0000 | +0.00 | 0/20 | 1.89 -> 1.92 | 0.966 -> 0.966 | not demonstrated |
| eb_rand25lo_x10 | 210 | 215 | +0.0 % [+0.0, +16.1] | 0.0244 | 1.0000 | +0.00 | 0/20 | 1.25 -> 1.26 | 0.922 -> 0.922 | not demonstrated |
| eb_rand25hi_x2 | 371 | 412 | +12.5 % [+7.4, +14.2] | 0.0001 | 1.0000 | +0.00 | 0/20 | 4.12 -> 4.25 | 0.974 -> 0.980 | SDN wins |
| eb_rand25hi_x5 | 233 | 284 | +15.5 % [+5.7, +25.2] | 0.0001 | 1.0000 | +0.00 | 0/20 | 2.07 -> 2.11 | 0.926 -> 0.947 | SDN wins |
| eb_rand25hi_x10 | 150 | 183 | +24.2 % [+10.4, +31.0] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.45 -> 1.47 | 0.884 -> 0.904 | SDN wins |
| eb_rand50hi_x2 | 216 | 257 | +15.3 % [+7.1, +22.9] | 0.0000 | 1.0000 | -0.00 | 0/20 | 4.82 -> 5.05 | 0.921 -> 0.929 | SDN wins |
| eb_rand50hi_x5 | 103 | 145 | +19.2 % [+14.3, +37.3] | 0.0000 | 1.0000 | -0.01 | 0/20 | 2.78 -> 2.90 | 0.797 -> 0.846 | SDN wins |
| eb_rand50hi_x10 | 52 | 63 | +21.0 % [+7.3, +26.2] | 0.0008 | 1.0000 | -0.27 | 1/20 | 2.53 -> 2.90 | 0.722 -> 0.768 | SDN wins |

## EB2: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 190 | 166 | -3.4 % [-13.9, +0.0] | 0.2909 | 1.0000 | -0.19 | 0/20 | 5.18 -> 5.52 | 0.870 -> 0.844 | not demonstrated |
| eb2_rand50sp_x5 | 91 | 82 | -4.0 % [-23.6, +0.1] | 0.2127 | 1.0000 | -0.06 | 0/20 | 3.12 -> 3.43 | 0.744 -> 0.708 | not demonstrated |
| eb2_rand50sp_x10 | 37 | 35 | -0.9 % [-9.0, +0.0] | 0.2909 | 1.0000 | -0.25 | 1/20 | 3.07 -> 3.76 | 0.656 -> 0.623 | not demonstrated |
| eb2_rand50dn_x2 | 286 | 255 | -8.2 % [-13.6, -3.4] | 0.0061 | 1.0000 | -0.10 | 0/20 | 4.57 -> 5.06 | 0.961 -> 0.946 | not demonstrated |
| eb2_rand50dn_x5 | 162 | 149 | -8.2 % [-15.9, -0.7] | 0.2127 | 1.0000 | -0.09 | 0/20 | 2.46 -> 2.79 | 0.888 -> 0.877 | not demonstrated |
| eb2_rand50dn_x10 | 91 | 71 | -18.6 % [-26.5, -3.8] | 0.0333 | 1.0000 | -0.15 | 0/20 | 1.92 -> 2.26 | 0.843 -> 0.816 | SDN loses |

## EB2: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 190 | 166 | -3.4 % [-13.9, +0.0] | 0.2877 | 1.0000 | -0.19 | 0/20 | 5.18 -> 5.52 | 0.870 -> 0.844 | not demonstrated |
| eb2_rand50sp_x5 | 91 | 82 | -4.0 % [-23.6, +0.1] | 0.2127 | 1.0000 | -0.06 | 0/20 | 3.12 -> 3.43 | 0.744 -> 0.708 | not demonstrated |
| eb2_rand50sp_x10 | 37 | 36 | -2.6 % [-8.6, +0.0] | 0.2877 | 1.0000 | -0.56 | 1/20 | 3.07 -> 3.69 | 0.656 -> 0.637 | not demonstrated |
| eb2_rand50dn_x2 | 286 | 255 | -8.2 % [-13.6, -3.4] | 0.0061 | 1.0000 | -0.10 | 0/20 | 4.57 -> 5.06 | 0.961 -> 0.946 | not demonstrated |
| eb2_rand50dn_x5 | 162 | 149 | -8.2 % [-15.9, -0.7] | 0.2127 | 1.0000 | -0.09 | 0/20 | 2.46 -> 2.79 | 0.888 -> 0.877 | not demonstrated |
| eb2_rand50dn_x10 | 91 | 71 | -18.6 % [-26.5, -3.8] | 0.0333 | 1.0000 | -0.15 | 0/20 | 1.92 -> 2.26 | 0.843 -> 0.816 | SDN loses |

## EB2: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 190 | 203 | +1.6 % [+0.0, +9.9] | 0.0015 | 1.0000 | +0.00 | 0/20 | 5.18 -> 5.21 | 0.870 -> 0.889 | not demonstrated |
| eb2_rand50sp_x5 | 91 | 100 | +0.4 % [+0.0, +4.7] | 0.4822 | 0.2843 | +0.00 | 0/20 | 3.12 -> 3.11 | 0.744 -> 0.761 | not demonstrated |
| eb2_rand50sp_x10 | 37 | 38 | +0.0 % [+0.0, +1.6] | 1.0000 | 0.1991 | +0.00 | 1/20 | 3.07 -> 3.04 | 0.656 -> 0.641 | not demonstrated |
| eb2_rand50dn_x2 | 286 | 298 | +1.3 % [-7.2, +7.2] | 1.0000 | 0.2433 | +0.00 | 0/20 | 4.57 -> 4.77 | 0.961 -> 0.962 | not demonstrated |
| eb2_rand50dn_x5 | 162 | 175 | +3.3 % [-1.2, +10.0] | 0.1803 | 1.0000 | -0.00 | 0/20 | 2.46 -> 2.49 | 0.888 -> 0.902 | not demonstrated |
| eb2_rand50dn_x10 | 91 | 93 | +0.0 % [-0.8, +7.9] | 0.6489 | 0.5793 | +0.00 | 0/20 | 1.92 -> 1.92 | 0.843 -> 0.847 | not demonstrated |

## EB2: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 190 | 219 | +23.1 % [+9.8, +30.2] | 0.0000 | 1.0000 | -0.03 | 0/20 | 5.18 -> 5.35 | 0.870 -> 0.890 | SDN wins |
| eb2_rand50sp_x5 | 91 | 115 | +25.4 % [+6.9, +35.6] | 0.0001 | 1.0000 | -0.01 | 0/20 | 3.12 -> 3.22 | 0.744 -> 0.780 | SDN wins |
| eb2_rand50sp_x10 | 37 | 41 | +12.4 % [+4.5, +27.3] | 0.0007 | 1.0000 | -0.16 | 1/20 | 3.07 -> 3.30 | 0.656 -> 0.687 | SDN wins |
| eb2_rand50dn_x2 | 286 | 332 | +11.7 % [+9.0, +19.1] | 0.0001 | 1.0000 | +0.00 | 0/20 | 4.57 -> 4.75 | 0.961 -> 0.967 | SDN wins |
| eb2_rand50dn_x5 | 162 | 205 | +24.6 % [+15.9, +38.6] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.46 -> 2.51 | 0.888 -> 0.918 | SDN wins |
| eb2_rand50dn_x10 | 91 | 112 | +21.9 % [+6.2, +28.1] | 0.0005 | 1.0000 | -0.01 | 0/20 | 1.92 -> 2.01 | 0.843 -> 0.859 | SDN wins |

## EC: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 251 | 239 | -5.3 % [-7.2, -2.5] | 0.0010 | 1.0000 | +0.00 | 0/20 | 2.02 -> 2.20 | 0.932 -> 0.924 | not demonstrated |
| ec_r90_x10 | 153 | 149 | -4.2 % [-5.5, -2.2] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.31 -> 1.47 | 0.854 -> 0.850 | not demonstrated |
| ec_r70_x5 | 213 | 206 | -6.3 % [-12.3, +1.0] | 0.0344 | 1.0000 | +0.00 | 0/20 | 2.41 -> 2.64 | 0.925 -> 0.911 | not demonstrated |
| ec_r70_x10 | 131 | 127 | -5.5 % [-11.1, -1.0] | 0.0344 | 1.0000 | +0.00 | 0/20 | 1.63 -> 1.87 | 0.864 -> 0.864 | not demonstrated |

## EC: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 251 | 239 | -5.1 % [-6.8, -2.4] | 0.0012 | 1.0000 | +0.00 | 0/20 | 2.02 -> 2.20 | 0.932 -> 0.924 | not demonstrated |
| ec_r90_x10 | 153 | 150 | -4.2 % [-5.5, -2.2] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.31 -> 1.47 | 0.854 -> 0.852 | not demonstrated |
| ec_r70_x5 | 213 | 206 | -6.3 % [-12.3, +1.0] | 0.0344 | 1.0000 | +0.00 | 0/20 | 2.41 -> 2.64 | 0.925 -> 0.911 | not demonstrated |
| ec_r70_x10 | 131 | 127 | -5.5 % [-11.1, -1.0] | 0.0344 | 1.0000 | +0.00 | 0/20 | 1.63 -> 1.87 | 0.864 -> 0.864 | not demonstrated |

## EC: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 251 | 252 | +0.4 % [-1.3, +1.2] | 1.0000 | 0.0001 | +0.00 | 0/20 | 2.02 -> 2.14 | 0.932 -> 0.936 | equivalent |
| ec_r90_x10 | 153 | 153 | -0.8 % [-1.8, +0.3] | 0.3497 | 0.0001 | +0.00 | 0/20 | 1.31 -> 1.40 | 0.854 -> 0.859 | equivalent |
| ec_r70_x5 | 213 | 214 | +0.1 % [-2.8, +1.4] | 1.0000 | 0.0032 | +0.00 | 0/20 | 2.41 -> 2.52 | 0.925 -> 0.925 | equivalent |
| ec_r70_x10 | 131 | 132 | -0.0 % [-3.1, +3.9] | 1.0000 | 0.0242 | +0.00 | 0/20 | 1.63 -> 1.78 | 0.864 -> 0.873 | equivalent |

## EC: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 251 | 312 | +21.9 % [+12.8, +24.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.02 -> 2.04 | 0.932 -> 0.948 | SDN wins |
| ec_r90_x10 | 153 | 209 | +30.2 % [+10.7, +37.5] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.31 -> 1.31 | 0.854 -> 0.896 | SDN wins |
| ec_r70_x5 | 213 | 256 | +14.4 % [+1.5, +21.0] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.41 -> 2.45 | 0.925 -> 0.940 | SDN wins |
| ec_r70_x10 | 131 | 163 | +20.9 % [+13.4, +24.9] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.63 -> 1.67 | 0.864 -> 0.895 | SDN wins |

## ED: jain vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 237 | 176 | -20.6 % [-26.6, -8.2] | 0.0000 | 1.0000 | -0.02 | 0/20 | 1.13 -> 1.33 | 0.899 -> 0.858 | SDN loses |
| ed_rep_x10 | 243 | 187 | -24.4 % [-38.1, -16.3] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.15 -> 1.48 | 0.929 -> 0.885 | SDN loses |
| ed_once_x20 | 137 | 97 | -12.9 % [-28.7, -6.6] | 0.0000 | 1.0000 | -0.01 | 0/20 | 0.84 -> 1.06 | 0.819 -> 0.764 | SDN loses |
| ed_rep_x20 | 141 | 110 | -21.2 % [-31.2, -10.1] | 0.0000 | 1.0000 | -0.21 | 0/20 | 0.86 -> 1.14 | 0.870 -> 0.835 | SDN loses |

## ED: dnh vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 237 | 176 | -20.6 % [-26.6, -8.2] | 0.0000 | 1.0000 | -0.02 | 0/20 | 1.13 -> 1.33 | 0.899 -> 0.858 | SDN loses |
| ed_rep_x10 | 243 | 187 | -24.4 % [-38.1, -16.3] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.15 -> 1.48 | 0.929 -> 0.885 | SDN loses |
| ed_once_x20 | 137 | 97 | -9.1 % [-28.1, -6.3] | 0.0000 | 1.0000 | -0.01 | 0/20 | 0.84 -> 1.06 | 0.819 -> 0.767 | not demonstrated |
| ed_rep_x20 | 141 | 108 | -21.5 % [-31.2, -10.1] | 0.0000 | 1.0000 | -0.22 | 0/20 | 0.86 -> 1.18 | 0.870 -> 0.835 | SDN loses |

## ED: fixed vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 237 | 240 | -0.7 % [-1.3, +1.9] | 0.9273 | 0.0160 | -0.01 | 0/20 | 1.13 -> 1.23 | 0.899 -> 0.906 | equivalent |
| ed_rep_x10 | 243 | 236 | -2.2 % [-4.5, -0.1] | 0.0213 | 0.0160 | -0.05 | 0/20 | 1.15 -> 1.29 | 0.929 -> 0.933 | equivalent |
| ed_once_x20 | 137 | 135 | -1.3 % [-2.5, -0.5] | 0.1517 | 0.0160 | -0.00 | 0/20 | 0.84 -> 0.93 | 0.819 -> 0.839 | equivalent |
| ed_rep_x20 | 141 | 136 | -2.5 % [-3.8, -1.0] | 0.0416 | 0.0083 | -0.05 | 0/20 | 0.86 -> 0.98 | 0.870 -> 0.888 | equivalent |

## ED: energy vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 237 | 237 | +0.0 % [+0.0, +0.8] | 0.2661 | 0.1448 | +0.00 | 0/20 | 1.13 -> 1.13 | 0.899 -> 0.903 | not demonstrated |
| ed_rep_x10 | 243 | 289 | +18.5 % [+0.0, +21.7] | 0.0015 | 1.0000 | +0.00 | 0/20 | 1.15 -> 1.16 | 0.929 -> 0.950 | SDN wins |
| ed_once_x20 | 137 | 138 | +1.3 % [+0.2, +20.4] | 0.0111 | 1.0000 | +0.00 | 0/20 | 0.84 -> 0.85 | 0.819 -> 0.831 | not demonstrated |
| ed_rep_x20 | 141 | 175 | +24.7 % [+22.8, +34.2] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.86 -> 0.86 | 0.870 -> 0.913 | SDN wins |

## EE: jain vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 212 | 219 | +0.7 % [-2.2, +4.7] | 0.5547 | 0.1846 | +0.05 | 0/20 | 11.95 -> 11.68 | 0.821 -> 0.829 | not demonstrated |
| ee_kill1_x10 | 66 | 66 | +0.2 % [-1.5, +2.7] | 0.5547 | 0.0002 | +0.11 | 0/20 | 2.60 -> 2.49 | 0.595 -> 0.593 | equivalent |
| ee_kill2_x1 | 210 | 199 | -5.6 % [-18.9, +0.0] | 0.0189 | 1.0000 | -1.88 | 0/20 | 11.94 -> 13.15 | 0.829 -> 0.818 | not demonstrated |
| ee_kill2_x10 | 155 | 102 | -32.6 % [-54.8, -15.9] | 0.0000 | 1.0000 | -5.03 | 0/20 | 1.82 -> 2.49 | 0.858 -> 0.821 | SDN loses |

## EE: dnh vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 212 | 219 | +0.7 % [-2.2, +4.7] | 0.5547 | 0.1846 | +0.05 | 0/20 | 11.95 -> 11.68 | 0.821 -> 0.829 | not demonstrated |
| ee_kill1_x10 | 66 | 66 | +0.2 % [-1.5, +2.7] | 0.5547 | 0.0002 | +0.11 | 0/20 | 2.60 -> 2.49 | 0.595 -> 0.593 | equivalent |
| ee_kill2_x1 | 210 | 199 | -5.6 % [-18.9, +0.0] | 0.0189 | 1.0000 | -1.88 | 0/20 | 11.94 -> 13.15 | 0.829 -> 0.818 | not demonstrated |
| ee_kill2_x10 | 155 | 102 | -32.6 % [-54.8, -15.9] | 0.0000 | 1.0000 | -5.03 | 0/20 | 1.82 -> 2.49 | 0.858 -> 0.821 | SDN loses |

## EE: fixed vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 212 | 215 | +0.0 % [-1.6, +2.8] | 1.0000 | 0.0071 | -0.00 | 0/20 | 11.95 -> 11.60 | 0.821 -> 0.829 | equivalent |
| ee_kill1_x10 | 66 | 66 | +0.0 % [-0.1, +0.0] | 1.0000 | 0.0000 | -0.00 | 0/20 | 2.60 -> 2.57 | 0.595 -> 0.595 | equivalent |
| ee_kill2_x1 | 210 | 210 | +0.0 % [+0.0, +0.0] | 1.0000 | 0.0008 | -0.21 | 0/20 | 11.94 -> 11.98 | 0.829 -> 0.840 | equivalent |
| ee_kill2_x10 | 155 | 145 | -0.8 % [-9.0, +0.0] | 0.0068 | 0.5511 | -0.13 | 0/20 | 1.82 -> 1.89 | 0.858 -> 0.849 | not demonstrated |

## EE: energy vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 212 | 215 | +0.0 % [-1.0, +1.6] | 1.0000 | 0.0106 | -0.03 | 0/20 | 11.95 -> 12.00 | 0.821 -> 0.824 | equivalent |
| ee_kill1_x10 | 66 | 66 | +0.0 % [-1.1, +0.1] | 1.0000 | 0.0000 | +0.00 | 0/20 | 2.60 -> 2.51 | 0.595 -> 0.611 | equivalent |
| ee_kill2_x1 | 210 | 211 | +0.0 % [+0.0, +1.0] | 0.7734 | 0.0001 | -0.06 | 0/20 | 11.94 -> 12.05 | 0.829 -> 0.834 | equivalent |
| ee_kill2_x10 | 155 | 155 | +0.0 % [-2.2, +0.7] | 1.0000 | 0.0007 | -0.04 | 0/20 | 1.82 -> 1.82 | 0.858 -> 0.872 | equivalent |

## EF: jain vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 528 | 523 | -2.1 % [-6.3, +0.5] | 0.2774 | 0.1769 | +0.00 | 0/20 | 7.08 -> 7.19 | 0.990 -> 0.986 | not demonstrated |
| ef_ctrl_x10 | 171 | 177 | +4.0 % [+1.0, +6.0] | 0.0020 | 0.1769 | +0.00 | 0/20 | 1.20 -> 1.21 | 0.859 -> 0.878 | not demonstrated |

## EF: dnh vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 528 | 523 | -2.1 % [-6.3, +0.5] | 0.2774 | 0.1769 | +0.00 | 0/20 | 7.08 -> 7.19 | 0.990 -> 0.986 | not demonstrated |
| ef_ctrl_x10 | 171 | 177 | +4.0 % [+1.0, +6.0] | 0.0020 | 0.1769 | +0.00 | 0/20 | 1.20 -> 1.21 | 0.859 -> 0.878 | not demonstrated |

## EF: fixed vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 528 | 531 | +0.3 % [-4.5, +2.4] | 0.9854 | 0.0077 | +0.00 | 0/20 | 7.08 -> 7.19 | 0.990 -> 0.988 | equivalent |
| ef_ctrl_x10 | 171 | 172 | +0.0 % [+0.0, +1.0] | 0.2031 | 0.0000 | +0.00 | 0/20 | 1.20 -> 1.20 | 0.859 -> 0.866 | equivalent |

## EF: energy vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 528 | 582 | +7.5 % [+0.0, +16.8] | 0.0017 | 1.0000 | +0.00 | 0/20 | 7.08 -> 7.07 | 0.990 -> 0.994 | not demonstrated |
| ef_ctrl_x10 | 171 | 234 | +34.5 % [+0.0, +41.5] | 0.0017 | 1.0000 | +0.00 | 0/20 | 1.20 -> 1.19 | 0.859 -> 0.905 | SDN wins |

## EX: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 99 | 95 | -3.9 % [-5.3, -3.0] | 0.0000 | 0.6786 | +0.00 | 0/20 | 1.69 -> 1.98 | 0.758 -> 0.764 | not demonstrated |
| ex_i100_x30 | 32 | 30 | -15.8 % [-30.9, -5.0] | 0.0036 | 0.9914 | -0.28 | 0/20 | 1.42 -> 2.04 | 0.640 -> 0.711 | SDN loses |
| ex_i50_x10 | 102 | 101 | -1.0 % [-3.0, -0.2] | 0.0146 | 0.6786 | -0.00 | 0/20 | 1.62 -> 1.89 | 0.753 -> 0.782 | not demonstrated |
| ex_i50_x30 | 35 | 35 | -1.1 % [-2.0, -0.0] | 0.0146 | 0.1517 | -0.04 | 0/20 | 1.22 -> 1.54 | 0.597 -> 0.662 | not demonstrated |

## EX: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 99 | 95 | -3.9 % [-5.3, -3.0] | 0.0000 | 0.6786 | +0.00 | 0/20 | 1.69 -> 1.98 | 0.758 -> 0.764 | not demonstrated |
| ex_i100_x30 | 32 | 43 | +21.6 % [-5.5, +33.4] | 0.2462 | 0.8058 | -0.04 | 0/20 | 1.42 -> 1.76 | 0.640 -> 0.772 | not demonstrated |
| ex_i50_x10 | 102 | 101 | -1.0 % [-3.0, -0.2] | 0.0249 | 0.6786 | -0.00 | 0/20 | 1.62 -> 1.89 | 0.753 -> 0.782 | not demonstrated |
| ex_i50_x30 | 35 | 43 | +0.4 % [-0.3, +1.6] | 0.2462 | 0.1517 | -0.02 | 0/20 | 1.22 -> 1.41 | 0.597 -> 0.705 | not demonstrated |

## EX: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 99 | 98 | -0.7 % [-2.3, -0.2] | 0.0032 | 0.0000 | +0.00 | 0/20 | 1.69 -> 1.81 | 0.758 -> 0.779 | equivalent |
| ex_i100_x30 | 32 | 43 | +14.2 % [-7.8, +37.6] | 0.2462 | 0.7271 | -0.04 | 0/20 | 1.42 -> 1.77 | 0.640 -> 0.772 | not demonstrated |
| ex_i50_x10 | 102 | 101 | -0.1 % [-0.5, +0.7] | 0.9273 | 0.0000 | +0.00 | 0/20 | 1.62 -> 1.73 | 0.753 -> 0.777 | equivalent |
| ex_i50_x30 | 35 | 35 | +0.4 % [-0.0, +1.1] | 0.1200 | 0.0000 | +0.00 | 0/20 | 1.22 -> 1.34 | 0.597 -> 0.648 | equivalent |

## EX: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 99 | 144 | +43.7 % [+0.0, +45.5] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.69 -> 1.69 | 0.758 -> 0.833 | SDN wins |
| ex_i100_x30 | 32 | 48 | +39.7 % [+0.2, +50.7] | 0.0007 | 1.0000 | +0.01 | 0/20 | 1.42 -> 1.43 | 0.640 -> 0.751 | SDN wins |
| ex_i50_x10 | 102 | 147 | +44.9 % [+0.0, +46.2] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.62 -> 1.63 | 0.753 -> 0.830 | SDN wins |
| ex_i50_x30 | 35 | 54 | +46.4 % [+0.0, +53.5] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.22 -> 1.23 | 0.597 -> 0.706 | SDN wins |

## AB: fixedno1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 168 | 166 | -3.9 % [-5.1, -2.5] | 0.0000 | 0.6976 | +0.00 | 0/20 | 1.22 -> 1.36 | 0.864 -> 0.866 | not demonstrated |
| ab_ea_i100_x30 | 63 | 60 | -6.5 % [-8.0, -5.6] | 0.0010 | 1.0000 | -0.00 | 0/20 | 0.81 -> 1.02 | 0.705 -> 0.736 | not demonstrated |
| ab_eb_rand25hi_x5 | 233 | 187 | -19.4 % [-31.0, -8.7] | 0.0014 | 1.0000 | -0.06 | 0/20 | 2.07 -> 2.32 | 0.926 -> 0.904 | SDN loses |
| ab_ec_r70_x10 | 131 | 130 | -2.3 % [-9.9, +0.9] | 0.0696 | 1.0000 | +0.00 | 0/20 | 1.63 -> 1.78 | 0.864 -> 0.875 | not demonstrated |

## AB: fixedno2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 168 | 168 | -0.2 % [-0.8, +0.0] | 0.1343 | 0.0000 | +0.00 | 0/20 | 1.22 -> 1.28 | 0.864 -> 0.871 | equivalent |
| ab_ea_i100_x30 | 63 | 62 | -3.1 % [-4.6, -1.6] | 0.0000 | 0.0055 | +0.00 | 0/20 | 0.81 -> 0.90 | 0.705 -> 0.732 | equivalent |
| ab_eb_rand25hi_x5 | 233 | 235 | -4.7 % [-11.5, +6.9] | 0.9498 | 0.3371 | +0.00 | 0/20 | 2.07 -> 2.14 | 0.926 -> 0.937 | not demonstrated |
| ab_ec_r70_x10 | 131 | 132 | +1.1 % [-3.1, +3.9] | 0.9843 | 0.0400 | -0.01 | 0/20 | 1.63 -> 1.78 | 0.864 -> 0.873 | equivalent |

## AB: fixedno3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 168 | 168 | -0.2 % [-0.8, +0.0] | 0.1343 | 0.0000 | +0.00 | 0/20 | 1.22 -> 1.28 | 0.864 -> 0.871 | equivalent |
| ab_ea_i100_x30 | 63 | 62 | -3.1 % [-4.6, -1.6] | 0.0000 | 0.0055 | +0.00 | 0/20 | 0.81 -> 0.90 | 0.705 -> 0.732 | equivalent |
| ab_eb_rand25hi_x5 | 233 | 229 | -4.7 % [-11.5, +3.2] | 0.6600 | 0.4062 | +0.00 | 0/20 | 2.07 -> 2.15 | 0.926 -> 0.937 | not demonstrated |
| ab_ec_r70_x10 | 131 | 132 | -0.0 % [-3.1, +3.9] | 0.8596 | 0.0484 | +0.00 | 0/20 | 1.63 -> 1.78 | 0.864 -> 0.873 | equivalent |

## AB: fixedno4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 168 | 168 | -0.2 % [-1.5, +0.1] | 0.2390 | 0.0000 | +0.00 | 0/20 | 1.22 -> 1.28 | 0.864 -> 0.870 | equivalent |
| ab_ea_i100_x30 | 63 | 62 | -2.6 % [-3.3, -1.6] | 0.0134 | 0.0003 | +0.00 | 0/20 | 0.81 -> 0.90 | 0.705 -> 0.734 | equivalent |
| ab_eb_rand25hi_x5 | 233 | 234 | -3.9 % [-12.3, +10.0] | 1.0000 | 0.2262 | +0.00 | 0/20 | 2.07 -> 2.15 | 0.926 -> 0.939 | not demonstrated |
| ab_ec_r70_x10 | 131 | 129 | -0.0 % [-3.7, +6.4] | 1.0000 | 0.1327 | +0.00 | 0/20 | 1.63 -> 1.72 | 0.864 -> 0.872 | not demonstrated |

## AB: fixedno5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 168 | 168 | -0.2 % [-0.8, +0.0] | 0.1343 | 0.0000 | +0.00 | 0/20 | 1.22 -> 1.28 | 0.864 -> 0.871 | equivalent |
| ab_ea_i100_x30 | 63 | 62 | -3.1 % [-4.6, -1.6] | 0.0000 | 0.0055 | +0.00 | 0/20 | 0.81 -> 0.90 | 0.705 -> 0.732 | equivalent |
| ab_eb_rand25hi_x5 | 233 | 229 | -4.7 % [-11.5, +3.2] | 0.6600 | 0.4062 | +0.00 | 0/20 | 2.07 -> 2.15 | 0.926 -> 0.937 | not demonstrated |
| ab_ec_r70_x10 | 131 | 132 | -0.0 % [-3.1, +3.9] | 0.8596 | 0.0484 | +0.00 | 0/20 | 1.63 -> 1.78 | 0.864 -> 0.873 | equivalent |

## AB: fixedno6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 168 | 168 | -0.2 % [-0.8, +0.0] | 0.1343 | 0.0000 | +0.00 | 0/20 | 1.22 -> 1.28 | 0.864 -> 0.871 | equivalent |
| ab_ea_i100_x30 | 63 | 62 | -3.1 % [-4.6, -1.6] | 0.0000 | 0.0055 | +0.00 | 0/20 | 0.81 -> 0.90 | 0.705 -> 0.732 | equivalent |
| ab_eb_rand25hi_x5 | 233 | 229 | -4.7 % [-11.5, +3.2] | 0.6600 | 0.4062 | +0.00 | 0/20 | 2.07 -> 2.15 | 0.926 -> 0.937 | not demonstrated |
| ab_ec_r70_x10 | 131 | 132 | -0.0 % [-3.1, +3.9] | 0.8596 | 0.0484 | +0.00 | 0/20 | 1.63 -> 1.78 | 0.864 -> 0.873 | equivalent |

## AB: dnhp1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 168 | 168 | -0.2 % [-1.5, +0.1] | 0.2390 | 0.0000 | +0.00 | 0/20 | 1.22 -> 1.28 | 0.864 -> 0.870 | equivalent |
| ab_ea_i100_x30 | 63 | 62 | -2.6 % [-3.3, -1.6] | 0.0134 | 0.0003 | +0.00 | 0/20 | 0.81 -> 0.90 | 0.705 -> 0.734 | equivalent |
| ab_eb_rand25hi_x5 | 233 | 238 | -3.9 % [-12.3, +11.9] | 1.0000 | 0.2262 | +0.00 | 0/20 | 2.07 -> 2.15 | 0.926 -> 0.938 | not demonstrated |
| ab_ec_r70_x10 | 131 | 129 | -0.0 % [-6.4, +6.7] | 1.0000 | 0.1140 | +0.00 | 0/20 | 1.63 -> 1.73 | 0.864 -> 0.874 | not demonstrated |

## AB: dnhp2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 168 | 166 | -3.9 % [-5.8, -2.5] | 0.0000 | 0.7366 | +0.00 | 0/20 | 1.22 -> 1.38 | 0.864 -> 0.866 | not demonstrated |
| ab_ea_i100_x30 | 63 | 59 | -6.6 % [-8.7, -5.1] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.81 -> 1.01 | 0.705 -> 0.738 | not demonstrated |
| ab_eb_rand25hi_x5 | 233 | 196 | -15.4 % [-28.1, -8.4] | 0.0003 | 1.0000 | -0.06 | 0/20 | 2.07 -> 2.30 | 0.926 -> 0.900 | SDN loses |
| ab_ec_r70_x10 | 131 | 127 | +0.4 % [-7.4, +3.3] | 0.6215 | 0.7366 | -0.01 | 0/20 | 1.63 -> 1.78 | 0.864 -> 0.874 | not demonstrated |

## AB: dnhp3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 168 | 166 | -4.2 % [-5.8, -2.9] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.22 -> 1.38 | 0.864 -> 0.866 | not demonstrated |
| ab_ea_i100_x30 | 63 | 59 | -6.9 % [-9.7, -5.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.81 -> 1.01 | 0.705 -> 0.738 | not demonstrated |
| ab_eb_rand25hi_x5 | 233 | 180 | -22.5 % [-28.5, -11.9] | 0.0002 | 1.0000 | -0.07 | 0/20 | 2.07 -> 2.30 | 0.926 -> 0.898 | SDN loses |
| ab_ec_r70_x10 | 131 | 127 | -5.5 % [-11.1, -1.0] | 0.0172 | 1.0000 | +0.00 | 0/20 | 1.63 -> 1.87 | 0.864 -> 0.864 | not demonstrated |

## AB: dnhp4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 168 | 166 | -4.4 % [-5.3, -3.2] | 0.0000 | 0.9960 | +0.00 | 0/20 | 1.22 -> 1.37 | 0.864 -> 0.866 | not demonstrated |
| ab_ea_i100_x30 | 63 | 59 | -6.8 % [-8.0, -6.0] | 0.0010 | 1.0000 | -0.00 | 0/20 | 0.81 -> 1.02 | 0.705 -> 0.742 | not demonstrated |
| ab_eb_rand25hi_x5 | 233 | 182 | -24.9 % [-31.0, -8.7] | 0.0010 | 1.0000 | -0.07 | 0/20 | 2.07 -> 2.32 | 0.926 -> 0.900 | SDN loses |
| ab_ec_r70_x10 | 131 | 123 | -12.4 % [-14.7, -5.1] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.63 -> 1.91 | 0.864 -> 0.844 | SDN loses |

## AB: dnhp5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 168 | 166 | -4.2 % [-5.8, -2.9] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.22 -> 1.38 | 0.864 -> 0.866 | not demonstrated |
| ab_ea_i100_x30 | 63 | 59 | -6.9 % [-9.7, -5.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.81 -> 1.01 | 0.705 -> 0.738 | not demonstrated |
| ab_eb_rand25hi_x5 | 233 | 180 | -22.5 % [-28.5, -11.9] | 0.0002 | 1.0000 | -0.07 | 0/20 | 2.07 -> 2.30 | 0.926 -> 0.898 | SDN loses |
| ab_ec_r70_x10 | 131 | 127 | -5.5 % [-11.1, -1.0] | 0.0172 | 1.0000 | +0.00 | 0/20 | 1.63 -> 1.87 | 0.864 -> 0.864 | not demonstrated |

## AB: dnhp6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 168 | 166 | -4.2 % [-5.8, -2.9] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.22 -> 1.38 | 0.864 -> 0.866 | not demonstrated |
| ab_ea_i100_x30 | 63 | 59 | -6.9 % [-9.7, -5.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.81 -> 1.01 | 0.705 -> 0.738 | not demonstrated |
| ab_eb_rand25hi_x5 | 233 | 180 | -22.5 % [-28.5, -11.9] | 0.0002 | 1.0000 | -0.07 | 0/20 | 2.07 -> 2.30 | 0.926 -> 0.898 | SDN loses |
| ab_ec_r70_x10 | 131 | 127 | -5.5 % [-11.1, -1.0] | 0.0172 | 1.0000 | +0.00 | 0/20 | 1.63 -> 1.87 | 0.864 -> 0.864 | not demonstrated |

## AB: energyraw vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 168 | 231 | +35.4 % [+0.0, +38.1] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.22 -> 1.22 | 0.864 -> 0.906 | SDN wins |
| ab_ea_i100_x30 | 63 | 92 | +44.0 % [+0.0, +48.5] | 0.0010 | 1.0000 | +0.00 | 0/20 | 0.81 -> 0.82 | 0.705 -> 0.791 | SDN wins |
| ab_eb_rand25hi_x5 | 233 | 290 | +19.7 % [+8.8, +30.1] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.07 -> 2.10 | 0.926 -> 0.945 | SDN wins |
| ab_ec_r70_x10 | 131 | 169 | +27.6 % [+19.4, +33.1] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.63 -> 1.66 | 0.864 -> 0.898 | SDN wins |

