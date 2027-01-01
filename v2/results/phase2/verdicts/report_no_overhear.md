# Phase 2 energy: arm vs base (parameters `no_overhear`)

Lifetime to the first client battery; seed-paired; Holm within group and arm. Rule: docs/PHASE2_PLAN.md.

## EA: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 503 | 457 | -9.0 % [-12.1, -5.2] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.31 -> 7.82 | 0.991 -> 0.983 | not demonstrated |
| ea_i100_x5 | 272 | 261 | -4.4 % [-5.1, -2.7] | 0.0003 | 1.0000 | +0.00 | 0/20 | 1.87 -> 2.01 | 0.931 -> 0.918 | not demonstrated |
| ea_i100_x10 | 171 | 169 | -3.6 % [-5.4, -2.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.18 -> 1.32 | 0.857 -> 0.857 | not demonstrated |
| ea_i100_x20 | 95 | 91 | -4.4 % [-5.7, -3.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.85 -> 1.01 | 0.740 -> 0.760 | not demonstrated |
| ea_i100_x30 | 64 | 60 | -6.9 % [-9.7, -5.7] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.76 -> 0.95 | 0.684 -> 0.715 | not demonstrated |
| ea_i75_x1 | 494 | 467 | -8.3 % [-10.3, -3.7] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.29 -> 7.72 | 0.990 -> 0.981 | not demonstrated |
| ea_i75_x5 | 270 | 265 | -2.9 % [-5.2, -1.8] | 0.0068 | 0.6770 | +0.00 | 0/20 | 1.85 -> 2.01 | 0.930 -> 0.925 | not demonstrated |
| ea_i75_x10 | 174 | 173 | -2.5 % [-3.7, -1.0] | 0.0013 | 0.0071 | +0.00 | 0/20 | 1.16 -> 1.25 | 0.858 -> 0.860 | equivalent |
| ea_i75_x20 | 97 | 94 | -3.5 % [-4.3, -2.2] | 0.0000 | 0.2174 | +0.00 | 0/20 | 0.82 -> 0.97 | 0.734 -> 0.760 | not demonstrated |
| ea_i75_x30 | 66 | 65 | -2.8 % [-4.4, -1.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.73 -> 0.88 | 0.674 -> 0.707 | not demonstrated |
| ea_i50_x1 | 500 | 463 | -6.4 % [-10.5, -4.0] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.28 -> 7.67 | 0.990 -> 0.982 | not demonstrated |
| ea_i50_x5 | 272 | 261 | -4.0 % [-5.5, -3.0] | 0.0008 | 1.0000 | +0.00 | 0/20 | 1.84 -> 2.00 | 0.930 -> 0.914 | not demonstrated |
| ea_i50_x10 | 172 | 172 | -1.3 % [-2.2, +0.2] | 0.0725 | 0.0064 | +0.00 | 0/20 | 1.15 -> 1.27 | 0.848 -> 0.859 | equivalent |
| ea_i50_x20 | 98 | 97 | -1.0 % [-1.6, -0.7] | 0.0068 | 0.0785 | +0.00 | 0/20 | 0.81 -> 0.94 | 0.733 -> 0.764 | not demonstrated |
| ea_i50_x30 | 67 | 68 | -0.6 % [-1.5, +0.2] | 0.1327 | 1.0000 | +0.00 | 0/20 | 0.71 -> 0.84 | 0.670 -> 0.699 | not demonstrated |

## EA: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 503 | 457 | -9.0 % [-12.1, -5.2] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.31 -> 7.82 | 0.991 -> 0.983 | not demonstrated |
| ea_i100_x5 | 272 | 261 | -4.4 % [-5.1, -2.7] | 0.0003 | 1.0000 | +0.00 | 0/20 | 1.87 -> 2.01 | 0.931 -> 0.918 | not demonstrated |
| ea_i100_x10 | 171 | 169 | -3.6 % [-5.4, -2.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.18 -> 1.32 | 0.857 -> 0.857 | not demonstrated |
| ea_i100_x20 | 95 | 91 | -4.7 % [-5.8, -3.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.85 -> 1.01 | 0.740 -> 0.760 | not demonstrated |
| ea_i100_x30 | 64 | 60 | -6.9 % [-9.7, -5.7] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.76 -> 0.95 | 0.684 -> 0.715 | not demonstrated |
| ea_i75_x1 | 494 | 467 | -8.3 % [-10.3, -3.7] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.29 -> 7.72 | 0.990 -> 0.981 | not demonstrated |
| ea_i75_x5 | 270 | 265 | -2.9 % [-5.2, -1.8] | 0.0068 | 0.6770 | +0.00 | 0/20 | 1.85 -> 2.01 | 0.930 -> 0.925 | not demonstrated |
| ea_i75_x10 | 174 | 173 | -2.5 % [-3.7, -1.0] | 0.0013 | 0.0071 | +0.00 | 0/20 | 1.16 -> 1.25 | 0.858 -> 0.860 | equivalent |
| ea_i75_x20 | 97 | 94 | -3.5 % [-4.3, -2.2] | 0.0000 | 0.2174 | +0.00 | 0/20 | 0.82 -> 0.97 | 0.734 -> 0.760 | not demonstrated |
| ea_i75_x30 | 66 | 65 | -2.8 % [-4.4, -1.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.73 -> 0.88 | 0.674 -> 0.707 | not demonstrated |
| ea_i50_x1 | 500 | 465 | -6.4 % [-9.5, -4.0] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.28 -> 7.67 | 0.990 -> 0.982 | not demonstrated |
| ea_i50_x5 | 272 | 260 | -4.2 % [-5.6, -3.0] | 0.0008 | 1.0000 | +0.00 | 0/20 | 1.84 -> 2.01 | 0.930 -> 0.914 | not demonstrated |
| ea_i50_x10 | 172 | 172 | -1.3 % [-2.2, +0.2] | 0.0725 | 0.0064 | +0.00 | 0/20 | 1.15 -> 1.27 | 0.848 -> 0.859 | equivalent |
| ea_i50_x20 | 98 | 97 | -1.0 % [-1.6, -0.7] | 0.0068 | 0.0785 | +0.00 | 0/20 | 0.81 -> 0.94 | 0.733 -> 0.764 | not demonstrated |
| ea_i50_x30 | 67 | 68 | -0.6 % [-1.5, +0.2] | 0.1327 | 1.0000 | +0.00 | 0/20 | 0.71 -> 0.84 | 0.670 -> 0.699 | not demonstrated |

## EA: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 503 | 486 | -5.8 % [-8.1, -2.0] | 0.0023 | 0.7021 | +0.00 | 0/20 | 7.31 -> 7.58 | 0.991 -> 0.985 | not demonstrated |
| ea_i100_x5 | 272 | 270 | -0.3 % [-1.5, +0.3] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.87 -> 1.95 | 0.931 -> 0.930 | equivalent |
| ea_i100_x10 | 171 | 170 | -0.3 % [-0.8, +0.0] | 0.6206 | 0.0000 | +0.00 | 0/20 | 1.18 -> 1.23 | 0.857 -> 0.863 | equivalent |
| ea_i100_x20 | 95 | 93 | -1.7 % [-2.5, -0.6] | 0.0027 | 0.0000 | +0.00 | 0/20 | 0.85 -> 0.92 | 0.740 -> 0.753 | equivalent |
| ea_i100_x30 | 64 | 63 | -3.0 % [-4.5, -1.6] | 0.0001 | 0.0055 | +0.00 | 0/20 | 0.76 -> 0.85 | 0.684 -> 0.709 | equivalent |
| ea_i75_x1 | 494 | 486 | -3.6 % [-5.7, -1.5] | 0.0027 | 0.1893 | +0.00 | 0/20 | 7.29 -> 7.59 | 0.990 -> 0.985 | not demonstrated |
| ea_i75_x5 | 270 | 268 | -0.8 % [-1.5, +0.2] | 0.9819 | 0.0000 | +0.00 | 0/20 | 1.85 -> 1.95 | 0.930 -> 0.930 | equivalent |
| ea_i75_x10 | 174 | 173 | -0.2 % [-1.5, +0.3] | 0.9093 | 0.0000 | +0.00 | 0/20 | 1.16 -> 1.23 | 0.858 -> 0.868 | equivalent |
| ea_i75_x20 | 97 | 96 | -0.5 % [-1.1, -0.0] | 0.0616 | 0.0000 | +0.00 | 0/20 | 0.82 -> 0.89 | 0.734 -> 0.755 | equivalent |
| ea_i75_x30 | 66 | 66 | -0.9 % [-1.6, -0.1] | 0.0616 | 0.0017 | +0.00 | 0/20 | 0.73 -> 0.80 | 0.674 -> 0.706 | equivalent |
| ea_i50_x1 | 500 | 497 | -1.7 % [-3.2, +0.1] | 0.2949 | 0.0020 | +0.00 | 0/20 | 7.28 -> 7.55 | 0.990 -> 0.986 | equivalent |
| ea_i50_x5 | 272 | 273 | -0.1 % [-0.9, +0.5] | 1.0000 | 0.0001 | +0.00 | 0/20 | 1.84 -> 1.93 | 0.930 -> 0.930 | equivalent |
| ea_i50_x10 | 172 | 174 | +0.8 % [+0.3, +0.9] | 0.7386 | 0.0000 | +0.00 | 0/20 | 1.15 -> 1.21 | 0.848 -> 0.859 | equivalent |
| ea_i50_x20 | 98 | 98 | +0.1 % [-0.3, +0.3] | 1.0000 | 0.0000 | +0.00 | 0/20 | 0.81 -> 0.86 | 0.733 -> 0.753 | equivalent |
| ea_i50_x30 | 67 | 68 | +0.4 % [-0.0, +0.8] | 0.4366 | 0.0000 | +0.00 | 0/20 | 0.71 -> 0.77 | 0.670 -> 0.708 | equivalent |

## EA: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 503 | 541 | +6.3 % [+3.1, +8.6] | 0.0007 | 1.0000 | +0.00 | 0/20 | 7.31 -> 7.43 | 0.991 -> 0.992 | not demonstrated |
| ea_i100_x5 | 272 | 345 | +26.1 % [+23.0, +29.3] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.87 -> 1.89 | 0.931 -> 0.954 | SDN wins |
| ea_i100_x10 | 171 | 236 | +37.0 % [+0.0, +39.9] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.18 -> 1.18 | 0.857 -> 0.906 | SDN wins |
| ea_i100_x20 | 95 | 139 | +46.1 % [+41.5, +47.4] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.85 -> 0.86 | 0.740 -> 0.828 | SDN wins |
| ea_i100_x30 | 64 | 94 | +46.1 % [+0.0, +47.4] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.76 -> 0.77 | 0.684 -> 0.782 | SDN wins |
| ea_i75_x1 | 494 | 541 | +8.4 % [+1.7, +9.8] | 0.0007 | 1.0000 | +0.00 | 0/20 | 7.29 -> 7.35 | 0.990 -> 0.991 | not demonstrated |
| ea_i75_x5 | 270 | 348 | +28.1 % [+26.4, +29.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.85 -> 1.88 | 0.930 -> 0.955 | SDN wins |
| ea_i75_x10 | 174 | 239 | +32.6 % [+0.0, +38.2] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.16 -> 1.17 | 0.858 -> 0.902 | SDN wins |
| ea_i75_x20 | 97 | 141 | +43.7 % [+42.7, +45.2] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.82 -> 0.83 | 0.734 -> 0.824 | SDN wins |
| ea_i75_x30 | 66 | 97 | +44.9 % [+0.0, +47.5] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.73 -> 0.74 | 0.674 -> 0.772 | SDN wins |
| ea_i50_x1 | 500 | 540 | +7.2 % [+3.1, +8.1] | 0.0007 | 1.0000 | +0.00 | 0/20 | 7.28 -> 7.32 | 0.990 -> 0.991 | not demonstrated |
| ea_i50_x5 | 272 | 350 | +28.4 % [+23.5, +29.6] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.84 -> 1.87 | 0.930 -> 0.956 | SDN wins |
| ea_i50_x10 | 172 | 240 | +36.0 % [+0.0, +40.1] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.15 -> 1.15 | 0.848 -> 0.903 | SDN wins |
| ea_i50_x20 | 98 | 145 | +47.4 % [+45.3, +49.0] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.81 -> 0.82 | 0.733 -> 0.825 | SDN wins |
| ea_i50_x30 | 67 | 101 | +48.7 % [+0.0, +50.6] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.71 -> 0.71 | 0.670 -> 0.772 | SDN wins |

## EB: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 293 | 290 | +0.0 % [-2.9, +7.0] | 1.0000 | 0.8566 | -0.04 | 0/20 | 4.62 -> 4.93 | 0.937 -> 0.937 | not demonstrated |
| eb_grid25_x5 | 167 | 177 | +0.3 % [-2.6, +7.0] | 1.0000 | 1.0000 | -0.03 | 0/20 | 2.47 -> 2.66 | 0.851 -> 0.863 | not demonstrated |
| eb_grid25_x10 | 96 | 98 | +0.0 % [-7.3, +11.1] | 1.0000 | 1.0000 | -0.21 | 0/20 | 1.89 -> 2.03 | 0.785 -> 0.798 | not demonstrated |
| eb_rand25lo_x2 | 432 | 335 | -18.7 % [-23.9, -11.0] | 0.0038 | 1.0000 | -0.11 | 0/20 | 3.90 -> 4.40 | 0.989 -> 0.960 | SDN loses |
| eb_rand25lo_x5 | 335 | 203 | -28.0 % [-39.8, -24.5] | 0.0007 | 1.0000 | -0.05 | 0/20 | 1.82 -> 2.12 | 0.966 -> 0.893 | SDN loses |
| eb_rand25lo_x10 | 222 | 151 | -24.7 % [-34.4, -9.6] | 0.0057 | 1.0000 | -0.04 | 0/20 | 1.18 -> 1.33 | 0.920 -> 0.868 | SDN loses |
| eb_rand25hi_x2 | 375 | 319 | -12.8 % [-21.1, -0.6] | 0.0320 | 1.0000 | -0.08 | 0/20 | 4.03 -> 4.38 | 0.974 -> 0.955 | SDN loses |
| eb_rand25hi_x5 | 242 | 183 | -23.1 % [-29.4, -13.1] | 0.0008 | 1.0000 | -0.07 | 0/20 | 1.97 -> 2.19 | 0.923 -> 0.890 | SDN loses |
| eb_rand25hi_x10 | 151 | 113 | -27.8 % [-31.7, -22.7] | 0.0001 | 1.0000 | -0.05 | 0/20 | 1.35 -> 1.55 | 0.875 -> 0.796 | SDN loses |
| eb_rand50hi_x2 | 220 | 208 | -10.4 % [-15.3, -1.7] | 0.0499 | 1.0000 | -0.14 | 0/20 | 4.66 -> 5.04 | 0.918 -> 0.905 | SDN loses |
| eb_rand50hi_x5 | 105 | 105 | -10.0 % [-23.0, +0.0] | 0.0671 | 1.0000 | -0.10 | 0/20 | 2.62 -> 2.83 | 0.780 -> 0.764 | not demonstrated |
| eb_rand50hi_x10 | 53 | 48 | -3.9 % [-11.6, +0.0] | 0.0671 | 1.0000 | -0.16 | 1/20 | 2.33 -> 2.46 | 0.693 -> 0.691 | not demonstrated |

## EB: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 293 | 290 | +0.0 % [-2.9, +7.0] | 1.0000 | 0.8566 | -0.04 | 0/20 | 4.62 -> 4.93 | 0.937 -> 0.937 | not demonstrated |
| eb_grid25_x5 | 167 | 177 | +0.3 % [-2.6, +7.0] | 1.0000 | 1.0000 | -0.03 | 0/20 | 2.47 -> 2.66 | 0.851 -> 0.863 | not demonstrated |
| eb_grid25_x10 | 96 | 98 | +0.0 % [-7.3, +11.1] | 1.0000 | 1.0000 | -0.21 | 0/20 | 1.89 -> 2.03 | 0.785 -> 0.798 | not demonstrated |
| eb_rand25lo_x2 | 432 | 335 | -18.7 % [-23.9, -11.0] | 0.0038 | 1.0000 | -0.11 | 0/20 | 3.90 -> 4.40 | 0.989 -> 0.960 | SDN loses |
| eb_rand25lo_x5 | 335 | 203 | -28.0 % [-39.8, -24.5] | 0.0007 | 1.0000 | -0.05 | 0/20 | 1.82 -> 2.12 | 0.966 -> 0.893 | SDN loses |
| eb_rand25lo_x10 | 222 | 151 | -24.7 % [-34.4, -9.6] | 0.0057 | 1.0000 | -0.04 | 0/20 | 1.18 -> 1.33 | 0.920 -> 0.868 | SDN loses |
| eb_rand25hi_x2 | 375 | 319 | -12.8 % [-21.1, -0.6] | 0.0320 | 1.0000 | -0.08 | 0/20 | 4.03 -> 4.38 | 0.974 -> 0.955 | SDN loses |
| eb_rand25hi_x5 | 242 | 183 | -23.1 % [-29.4, -13.1] | 0.0008 | 1.0000 | -0.07 | 0/20 | 1.97 -> 2.19 | 0.923 -> 0.890 | SDN loses |
| eb_rand25hi_x10 | 151 | 113 | -27.8 % [-31.7, -22.7] | 0.0001 | 1.0000 | -0.05 | 0/20 | 1.35 -> 1.55 | 0.875 -> 0.796 | SDN loses |
| eb_rand50hi_x2 | 220 | 208 | -10.4 % [-15.3, -1.7] | 0.0483 | 1.0000 | -0.14 | 0/20 | 4.66 -> 5.04 | 0.918 -> 0.905 | SDN loses |
| eb_rand50hi_x5 | 105 | 105 | -10.0 % [-23.0, +0.0] | 0.0600 | 1.0000 | -0.10 | 0/20 | 2.62 -> 2.83 | 0.780 -> 0.764 | not demonstrated |
| eb_rand50hi_x10 | 53 | 48 | -4.5 % [-17.7, +0.0] | 0.0483 | 1.0000 | -0.13 | 1/20 | 2.33 -> 2.46 | 0.693 -> 0.692 | not demonstrated |

## EB: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 293 | 316 | +7.8 % [+0.3, +14.8] | 0.0050 | 1.0000 | +0.00 | 0/20 | 4.62 -> 4.74 | 0.937 -> 0.949 | not demonstrated |
| eb_grid25_x5 | 167 | 191 | +13.8 % [+3.6, +22.6] | 0.0037 | 1.0000 | +0.00 | 0/20 | 2.47 -> 2.50 | 0.851 -> 0.871 | SDN wins |
| eb_grid25_x10 | 96 | 108 | +10.2 % [+4.3, +16.2] | 0.0013 | 1.0000 | +0.00 | 0/20 | 1.89 -> 1.85 | 0.785 -> 0.797 | SDN wins |
| eb_rand25lo_x2 | 432 | 427 | +0.0 % [-5.3, +0.3] | 0.6763 | 0.6935 | +0.00 | 0/20 | 3.90 -> 4.01 | 0.989 -> 0.985 | not demonstrated |
| eb_rand25lo_x5 | 335 | 332 | +0.0 % [-0.5, +0.0] | 0.8361 | 0.2699 | +0.00 | 0/20 | 1.82 -> 1.85 | 0.966 -> 0.963 | not demonstrated |
| eb_rand25lo_x10 | 222 | 204 | -1.1 % [-5.5, +0.1] | 0.5232 | 0.4429 | +0.00 | 0/20 | 1.18 -> 1.19 | 0.920 -> 0.912 | not demonstrated |
| eb_rand25hi_x2 | 375 | 349 | -4.4 % [-9.7, +3.6] | 0.7825 | 1.0000 | -0.08 | 0/20 | 4.03 -> 4.31 | 0.974 -> 0.970 | not demonstrated |
| eb_rand25hi_x5 | 242 | 233 | -5.3 % [-13.2, +2.2] | 0.7825 | 1.0000 | +0.00 | 0/20 | 1.97 -> 2.05 | 0.923 -> 0.934 | not demonstrated |
| eb_rand25hi_x10 | 151 | 148 | -3.4 % [-12.1, +1.8] | 0.5838 | 1.0000 | +0.00 | 0/20 | 1.35 -> 1.38 | 0.875 -> 0.860 | not demonstrated |
| eb_rand50hi_x2 | 220 | 228 | +0.6 % [-0.8, +6.2] | 0.8361 | 0.9110 | -0.03 | 0/20 | 4.66 -> 4.78 | 0.918 -> 0.921 | not demonstrated |
| eb_rand50hi_x5 | 105 | 112 | +3.8 % [+0.0, +13.2] | 0.5232 | 1.0000 | -0.01 | 0/20 | 2.62 -> 2.63 | 0.780 -> 0.790 | not demonstrated |
| eb_rand50hi_x10 | 53 | 53 | +0.0 % [+0.0, +3.7] | 0.3516 | 1.0000 | +0.00 | 1/20 | 2.33 -> 2.38 | 0.693 -> 0.694 | not demonstrated |

## EB: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 293 | 326 | +16.2 % [+3.9, +21.1] | 0.0002 | 1.0000 | +0.00 | 0/20 | 4.62 -> 4.93 | 0.937 -> 0.949 | SDN wins |
| eb_grid25_x5 | 167 | 203 | +21.0 % [+14.9, +33.8] | 0.0000 | 1.0000 | -0.02 | 0/20 | 2.47 -> 2.58 | 0.851 -> 0.887 | SDN wins |
| eb_grid25_x10 | 96 | 120 | +22.8 % [+17.1, +33.7] | 0.0000 | 1.0000 | -0.09 | 0/20 | 1.89 -> 2.02 | 0.785 -> 0.824 | SDN wins |
| eb_rand25lo_x2 | 432 | 463 | +5.0 % [+0.0, +7.7] | 0.0037 | 1.0000 | +0.00 | 0/20 | 3.90 -> 3.96 | 0.989 -> 0.990 | not demonstrated |
| eb_rand25lo_x5 | 335 | 342 | +0.0 % [+0.0, +11.0] | 0.0186 | 1.0000 | +0.00 | 0/20 | 1.82 -> 1.84 | 0.966 -> 0.966 | not demonstrated |
| eb_rand25lo_x10 | 222 | 224 | +0.5 % [+0.0, +14.3] | 0.0098 | 1.0000 | +0.00 | 0/20 | 1.18 -> 1.18 | 0.920 -> 0.921 | not demonstrated |
| eb_rand25hi_x2 | 375 | 423 | +13.1 % [+9.1, +15.1] | 0.0001 | 1.0000 | +0.00 | 0/20 | 4.03 -> 4.14 | 0.974 -> 0.981 | SDN wins |
| eb_rand25hi_x5 | 242 | 293 | +15.2 % [+7.6, +26.9] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.97 -> 2.02 | 0.923 -> 0.946 | SDN wins |
| eb_rand25hi_x10 | 151 | 195 | +26.3 % [+12.8, +35.8] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.35 -> 1.37 | 0.875 -> 0.903 | SDN wins |
| eb_rand50hi_x2 | 220 | 264 | +15.8 % [+7.5, +24.3] | 0.0000 | 1.0000 | -0.00 | 0/20 | 4.66 -> 4.87 | 0.918 -> 0.929 | SDN wins |
| eb_rand50hi_x5 | 105 | 150 | +20.4 % [+15.9, +38.4] | 0.0000 | 1.0000 | -0.01 | 0/20 | 2.62 -> 2.71 | 0.780 -> 0.838 | SDN wins |
| eb_rand50hi_x10 | 53 | 63 | +20.8 % [+8.5, +29.4] | 0.0007 | 1.0000 | -0.27 | 1/20 | 2.33 -> 2.66 | 0.693 -> 0.749 | SDN wins |

## EB2: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 192 | 168 | -3.6 % [-14.5, +0.0] | 0.2404 | 1.0000 | -0.19 | 0/20 | 5.03 -> 5.37 | 0.866 -> 0.837 | not demonstrated |
| eb2_rand50sp_x5 | 92 | 83 | -4.3 % [-25.3, +0.0] | 0.1938 | 1.0000 | -0.06 | 0/20 | 2.96 -> 3.28 | 0.728 -> 0.689 | not demonstrated |
| eb2_rand50sp_x10 | 38 | 35 | -1.5 % [-10.1, +0.0] | 0.2404 | 1.0000 | -0.25 | 1/20 | 2.84 -> 3.51 | 0.633 -> 0.591 | not demonstrated |
| eb2_rand50dn_x2 | 292 | 259 | -10.0 % [-14.8, -2.0] | 0.0061 | 1.0000 | -0.10 | 0/20 | 4.41 -> 4.87 | 0.962 -> 0.947 | not demonstrated |
| eb2_rand50dn_x5 | 171 | 152 | -9.0 % [-17.2, -0.5] | 0.1938 | 1.0000 | -0.09 | 0/20 | 2.27 -> 2.58 | 0.885 -> 0.868 | not demonstrated |
| eb2_rand50dn_x10 | 96 | 74 | -18.4 % [-28.5, -3.9] | 0.0278 | 1.0000 | -0.15 | 0/20 | 1.71 -> 2.02 | 0.824 -> 0.796 | SDN loses |

## EB2: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 192 | 168 | -3.6 % [-14.5, +0.0] | 0.2404 | 1.0000 | -0.19 | 0/20 | 5.03 -> 5.37 | 0.866 -> 0.837 | not demonstrated |
| eb2_rand50sp_x5 | 92 | 83 | -4.3 % [-25.3, +0.0] | 0.1938 | 1.0000 | -0.06 | 0/20 | 2.96 -> 3.28 | 0.728 -> 0.689 | not demonstrated |
| eb2_rand50sp_x10 | 38 | 36 | -3.5 % [-8.3, +0.0] | 0.2404 | 1.0000 | -0.56 | 1/20 | 2.84 -> 3.45 | 0.633 -> 0.615 | not demonstrated |
| eb2_rand50dn_x2 | 292 | 259 | -10.0 % [-14.8, -2.0] | 0.0061 | 1.0000 | -0.10 | 0/20 | 4.41 -> 4.87 | 0.962 -> 0.947 | not demonstrated |
| eb2_rand50dn_x5 | 171 | 152 | -9.0 % [-17.2, -0.5] | 0.1938 | 1.0000 | -0.09 | 0/20 | 2.27 -> 2.58 | 0.885 -> 0.868 | not demonstrated |
| eb2_rand50dn_x10 | 96 | 74 | -18.4 % [-28.5, -3.9] | 0.0278 | 1.0000 | -0.15 | 0/20 | 1.71 -> 2.02 | 0.824 -> 0.796 | SDN loses |

## EB2: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 192 | 204 | +1.6 % [+0.0, +10.0] | 0.0044 | 1.0000 | +0.00 | 0/20 | 5.03 -> 5.06 | 0.866 -> 0.885 | not demonstrated |
| eb2_rand50sp_x5 | 92 | 102 | +0.4 % [+0.0, +4.4] | 0.7505 | 0.2640 | +0.00 | 0/20 | 2.96 -> 2.95 | 0.728 -> 0.746 | not demonstrated |
| eb2_rand50sp_x10 | 38 | 39 | +0.0 % [+0.0, +1.7] | 1.0000 | 0.1821 | +0.00 | 1/20 | 2.84 -> 2.82 | 0.633 -> 0.614 | not demonstrated |
| eb2_rand50dn_x2 | 292 | 304 | +1.2 % [-7.1, +6.5] | 1.0000 | 0.2242 | +0.00 | 0/20 | 4.41 -> 4.61 | 0.962 -> 0.962 | not demonstrated |
| eb2_rand50dn_x5 | 171 | 179 | +3.4 % [-1.8, +10.2] | 0.3010 | 1.0000 | -0.00 | 0/20 | 2.27 -> 2.31 | 0.885 -> 0.896 | not demonstrated |
| eb2_rand50dn_x10 | 96 | 99 | +0.0 % [-0.9, +6.7] | 0.7505 | 0.5793 | +0.00 | 0/20 | 1.71 -> 1.71 | 0.824 -> 0.827 | not demonstrated |

## EB2: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 192 | 221 | +23.5 % [+10.7, +31.1] | 0.0000 | 1.0000 | -0.03 | 0/20 | 5.03 -> 5.20 | 0.866 -> 0.885 | SDN wins |
| eb2_rand50sp_x5 | 92 | 118 | +28.0 % [+6.9, +35.3] | 0.0000 | 1.0000 | -0.01 | 0/20 | 2.96 -> 3.05 | 0.728 -> 0.762 | SDN wins |
| eb2_rand50sp_x10 | 38 | 42 | +14.2 % [+5.7, +29.1] | 0.0007 | 1.0000 | -0.16 | 1/20 | 2.84 -> 3.07 | 0.633 -> 0.668 | SDN wins |
| eb2_rand50dn_x2 | 292 | 345 | +14.0 % [+9.5, +19.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 4.41 -> 4.58 | 0.962 -> 0.969 | SDN wins |
| eb2_rand50dn_x5 | 171 | 218 | +25.0 % [+18.0, +44.2] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.27 -> 2.34 | 0.885 -> 0.917 | SDN wins |
| eb2_rand50dn_x10 | 96 | 120 | +24.8 % [+7.4, +28.8] | 0.0001 | 1.0000 | -0.01 | 0/20 | 1.71 -> 1.80 | 0.824 -> 0.847 | SDN wins |

## EC: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 254 | 242 | -5.1 % [-7.7, -2.4] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.97 -> 2.14 | 0.930 -> 0.922 | not demonstrated |
| ec_r90_x10 | 156 | 152 | -4.1 % [-5.6, -2.2] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.26 -> 1.41 | 0.847 -> 0.840 | not demonstrated |
| ec_r70_x5 | 215 | 209 | -6.6 % [-12.4, +1.2] | 0.0385 | 1.0000 | +0.00 | 0/20 | 2.35 -> 2.56 | 0.924 -> 0.908 | not demonstrated |
| ec_r70_x10 | 133 | 129 | -6.0 % [-11.5, -0.5] | 0.0385 | 1.0000 | +0.00 | 0/20 | 1.57 -> 1.80 | 0.859 -> 0.857 | not demonstrated |

## EC: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 254 | 242 | -4.9 % [-7.2, -2.3] | 0.0021 | 1.0000 | +0.00 | 0/20 | 1.97 -> 2.14 | 0.930 -> 0.922 | not demonstrated |
| ec_r90_x10 | 156 | 152 | -4.1 % [-5.6, -2.2] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.26 -> 1.41 | 0.847 -> 0.842 | not demonstrated |
| ec_r70_x5 | 215 | 209 | -6.6 % [-12.4, +1.2] | 0.0385 | 1.0000 | +0.00 | 0/20 | 2.35 -> 2.56 | 0.924 -> 0.908 | not demonstrated |
| ec_r70_x10 | 133 | 129 | -6.0 % [-11.5, -0.5] | 0.0385 | 1.0000 | +0.00 | 0/20 | 1.57 -> 1.80 | 0.859 -> 0.857 | not demonstrated |

## EC: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 254 | 255 | +0.4 % [-1.6, +1.3] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.97 -> 2.09 | 0.930 -> 0.934 | equivalent |
| ec_r90_x10 | 156 | 155 | -1.0 % [-1.5, +0.3] | 0.3820 | 0.0001 | +0.00 | 0/20 | 1.26 -> 1.34 | 0.847 -> 0.852 | equivalent |
| ec_r70_x5 | 215 | 216 | +0.2 % [-2.9, +1.4] | 1.0000 | 0.0037 | +0.00 | 0/20 | 2.35 -> 2.46 | 0.924 -> 0.923 | equivalent |
| ec_r70_x10 | 133 | 135 | -0.0 % [-3.0, +4.1] | 1.0000 | 0.0266 | +0.00 | 0/20 | 1.57 -> 1.71 | 0.859 -> 0.867 | equivalent |

## EC: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 254 | 316 | +23.0 % [+12.4, +25.3] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.97 -> 2.00 | 0.930 -> 0.949 | SDN wins |
| ec_r90_x10 | 156 | 215 | +31.9 % [+11.6, +39.5] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.26 -> 1.27 | 0.847 -> 0.895 | SDN wins |
| ec_r70_x5 | 215 | 259 | +15.8 % [+1.6, +21.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.35 -> 2.39 | 0.924 -> 0.940 | SDN wins |
| ec_r70_x10 | 133 | 167 | +21.2 % [+14.2, +25.5] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.57 -> 1.60 | 0.859 -> 0.893 | SDN wins |

## ED: jain vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 245 | 178 | -21.8 % [-28.0, -9.8] | 0.0000 | 1.0000 | -0.02 | 0/20 | 1.09 -> 1.28 | 0.896 -> 0.851 | SDN loses |
| ed_rep_x10 | 246 | 191 | -23.8 % [-38.4, -14.3] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.11 -> 1.42 | 0.922 -> 0.879 | SDN loses |
| ed_once_x20 | 143 | 98 | -13.1 % [-30.3, -6.7] | 0.0000 | 1.0000 | -0.01 | 0/20 | 0.80 -> 1.01 | 0.808 -> 0.747 | SDN loses |
| ed_rep_x20 | 143 | 112 | -20.9 % [-30.3, -8.6] | 0.0000 | 1.0000 | -0.21 | 0/20 | 0.81 -> 1.08 | 0.856 -> 0.821 | SDN loses |

## ED: dnh vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 245 | 178 | -21.8 % [-28.0, -9.8] | 0.0000 | 1.0000 | -0.02 | 0/20 | 1.09 -> 1.28 | 0.896 -> 0.851 | SDN loses |
| ed_rep_x10 | 246 | 191 | -23.8 % [-38.4, -14.3] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.11 -> 1.42 | 0.922 -> 0.879 | SDN loses |
| ed_once_x20 | 143 | 99 | -9.7 % [-29.6, -6.2] | 0.0000 | 1.0000 | -0.01 | 0/20 | 0.80 -> 1.01 | 0.808 -> 0.751 | not demonstrated |
| ed_rep_x20 | 143 | 110 | -20.9 % [-30.3, -8.6] | 0.0000 | 1.0000 | -0.22 | 0/20 | 0.81 -> 1.12 | 0.856 -> 0.825 | SDN loses |

## ED: fixed vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 245 | 247 | -0.8 % [-1.3, +1.4] | 0.7562 | 0.0160 | -0.01 | 0/20 | 1.09 -> 1.18 | 0.896 -> 0.904 | equivalent |
| ed_rep_x10 | 246 | 240 | -1.8 % [-3.4, -0.1] | 0.0292 | 0.0160 | -0.05 | 0/20 | 1.11 -> 1.25 | 0.922 -> 0.930 | equivalent |
| ed_once_x20 | 143 | 139 | -1.9 % [-2.6, -0.7] | 0.0292 | 0.0160 | -0.00 | 0/20 | 0.80 -> 0.89 | 0.808 -> 0.831 | equivalent |
| ed_rep_x20 | 143 | 139 | -2.1 % [-3.7, -0.8] | 0.0292 | 0.0014 | -0.05 | 0/20 | 0.81 -> 0.93 | 0.856 -> 0.879 | equivalent |

## ED: energy vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 245 | 245 | +0.0 % [+0.0, +0.5] | 0.2661 | 0.1448 | +0.00 | 0/20 | 1.09 -> 1.10 | 0.896 -> 0.902 | not demonstrated |
| ed_rep_x10 | 246 | 297 | +20.6 % [+0.0, +24.0] | 0.0015 | 1.0000 | +0.00 | 0/20 | 1.11 -> 1.12 | 0.922 -> 0.947 | SDN wins |
| ed_once_x20 | 143 | 143 | +0.6 % [+0.0, +20.9] | 0.0257 | 1.0000 | +0.00 | 0/20 | 0.80 -> 0.81 | 0.808 -> 0.823 | not demonstrated |
| ed_rep_x20 | 143 | 182 | +28.4 % [+25.6, +37.0] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.81 -> 0.82 | 0.856 -> 0.904 | SDN wins |

## EE: jain vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 213 | 220 | +0.7 % [-2.2, +4.8] | 0.6600 | 0.1710 | +0.05 | 0/20 | 11.83 -> 11.57 | 0.820 -> 0.827 | not demonstrated |
| ee_kill1_x10 | 67 | 67 | +0.1 % [-1.7, +2.8] | 0.6600 | 0.0005 | +0.11 | 0/20 | 2.49 -> 2.39 | 0.577 -> 0.575 | equivalent |
| ee_kill2_x1 | 210 | 199 | -5.6 % [-18.7, +0.0] | 0.0229 | 1.0000 | -1.88 | 0/20 | 11.88 -> 13.09 | 0.827 -> 0.817 | not demonstrated |
| ee_kill2_x10 | 159 | 103 | -33.0 % [-55.2, -15.4] | 0.0000 | 1.0000 | -5.03 | 0/20 | 1.76 -> 2.42 | 0.847 -> 0.814 | SDN loses |

## EE: dnh vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 213 | 220 | +0.7 % [-2.2, +4.8] | 0.6600 | 0.1710 | +0.05 | 0/20 | 11.83 -> 11.57 | 0.820 -> 0.827 | not demonstrated |
| ee_kill1_x10 | 67 | 67 | +0.1 % [-1.7, +2.8] | 0.6600 | 0.0005 | +0.11 | 0/20 | 2.49 -> 2.39 | 0.577 -> 0.575 | equivalent |
| ee_kill2_x1 | 210 | 199 | -5.6 % [-18.7, +0.0] | 0.0229 | 1.0000 | -1.88 | 0/20 | 11.88 -> 13.09 | 0.827 -> 0.817 | not demonstrated |
| ee_kill2_x10 | 159 | 103 | -33.0 % [-55.2, -15.4] | 0.0000 | 1.0000 | -5.03 | 0/20 | 1.76 -> 2.42 | 0.847 -> 0.814 | SDN loses |

## EE: fixed vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 213 | 217 | +0.0 % [-1.6, +2.8] | 1.0000 | 0.0071 | -0.00 | 0/20 | 11.83 -> 11.51 | 0.820 -> 0.828 | equivalent |
| ee_kill1_x10 | 67 | 66 | +0.0 % [-0.4, +0.0] | 1.0000 | 0.0000 | -0.00 | 0/20 | 2.49 -> 2.46 | 0.577 -> 0.577 | equivalent |
| ee_kill2_x1 | 210 | 210 | +0.0 % [+0.0, +0.0] | 1.0000 | 0.0006 | -0.21 | 0/20 | 11.88 -> 11.91 | 0.827 -> 0.838 | equivalent |
| ee_kill2_x10 | 159 | 149 | -0.6 % [-9.1, +0.0] | 0.0098 | 0.5365 | -0.13 | 0/20 | 1.76 -> 1.82 | 0.847 -> 0.837 | not demonstrated |

## EE: energy vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 213 | 217 | +0.0 % [-1.1, +1.7] | 1.0000 | 0.0085 | -0.03 | 0/20 | 11.83 -> 11.89 | 0.820 -> 0.822 | equivalent |
| ee_kill1_x10 | 67 | 67 | +0.0 % [-1.6, +0.1] | 1.0000 | 0.0000 | +0.00 | 0/20 | 2.49 -> 2.40 | 0.577 -> 0.591 | equivalent |
| ee_kill2_x1 | 210 | 211 | +0.0 % [+0.0, +0.9] | 0.9297 | 0.0001 | -0.06 | 0/20 | 11.88 -> 12.00 | 0.827 -> 0.832 | equivalent |
| ee_kill2_x10 | 159 | 156 | +0.0 % [-2.4, +0.3] | 1.0000 | 0.0007 | -0.04 | 0/20 | 1.76 -> 1.76 | 0.847 -> 0.863 | equivalent |

## EF: jain vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 530 | 528 | -1.6 % [-6.1, +1.0] | 0.4304 | 0.1231 | +0.00 | 0/20 | 7.04 -> 7.15 | 0.990 -> 0.986 | not demonstrated |
| ef_ctrl_x10 | 173 | 180 | +3.4 % [+1.1, +6.7] | 0.0020 | 0.1305 | +0.00 | 0/20 | 1.15 -> 1.17 | 0.852 -> 0.872 | not demonstrated |

## EF: dnh vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 530 | 528 | -1.6 % [-6.1, +1.0] | 0.4304 | 0.1231 | +0.00 | 0/20 | 7.04 -> 7.15 | 0.990 -> 0.986 | not demonstrated |
| ef_ctrl_x10 | 173 | 180 | +3.4 % [+1.1, +6.7] | 0.0020 | 0.1305 | +0.00 | 0/20 | 1.15 -> 1.17 | 0.852 -> 0.872 | not demonstrated |

## EF: fixed vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 530 | 533 | +0.3 % [-4.3, +2.6] | 0.9273 | 0.0068 | +0.00 | 0/20 | 7.04 -> 7.14 | 0.990 -> 0.988 | equivalent |
| ef_ctrl_x10 | 173 | 175 | +0.0 % [+0.0, +0.7] | 0.2949 | 0.0000 | +0.00 | 0/20 | 1.15 -> 1.16 | 0.852 -> 0.859 | equivalent |

## EF: energy vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 530 | 587 | +8.0 % [+0.0, +17.0] | 0.0017 | 1.0000 | +0.00 | 0/20 | 7.04 -> 7.03 | 0.990 -> 0.994 | not demonstrated |
| ef_ctrl_x10 | 173 | 241 | +37.4 % [+0.0, +43.5] | 0.0017 | 1.0000 | +0.00 | 0/20 | 1.15 -> 1.15 | 0.852 -> 0.904 | SDN wins |

## EX: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 101 | 97 | -4.1 % [-5.3, -3.2] | 0.0000 | 0.7825 | +0.00 | 0/20 | 1.60 -> 1.87 | 0.744 -> 0.746 | not demonstrated |
| ex_i100_x30 | 33 | 31 | -15.8 % [-31.0, -5.4] | 0.0018 | 0.9932 | -0.28 | 0/20 | 1.32 -> 1.89 | 0.610 -> 0.684 | SDN loses |
| ex_i50_x10 | 104 | 103 | -1.6 % [-3.5, -0.3] | 0.0018 | 0.7825 | -0.00 | 0/20 | 1.53 -> 1.79 | 0.739 -> 0.764 | not demonstrated |
| ex_i50_x30 | 36 | 36 | -1.2 % [-2.1, -0.3] | 0.0018 | 0.1517 | -0.04 | 0/20 | 1.13 -> 1.42 | 0.568 -> 0.629 | not demonstrated |

## EX: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 101 | 97 | -4.1 % [-5.3, -3.2] | 0.0000 | 0.7825 | +0.00 | 0/20 | 1.60 -> 1.87 | 0.744 -> 0.746 | not demonstrated |
| ex_i100_x30 | 33 | 45 | +23.3 % [-6.5, +36.1] | 0.1946 | 0.7955 | -0.04 | 0/20 | 1.32 -> 1.63 | 0.610 -> 0.756 | not demonstrated |
| ex_i50_x10 | 104 | 103 | -1.6 % [-3.5, -0.3] | 0.0026 | 0.7825 | -0.00 | 0/20 | 1.53 -> 1.79 | 0.739 -> 0.764 | not demonstrated |
| ex_i50_x30 | 36 | 44 | -0.0 % [-0.6, +1.6] | 0.5706 | 0.1274 | -0.02 | 0/20 | 1.13 -> 1.31 | 0.568 -> 0.678 | not demonstrated |

## EX: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 101 | 100 | -0.7 % [-2.1, -0.3] | 0.0006 | 0.0000 | +0.00 | 0/20 | 1.60 -> 1.71 | 0.744 -> 0.763 | equivalent |
| ex_i100_x30 | 33 | 45 | +15.9 % [-7.4, +39.4] | 0.2691 | 0.7738 | -0.04 | 0/20 | 1.32 -> 1.64 | 0.610 -> 0.754 | not demonstrated |
| ex_i50_x10 | 104 | 103 | +0.0 % [-0.4, +0.5] | 0.8983 | 0.0000 | +0.00 | 0/20 | 1.53 -> 1.64 | 0.739 -> 0.761 | equivalent |
| ex_i50_x30 | 36 | 36 | +0.3 % [-0.1, +0.9] | 0.2691 | 0.0000 | +0.00 | 0/20 | 1.13 -> 1.25 | 0.568 -> 0.617 | equivalent |

## EX: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 101 | 150 | +46.6 % [+0.0, +47.7] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.60 -> 1.61 | 0.744 -> 0.831 | SDN wins |
| ex_i100_x30 | 33 | 49 | +42.3 % [+0.2, +52.6] | 0.0007 | 1.0000 | +0.01 | 0/20 | 1.32 -> 1.33 | 0.610 -> 0.738 | SDN wins |
| ex_i50_x10 | 104 | 153 | +47.2 % [+0.0, +48.9] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.53 -> 1.55 | 0.739 -> 0.827 | SDN wins |
| ex_i50_x30 | 36 | 56 | +50.4 % [+0.0, +57.3] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.13 -> 1.14 | 0.568 -> 0.693 | SDN wins |

## AB: fixedno1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 171 | 168 | -3.5 % [-5.1, -2.2] | 0.0001 | 0.5547 | +0.00 | 0/20 | 1.18 -> 1.30 | 0.857 -> 0.858 | not demonstrated |
| ab_ea_i100_x30 | 64 | 61 | -6.1 % [-7.9, -5.3] | 0.0010 | 1.0000 | -0.00 | 0/20 | 0.76 -> 0.96 | 0.684 -> 0.715 | not demonstrated |
| ab_eb_rand25hi_x5 | 242 | 189 | -20.7 % [-33.0, -9.5] | 0.0010 | 1.0000 | -0.06 | 0/20 | 1.97 -> 2.20 | 0.923 -> 0.897 | SDN loses |
| ab_ec_r70_x10 | 133 | 132 | -2.4 % [-10.5, +0.9] | 0.0637 | 1.0000 | +0.00 | 0/20 | 1.57 -> 1.71 | 0.859 -> 0.868 | not demonstrated |

## AB: fixedno2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 171 | 170 | -0.3 % [-0.8, +0.0] | 0.2660 | 0.0000 | +0.00 | 0/20 | 1.18 -> 1.23 | 0.857 -> 0.863 | equivalent |
| ab_ea_i100_x30 | 64 | 63 | -3.0 % [-4.5, -1.6] | 0.0000 | 0.0055 | +0.00 | 0/20 | 0.76 -> 0.85 | 0.684 -> 0.709 | equivalent |
| ab_eb_rand25hi_x5 | 242 | 238 | -5.3 % [-13.2, +6.0] | 0.6976 | 0.4492 | +0.00 | 0/20 | 1.97 -> 2.05 | 0.923 -> 0.934 | not demonstrated |
| ab_ec_r70_x10 | 133 | 135 | +1.3 % [-3.0, +4.1] | 0.9843 | 0.0441 | -0.01 | 0/20 | 1.57 -> 1.71 | 0.859 -> 0.867 | equivalent |

## AB: fixedno3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 171 | 170 | -0.3 % [-0.8, +0.0] | 0.2660 | 0.0000 | +0.00 | 0/20 | 1.18 -> 1.23 | 0.857 -> 0.863 | equivalent |
| ab_ea_i100_x30 | 64 | 63 | -3.0 % [-4.5, -1.6] | 0.0000 | 0.0055 | +0.00 | 0/20 | 0.76 -> 0.85 | 0.684 -> 0.709 | equivalent |
| ab_eb_rand25hi_x5 | 242 | 233 | -5.3 % [-13.2, +2.2] | 0.4910 | 0.5508 | +0.00 | 0/20 | 1.97 -> 2.05 | 0.923 -> 0.934 | not demonstrated |
| ab_ec_r70_x10 | 133 | 135 | -0.0 % [-3.0, +4.1] | 0.9217 | 0.0532 | +0.00 | 0/20 | 1.57 -> 1.71 | 0.859 -> 0.867 | not demonstrated |

## AB: fixedno4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 171 | 170 | +0.0 % [-1.0, +0.2] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.18 -> 1.23 | 0.857 -> 0.862 | equivalent |
| ab_ea_i100_x30 | 64 | 63 | -2.6 % [-3.4, -1.3] | 0.0183 | 0.0007 | +0.00 | 0/20 | 0.76 -> 0.85 | 0.684 -> 0.712 | equivalent |
| ab_eb_rand25hi_x5 | 242 | 236 | -4.1 % [-13.1, +9.2] | 1.0000 | 0.2853 | +0.00 | 0/20 | 1.97 -> 2.05 | 0.923 -> 0.935 | not demonstrated |
| ab_ec_r70_x10 | 133 | 131 | +0.0 % [-3.7, +6.8] | 1.0000 | 0.1231 | +0.00 | 0/20 | 1.57 -> 1.65 | 0.859 -> 0.865 | not demonstrated |

## AB: fixedno5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 171 | 170 | -0.3 % [-0.8, +0.0] | 0.2660 | 0.0000 | +0.00 | 0/20 | 1.18 -> 1.23 | 0.857 -> 0.863 | equivalent |
| ab_ea_i100_x30 | 64 | 63 | -3.0 % [-4.5, -1.6] | 0.0000 | 0.0055 | +0.00 | 0/20 | 0.76 -> 0.85 | 0.684 -> 0.709 | equivalent |
| ab_eb_rand25hi_x5 | 242 | 233 | -5.3 % [-13.2, +2.2] | 0.4910 | 0.5508 | +0.00 | 0/20 | 1.97 -> 2.05 | 0.923 -> 0.934 | not demonstrated |
| ab_ec_r70_x10 | 133 | 135 | -0.0 % [-3.0, +4.1] | 0.9217 | 0.0532 | +0.00 | 0/20 | 1.57 -> 1.71 | 0.859 -> 0.867 | not demonstrated |

## AB: fixedno6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 171 | 170 | -0.3 % [-0.8, +0.0] | 0.2660 | 0.0000 | +0.00 | 0/20 | 1.18 -> 1.23 | 0.857 -> 0.863 | equivalent |
| ab_ea_i100_x30 | 64 | 63 | -3.0 % [-4.5, -1.6] | 0.0000 | 0.0055 | +0.00 | 0/20 | 0.76 -> 0.85 | 0.684 -> 0.709 | equivalent |
| ab_eb_rand25hi_x5 | 242 | 233 | -5.3 % [-13.2, +2.2] | 0.4910 | 0.5508 | +0.00 | 0/20 | 1.97 -> 2.05 | 0.923 -> 0.934 | not demonstrated |
| ab_ec_r70_x10 | 133 | 135 | -0.0 % [-3.0, +4.1] | 0.9217 | 0.0532 | +0.00 | 0/20 | 1.57 -> 1.71 | 0.859 -> 0.867 | not demonstrated |

## AB: dnhp1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 171 | 170 | +0.0 % [-1.0, +0.2] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.18 -> 1.23 | 0.857 -> 0.862 | equivalent |
| ab_ea_i100_x30 | 64 | 63 | -2.6 % [-3.4, -1.3] | 0.0183 | 0.0007 | +0.00 | 0/20 | 0.76 -> 0.85 | 0.684 -> 0.712 | equivalent |
| ab_eb_rand25hi_x5 | 242 | 241 | -4.1 % [-13.1, +10.3] | 1.0000 | 0.2729 | +0.00 | 0/20 | 1.97 -> 2.05 | 0.923 -> 0.934 | not demonstrated |
| ab_ec_r70_x10 | 133 | 131 | +0.0 % [-6.7, +6.9] | 1.0000 | 0.1231 | +0.00 | 0/20 | 1.57 -> 1.66 | 0.859 -> 0.867 | not demonstrated |

## AB: dnhp2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 171 | 169 | -3.2 % [-5.4, -2.0] | 0.0000 | 0.3537 | +0.00 | 0/20 | 1.18 -> 1.32 | 0.857 -> 0.857 | not demonstrated |
| ab_ea_i100_x30 | 64 | 60 | -6.5 % [-8.6, -5.0] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.76 -> 0.95 | 0.684 -> 0.715 | not demonstrated |
| ab_eb_rand25hi_x5 | 242 | 198 | -17.0 % [-29.4, -9.2] | 0.0002 | 1.0000 | -0.06 | 0/20 | 1.97 -> 2.18 | 0.923 -> 0.891 | SDN loses |
| ab_ec_r70_x10 | 133 | 129 | +0.4 % [-7.7, +3.4] | 0.7012 | 0.5826 | -0.01 | 0/20 | 1.57 -> 1.71 | 0.859 -> 0.869 | not demonstrated |

## AB: dnhp3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 171 | 169 | -3.6 % [-5.4, -2.5] | 0.0000 | 0.4049 | +0.00 | 0/20 | 1.18 -> 1.32 | 0.857 -> 0.857 | not demonstrated |
| ab_ea_i100_x30 | 64 | 60 | -6.9 % [-9.7, -5.7] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.76 -> 0.95 | 0.684 -> 0.715 | not demonstrated |
| ab_eb_rand25hi_x5 | 242 | 183 | -23.1 % [-29.4, -13.1] | 0.0002 | 1.0000 | -0.07 | 0/20 | 1.97 -> 2.19 | 0.923 -> 0.890 | SDN loses |
| ab_ec_r70_x10 | 133 | 129 | -6.0 % [-11.5, -0.5] | 0.0192 | 1.0000 | +0.00 | 0/20 | 1.57 -> 1.80 | 0.859 -> 0.857 | not demonstrated |

## AB: dnhp4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 171 | 168 | -3.8 % [-5.2, -2.7] | 0.0000 | 0.7366 | +0.00 | 0/20 | 1.18 -> 1.32 | 0.857 -> 0.858 | not demonstrated |
| ab_ea_i100_x30 | 64 | 60 | -6.3 % [-7.9, -5.8] | 0.0010 | 1.0000 | -0.00 | 0/20 | 0.76 -> 0.96 | 0.684 -> 0.720 | not demonstrated |
| ab_eb_rand25hi_x5 | 242 | 184 | -26.6 % [-33.0, -9.5] | 0.0010 | 1.0000 | -0.07 | 0/20 | 1.97 -> 2.20 | 0.923 -> 0.892 | SDN loses |
| ab_ec_r70_x10 | 133 | 125 | -12.1 % [-15.3, -5.4] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.57 -> 1.83 | 0.859 -> 0.833 | SDN loses |

## AB: dnhp5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 171 | 169 | -3.6 % [-5.4, -2.5] | 0.0000 | 0.4049 | +0.00 | 0/20 | 1.18 -> 1.32 | 0.857 -> 0.857 | not demonstrated |
| ab_ea_i100_x30 | 64 | 60 | -6.9 % [-9.7, -5.7] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.76 -> 0.95 | 0.684 -> 0.715 | not demonstrated |
| ab_eb_rand25hi_x5 | 242 | 183 | -23.1 % [-29.4, -13.1] | 0.0002 | 1.0000 | -0.07 | 0/20 | 1.97 -> 2.19 | 0.923 -> 0.890 | SDN loses |
| ab_ec_r70_x10 | 133 | 129 | -6.0 % [-11.5, -0.5] | 0.0192 | 1.0000 | +0.00 | 0/20 | 1.57 -> 1.80 | 0.859 -> 0.857 | not demonstrated |

## AB: dnhp6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 171 | 169 | -3.6 % [-5.4, -2.5] | 0.0000 | 0.4049 | +0.00 | 0/20 | 1.18 -> 1.32 | 0.857 -> 0.857 | not demonstrated |
| ab_ea_i100_x30 | 64 | 60 | -6.9 % [-9.7, -5.7] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.76 -> 0.95 | 0.684 -> 0.715 | not demonstrated |
| ab_eb_rand25hi_x5 | 242 | 183 | -23.1 % [-29.4, -13.1] | 0.0002 | 1.0000 | -0.07 | 0/20 | 1.97 -> 2.19 | 0.923 -> 0.890 | SDN loses |
| ab_ec_r70_x10 | 133 | 129 | -6.0 % [-11.5, -0.5] | 0.0192 | 1.0000 | +0.00 | 0/20 | 1.57 -> 1.80 | 0.859 -> 0.857 | not demonstrated |

## AB: energyraw vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 171 | 236 | +36.8 % [+0.0, +40.1] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.18 -> 1.18 | 0.857 -> 0.906 | SDN wins |
| ab_ea_i100_x30 | 64 | 94 | +45.4 % [+0.0, +49.3] | 0.0010 | 1.0000 | +0.00 | 0/20 | 0.76 -> 0.77 | 0.684 -> 0.782 | SDN wins |
| ab_eb_rand25hi_x5 | 242 | 304 | +22.1 % [+10.0, +31.5] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.97 -> 2.00 | 0.923 -> 0.943 | SDN wins |
| ab_ec_r70_x10 | 133 | 174 | +29.1 % [+18.8, +33.9] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.57 -> 1.59 | 0.859 -> 0.897 | SDN wins |

