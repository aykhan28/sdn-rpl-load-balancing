# Phase 2 energy: arm vs base (parameters `ccr4`)

Lifetime to the first client battery; seed-paired; Holm within group and arm. Rule: docs/PHASE2_PLAN.md.

## EA: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 449 | 383 | -12.9 % [-17.5, -7.9] | 0.0003 | 1.0000 | +0.00 | 0/20 | 8.11 -> 8.90 | 0.988 -> 0.974 | SDN loses |
| ea_i100_x5 | 253 | 237 | -6.3 % [-7.7, -3.9] | 0.0009 | 1.0000 | +0.00 | 0/20 | 2.06 -> 2.23 | 0.934 -> 0.918 | not demonstrated |
| ea_i100_x10 | 162 | 160 | -4.9 % [-7.9, -2.9] | 0.0003 | 1.0000 | +0.00 | 0/20 | 1.29 -> 1.45 | 0.876 -> 0.865 | not demonstrated |
| ea_i100_x20 | 92 | 88 | -4.3 % [-7.2, -3.8] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.92 -> 1.10 | 0.762 -> 0.785 | not demonstrated |
| ea_i100_x30 | 62 | 59 | -7.4 % [-11.9, -6.2] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.82 -> 1.01 | 0.712 -> 0.740 | not demonstrated |
| ea_i75_x1 | 436 | 393 | -12.4 % [-14.4, -5.4] | 0.0003 | 1.0000 | +0.00 | 0/20 | 8.14 -> 8.72 | 0.986 -> 0.971 | SDN loses |
| ea_i75_x5 | 249 | 241 | -4.7 % [-8.4, -3.1] | 0.0070 | 1.0000 | +0.00 | 0/20 | 2.03 -> 2.21 | 0.934 -> 0.926 | not demonstrated |
| ea_i75_x10 | 166 | 165 | -3.4 % [-5.7, -2.1] | 0.0016 | 0.8001 | +0.00 | 0/20 | 1.26 -> 1.38 | 0.874 -> 0.872 | not demonstrated |
| ea_i75_x20 | 94 | 89 | -5.0 % [-7.0, -3.1] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.88 -> 1.05 | 0.754 -> 0.777 | not demonstrated |
| ea_i75_x30 | 65 | 63 | -3.7 % [-6.0, -1.7] | 0.0002 | 1.0000 | +0.00 | 0/20 | 0.78 -> 0.94 | 0.698 -> 0.725 | not demonstrated |
| ea_i50_x1 | 444 | 393 | -10.5 % [-16.8, -7.6] | 0.0002 | 1.0000 | +0.00 | 0/20 | 8.06 -> 8.65 | 0.986 -> 0.969 | SDN loses |
| ea_i50_x5 | 252 | 236 | -6.5 % [-9.0, -5.2] | 0.0010 | 1.0000 | +0.00 | 0/20 | 2.02 -> 2.20 | 0.933 -> 0.910 | not demonstrated |
| ea_i50_x10 | 164 | 162 | -2.2 % [-3.6, -0.2] | 0.0306 | 0.1203 | +0.00 | 0/20 | 1.24 -> 1.38 | 0.861 -> 0.866 | not demonstrated |
| ea_i50_x20 | 95 | 93 | -2.0 % [-3.1, -1.0] | 0.0057 | 0.0906 | +0.00 | 0/20 | 0.88 -> 1.01 | 0.751 -> 0.779 | not demonstrated |
| ea_i50_x30 | 66 | 66 | -1.7 % [-2.9, -0.0] | 0.0306 | 1.0000 | +0.00 | 0/20 | 0.75 -> 0.89 | 0.693 -> 0.718 | not demonstrated |

## EA: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 449 | 383 | -12.9 % [-17.5, -7.9] | 0.0003 | 1.0000 | +0.00 | 0/20 | 8.11 -> 8.90 | 0.988 -> 0.974 | SDN loses |
| ea_i100_x5 | 253 | 237 | -6.3 % [-7.7, -3.9] | 0.0009 | 1.0000 | +0.00 | 0/20 | 2.06 -> 2.23 | 0.934 -> 0.918 | not demonstrated |
| ea_i100_x10 | 162 | 160 | -4.9 % [-7.9, -2.9] | 0.0003 | 1.0000 | +0.00 | 0/20 | 1.29 -> 1.45 | 0.876 -> 0.865 | not demonstrated |
| ea_i100_x20 | 92 | 87 | -4.6 % [-7.4, -3.8] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.92 -> 1.09 | 0.762 -> 0.785 | not demonstrated |
| ea_i100_x30 | 62 | 59 | -7.4 % [-11.9, -6.2] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.82 -> 1.01 | 0.712 -> 0.740 | not demonstrated |
| ea_i75_x1 | 436 | 393 | -12.4 % [-14.4, -5.4] | 0.0003 | 1.0000 | +0.00 | 0/20 | 8.14 -> 8.72 | 0.986 -> 0.971 | SDN loses |
| ea_i75_x5 | 249 | 241 | -4.7 % [-8.4, -3.1] | 0.0070 | 1.0000 | +0.00 | 0/20 | 2.03 -> 2.21 | 0.934 -> 0.926 | not demonstrated |
| ea_i75_x10 | 166 | 165 | -3.4 % [-5.7, -2.1] | 0.0016 | 0.8001 | +0.00 | 0/20 | 1.26 -> 1.38 | 0.874 -> 0.872 | not demonstrated |
| ea_i75_x20 | 94 | 89 | -5.0 % [-7.0, -3.1] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.88 -> 1.05 | 0.754 -> 0.777 | not demonstrated |
| ea_i75_x30 | 65 | 63 | -3.7 % [-6.0, -1.7] | 0.0002 | 1.0000 | +0.00 | 0/20 | 0.78 -> 0.94 | 0.698 -> 0.725 | not demonstrated |
| ea_i50_x1 | 444 | 394 | -10.5 % [-14.9, -7.6] | 0.0002 | 1.0000 | +0.00 | 0/20 | 8.06 -> 8.65 | 0.986 -> 0.972 | SDN loses |
| ea_i50_x5 | 252 | 235 | -7.0 % [-9.4, -5.2] | 0.0009 | 1.0000 | +0.00 | 0/20 | 2.02 -> 2.22 | 0.933 -> 0.910 | not demonstrated |
| ea_i50_x10 | 164 | 162 | -2.2 % [-3.6, -0.2] | 0.0306 | 0.1203 | +0.00 | 0/20 | 1.24 -> 1.38 | 0.861 -> 0.866 | not demonstrated |
| ea_i50_x20 | 95 | 93 | -2.0 % [-3.1, -1.0] | 0.0057 | 0.0906 | +0.00 | 0/20 | 0.88 -> 1.01 | 0.751 -> 0.779 | not demonstrated |
| ea_i50_x30 | 66 | 66 | -1.7 % [-2.9, -0.0] | 0.0306 | 1.0000 | +0.00 | 0/20 | 0.75 -> 0.89 | 0.693 -> 0.718 | not demonstrated |

## EA: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 449 | 423 | -9.8 % [-12.5, -3.4] | 0.0015 | 1.0000 | +0.00 | 0/20 | 8.11 -> 8.49 | 0.988 -> 0.978 | not demonstrated |
| ea_i100_x5 | 253 | 251 | -0.3 % [-1.8, +1.0] | 1.0000 | 0.0003 | +0.00 | 0/20 | 2.06 -> 2.15 | 0.934 -> 0.932 | equivalent |
| ea_i100_x10 | 162 | 163 | +0.0 % [-0.9, +0.2] | 1.0000 | 0.0001 | +0.00 | 0/20 | 1.29 -> 1.35 | 0.876 -> 0.881 | equivalent |
| ea_i100_x20 | 92 | 90 | -1.3 % [-2.8, -0.2] | 0.0347 | 0.0003 | +0.00 | 0/20 | 0.92 -> 1.00 | 0.762 -> 0.772 | equivalent |
| ea_i100_x30 | 62 | 62 | -2.4 % [-4.7, -1.1] | 0.0011 | 0.0430 | +0.00 | 0/20 | 0.82 -> 0.92 | 0.712 -> 0.738 | equivalent |
| ea_i75_x1 | 436 | 417 | -7.4 % [-9.5, -2.6] | 0.0022 | 1.0000 | +0.00 | 0/20 | 8.14 -> 8.53 | 0.986 -> 0.978 | not demonstrated |
| ea_i75_x5 | 249 | 247 | -1.1 % [-2.8, +0.4] | 1.0000 | 0.0267 | +0.00 | 0/20 | 2.03 -> 2.15 | 0.934 -> 0.930 | equivalent |
| ea_i75_x10 | 166 | 165 | -0.2 % [-2.1, +1.1] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.26 -> 1.34 | 0.874 -> 0.884 | equivalent |
| ea_i75_x20 | 94 | 93 | -0.3 % [-1.1, +0.0] | 0.5394 | 0.0000 | +0.00 | 0/20 | 0.88 -> 0.96 | 0.754 -> 0.774 | equivalent |
| ea_i75_x30 | 65 | 64 | -0.7 % [-1.7, +0.0] | 0.4828 | 0.0024 | +0.00 | 0/20 | 0.78 -> 0.85 | 0.698 -> 0.729 | equivalent |
| ea_i50_x1 | 444 | 425 | -3.3 % [-4.8, -2.2] | 0.0325 | 0.3458 | +0.00 | 0/20 | 8.06 -> 8.45 | 0.986 -> 0.979 | not demonstrated |
| ea_i50_x5 | 252 | 253 | -0.3 % [-0.9, +0.4] | 1.0000 | 0.0167 | +0.00 | 0/20 | 2.02 -> 2.13 | 0.933 -> 0.931 | equivalent |
| ea_i50_x10 | 164 | 166 | +0.8 % [+0.2, +1.5] | 1.0000 | 0.0001 | +0.00 | 0/20 | 1.24 -> 1.32 | 0.861 -> 0.870 | equivalent |
| ea_i50_x20 | 95 | 95 | +0.1 % [-0.8, +0.6] | 1.0000 | 0.0000 | +0.00 | 0/20 | 0.88 -> 0.91 | 0.751 -> 0.770 | equivalent |
| ea_i50_x30 | 66 | 67 | +0.4 % [-0.3, +1.1] | 1.0000 | 0.0000 | +0.00 | 0/20 | 0.75 -> 0.82 | 0.693 -> 0.732 | equivalent |

## EA: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 449 | 476 | +5.0 % [+0.8, +8.8] | 0.0016 | 1.0000 | +0.00 | 0/20 | 8.11 -> 8.30 | 0.988 -> 0.988 | not demonstrated |
| ea_i100_x5 | 253 | 313 | +24.0 % [+19.2, +28.2] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.06 -> 2.09 | 0.934 -> 0.955 | SDN wins |
| ea_i100_x10 | 162 | 220 | +33.1 % [+0.0, +38.5] | 0.0039 | 1.0000 | +0.00 | 0/20 | 1.29 -> 1.28 | 0.876 -> 0.912 | SDN wins |
| ea_i100_x20 | 92 | 132 | +44.5 % [+36.9, +45.7] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.92 -> 0.93 | 0.762 -> 0.843 | SDN wins |
| ea_i100_x30 | 62 | 91 | +44.0 % [+0.0, +46.6] | 0.0034 | 1.0000 | +0.00 | 0/20 | 0.82 -> 0.83 | 0.712 -> 0.802 | SDN wins |
| ea_i75_x1 | 436 | 478 | +7.3 % [+0.0, +11.0] | 0.0024 | 1.0000 | +0.00 | 0/20 | 8.14 -> 8.20 | 0.986 -> 0.988 | not demonstrated |
| ea_i75_x5 | 249 | 320 | +26.8 % [+24.5, +29.4] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.03 -> 2.07 | 0.934 -> 0.956 | SDN wins |
| ea_i75_x10 | 166 | 226 | +26.5 % [+0.0, +36.5] | 0.0039 | 1.0000 | +0.00 | 0/20 | 1.26 -> 1.28 | 0.874 -> 0.908 | SDN wins |
| ea_i75_x20 | 94 | 135 | +40.9 % [+38.5, +42.5] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.88 -> 0.90 | 0.754 -> 0.837 | SDN wins |
| ea_i75_x30 | 65 | 93 | +41.5 % [+0.0, +45.6] | 0.0034 | 1.0000 | +0.00 | 0/20 | 0.78 -> 0.79 | 0.698 -> 0.788 | SDN wins |
| ea_i50_x1 | 444 | 473 | +5.2 % [+0.0, +9.1] | 0.0039 | 1.0000 | +0.00 | 0/20 | 8.06 -> 8.10 | 0.986 -> 0.986 | not demonstrated |
| ea_i50_x5 | 252 | 322 | +27.5 % [+19.3, +29.5] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.02 -> 2.05 | 0.933 -> 0.956 | SDN wins |
| ea_i50_x10 | 164 | 225 | +30.6 % [+0.0, +38.7] | 0.0039 | 1.0000 | +0.00 | 0/20 | 1.24 -> 1.25 | 0.861 -> 0.910 | SDN wins |
| ea_i50_x20 | 95 | 139 | +44.7 % [+41.6, +47.9] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.88 -> 0.88 | 0.751 -> 0.835 | SDN wins |
| ea_i50_x30 | 66 | 98 | +45.5 % [+0.0, +48.6] | 0.0034 | 1.0000 | +0.00 | 0/20 | 0.75 -> 0.76 | 0.693 -> 0.785 | SDN wins |

## EB: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 255 | 253 | +0.0 % [-3.2, +3.3] | 1.0000 | 0.6316 | -0.04 | 0/20 | 5.17 -> 5.63 | 0.928 -> 0.928 | not demonstrated |
| eb_grid25_x5 | 153 | 159 | +0.0 % [-3.9, +8.3] | 1.0000 | 1.0000 | -0.03 | 0/20 | 2.75 -> 3.02 | 0.862 -> 0.868 | not demonstrated |
| eb_grid25_x10 | 90 | 90 | -0.5 % [-6.5, +12.1] | 1.0000 | 1.0000 | -0.21 | 0/20 | 2.14 -> 2.32 | 0.809 -> 0.819 | not demonstrated |
| eb_rand25lo_x2 | 396 | 283 | -22.1 % [-24.4, -16.2] | 0.0005 | 1.0000 | -0.11 | 0/20 | 4.28 -> 4.95 | 0.985 -> 0.946 | SDN loses |
| eb_rand25lo_x5 | 309 | 187 | -29.9 % [-40.4, -23.5] | 0.0004 | 1.0000 | -0.05 | 0/20 | 1.98 -> 2.39 | 0.965 -> 0.895 | SDN loses |
| eb_rand25lo_x10 | 206 | 140 | -29.0 % [-35.2, -7.9] | 0.0017 | 1.0000 | -0.04 | 0/20 | 1.30 -> 1.51 | 0.920 -> 0.874 | SDN loses |
| eb_rand25hi_x2 | 337 | 275 | -15.6 % [-25.4, -2.9] | 0.0082 | 1.0000 | -0.08 | 0/20 | 4.45 -> 5.01 | 0.971 -> 0.943 | SDN loses |
| eb_rand25hi_x5 | 219 | 167 | -25.0 % [-31.1, -16.4] | 0.0002 | 1.0000 | -0.07 | 0/20 | 2.18 -> 2.50 | 0.920 -> 0.895 | SDN loses |
| eb_rand25hi_x10 | 140 | 107 | -26.4 % [-32.4, -22.5] | 0.0000 | 1.0000 | -0.05 | 0/20 | 1.50 -> 1.76 | 0.885 -> 0.819 | SDN loses |
| eb_rand50hi_x2 | 193 | 178 | -13.3 % [-18.5, -5.9] | 0.0403 | 1.0000 | -0.14 | 0/20 | 5.15 -> 5.80 | 0.908 -> 0.891 | SDN loses |
| eb_rand50hi_x5 | 97 | 94 | -10.4 % [-26.4, +0.0] | 0.0439 | 1.0000 | -0.10 | 0/20 | 3.00 -> 3.25 | 0.792 -> 0.773 | SDN loses |
| eb_rand50hi_x10 | 49 | 45 | -10.0 % [-15.8, +0.0] | 0.0403 | 1.0000 | -0.16 | 2/20 | 2.75 -> 2.97 | 0.721 -> 0.716 | SDN loses |

## EB: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 255 | 253 | +0.0 % [-3.2, +3.3] | 1.0000 | 0.6316 | -0.04 | 0/20 | 5.17 -> 5.63 | 0.928 -> 0.928 | not demonstrated |
| eb_grid25_x5 | 153 | 159 | +0.0 % [-3.9, +8.3] | 1.0000 | 1.0000 | -0.03 | 0/20 | 2.75 -> 3.02 | 0.862 -> 0.868 | not demonstrated |
| eb_grid25_x10 | 90 | 90 | -0.5 % [-6.5, +12.1] | 1.0000 | 1.0000 | -0.21 | 0/20 | 2.14 -> 2.32 | 0.809 -> 0.819 | not demonstrated |
| eb_rand25lo_x2 | 396 | 283 | -22.1 % [-24.4, -16.2] | 0.0005 | 1.0000 | -0.11 | 0/20 | 4.28 -> 4.95 | 0.985 -> 0.946 | SDN loses |
| eb_rand25lo_x5 | 309 | 187 | -29.9 % [-40.4, -23.5] | 0.0004 | 1.0000 | -0.05 | 0/20 | 1.98 -> 2.39 | 0.965 -> 0.895 | SDN loses |
| eb_rand25lo_x10 | 206 | 140 | -29.0 % [-35.2, -7.9] | 0.0017 | 1.0000 | -0.04 | 0/20 | 1.30 -> 1.51 | 0.920 -> 0.874 | SDN loses |
| eb_rand25hi_x2 | 337 | 275 | -15.6 % [-25.4, -2.9] | 0.0082 | 1.0000 | -0.08 | 0/20 | 4.45 -> 5.01 | 0.971 -> 0.943 | SDN loses |
| eb_rand25hi_x5 | 219 | 167 | -25.0 % [-31.1, -16.4] | 0.0002 | 1.0000 | -0.07 | 0/20 | 2.18 -> 2.50 | 0.920 -> 0.895 | SDN loses |
| eb_rand25hi_x10 | 140 | 107 | -26.4 % [-32.4, -22.5] | 0.0000 | 1.0000 | -0.05 | 0/20 | 1.50 -> 1.76 | 0.885 -> 0.819 | SDN loses |
| eb_rand50hi_x2 | 193 | 178 | -13.3 % [-18.5, -5.9] | 0.0365 | 1.0000 | -0.14 | 0/20 | 5.15 -> 5.80 | 0.908 -> 0.891 | SDN loses |
| eb_rand50hi_x5 | 97 | 94 | -10.4 % [-26.4, +0.0] | 0.0439 | 1.0000 | -0.10 | 0/20 | 3.00 -> 3.25 | 0.792 -> 0.773 | SDN loses |
| eb_rand50hi_x10 | 49 | 44 | -10.0 % [-18.7, +0.0] | 0.0315 | 1.0000 | -0.13 | 2/20 | 2.75 -> 2.97 | 0.721 -> 0.716 | not demonstrated |

## EB: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 255 | 270 | +5.6 % [-0.2, +15.4] | 0.0665 | 1.0000 | +0.00 | 0/20 | 5.17 -> 5.32 | 0.928 -> 0.938 | not demonstrated |
| eb_grid25_x5 | 153 | 174 | +13.6 % [+3.0, +23.9] | 0.0087 | 1.0000 | +0.00 | 0/20 | 2.75 -> 2.81 | 0.862 -> 0.880 | SDN wins |
| eb_grid25_x10 | 90 | 101 | +10.1 % [+4.7, +14.0] | 0.0009 | 1.0000 | +0.00 | 0/20 | 2.14 -> 2.08 | 0.809 -> 0.824 | SDN wins |
| eb_rand25lo_x2 | 396 | 376 | +0.0 % [-7.3, +0.0] | 0.4639 | 1.0000 | +0.00 | 0/20 | 4.28 -> 4.41 | 0.985 -> 0.980 | not demonstrated |
| eb_rand25lo_x5 | 309 | 307 | +0.0 % [-2.1, +0.0] | 0.6025 | 0.3923 | +0.00 | 0/20 | 1.98 -> 2.02 | 0.965 -> 0.965 | not demonstrated |
| eb_rand25lo_x10 | 206 | 188 | -2.3 % [-8.4, +0.1] | 0.4639 | 1.0000 | +0.00 | 0/20 | 1.30 -> 1.32 | 0.920 -> 0.916 | not demonstrated |
| eb_rand25hi_x2 | 337 | 299 | -3.6 % [-13.3, +2.0] | 0.4639 | 1.0000 | -0.08 | 0/20 | 4.45 -> 4.79 | 0.971 -> 0.960 | not demonstrated |
| eb_rand25hi_x5 | 219 | 211 | -6.2 % [-13.0, -1.8] | 0.4639 | 1.0000 | +0.00 | 0/20 | 2.18 -> 2.29 | 0.920 -> 0.932 | not demonstrated |
| eb_rand25hi_x10 | 140 | 137 | -4.9 % [-11.3, +0.7] | 0.3261 | 1.0000 | +0.00 | 0/20 | 1.50 -> 1.54 | 0.885 -> 0.873 | not demonstrated |
| eb_rand50hi_x2 | 193 | 200 | -1.1 % [-5.2, +5.7] | 0.8906 | 0.5352 | -0.03 | 0/20 | 5.15 -> 5.37 | 0.908 -> 0.910 | not demonstrated |
| eb_rand50hi_x5 | 97 | 103 | +4.0 % [+0.0, +13.6] | 0.4639 | 1.0000 | -0.01 | 0/20 | 3.00 -> 3.01 | 0.792 -> 0.801 | not demonstrated |
| eb_rand50hi_x10 | 49 | 49 | +0.0 % [+0.0, +2.0] | 0.4639 | 1.0000 | +0.00 | 2/20 | 2.75 -> 2.85 | 0.721 -> 0.721 | not demonstrated |

## EB: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 255 | 278 | +12.9 % [+0.8, +18.4] | 0.0146 | 1.0000 | +0.00 | 0/20 | 5.17 -> 5.60 | 0.928 -> 0.940 | SDN wins |
| eb_grid25_x5 | 153 | 183 | +20.0 % [+11.3, +31.2] | 0.0000 | 1.0000 | -0.02 | 0/20 | 2.75 -> 2.93 | 0.862 -> 0.889 | SDN wins |
| eb_grid25_x10 | 90 | 110 | +23.6 % [+13.3, +35.0] | 0.0000 | 1.0000 | -0.09 | 0/20 | 2.14 -> 2.29 | 0.809 -> 0.846 | SDN wins |
| eb_rand25lo_x2 | 396 | 411 | +1.8 % [+0.0, +8.4] | 0.0796 | 1.0000 | +0.00 | 0/20 | 4.28 -> 4.36 | 0.985 -> 0.985 | not demonstrated |
| eb_rand25lo_x5 | 309 | 309 | +0.0 % [+0.0, +6.3] | 0.1230 | 1.0000 | +0.00 | 0/20 | 1.98 -> 2.03 | 0.965 -> 0.965 | not demonstrated |
| eb_rand25lo_x10 | 206 | 207 | +0.1 % [+0.0, +13.2] | 0.0205 | 1.0000 | +0.00 | 0/20 | 1.30 -> 1.31 | 0.920 -> 0.929 | not demonstrated |
| eb_rand25hi_x2 | 337 | 363 | +9.9 % [+5.9, +13.3] | 0.0013 | 1.0000 | +0.00 | 0/20 | 4.45 -> 4.64 | 0.971 -> 0.973 | not demonstrated |
| eb_rand25hi_x5 | 219 | 258 | +10.6 % [+3.5, +24.0] | 0.0003 | 1.0000 | +0.00 | 0/20 | 2.18 -> 2.26 | 0.920 -> 0.942 | SDN wins |
| eb_rand25hi_x10 | 140 | 178 | +22.2 % [+12.8, +32.8] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.50 -> 1.55 | 0.885 -> 0.908 | SDN wins |
| eb_rand50hi_x2 | 193 | 225 | +10.7 % [+8.8, +17.6] | 0.0003 | 1.0000 | -0.00 | 0/20 | 5.15 -> 5.49 | 0.908 -> 0.919 | SDN wins |
| eb_rand50hi_x5 | 97 | 134 | +21.3 % [+13.3, +31.2] | 0.0000 | 1.0000 | -0.01 | 0/20 | 3.00 -> 3.13 | 0.792 -> 0.842 | SDN wins |
| eb_rand50hi_x10 | 49 | 55 | +10.7 % [+7.0, +21.9] | 0.0116 | 1.0000 | -0.27 | 2/20 | 2.75 -> 3.27 | 0.721 -> 0.768 | SDN wins |

## EB2: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 164 | 138 | -9.5 % [-16.2, +0.0] | 0.0791 | 1.0000 | -0.19 | 0/20 | 5.70 -> 6.22 | 0.849 -> 0.824 | not demonstrated |
| eb2_rand50sp_x5 | 82 | 73 | -4.7 % [-24.9, -0.1] | 0.0439 | 1.0000 | -0.06 | 0/20 | 3.38 -> 3.73 | 0.729 -> 0.703 | not demonstrated |
| eb2_rand50sp_x10 | 33 | 32 | +0.0 % [-10.3, +0.4] | 0.3028 | 1.0000 | -0.25 | 8/20 | 3.40 -> 4.23 | 0.651 -> 0.634 | not demonstrated (saturated) |
| eb2_rand50dn_x2 | 261 | 225 | -12.3 % [-19.5, -5.8] | 0.0064 | 1.0000 | -0.10 | 0/20 | 4.83 -> 5.52 | 0.958 -> 0.931 | SDN loses |
| eb2_rand50dn_x5 | 155 | 137 | -9.3 % [-21.2, -3.8] | 0.0459 | 1.0000 | -0.09 | 0/20 | 2.55 -> 2.97 | 0.884 -> 0.857 | not demonstrated |
| eb2_rand50dn_x10 | 87 | 65 | -20.0 % [-30.7, -4.1] | 0.0064 | 1.0000 | -0.15 | 2/20 | 2.01 -> 2.42 | 0.837 -> 0.797 | SDN loses |

## EB2: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 164 | 138 | -9.5 % [-16.2, +0.0] | 0.0791 | 1.0000 | -0.19 | 0/20 | 5.70 -> 6.22 | 0.849 -> 0.824 | not demonstrated |
| eb2_rand50sp_x5 | 82 | 73 | -4.7 % [-24.9, -0.1] | 0.0439 | 1.0000 | -0.06 | 0/20 | 3.38 -> 3.73 | 0.729 -> 0.703 | not demonstrated |
| eb2_rand50sp_x10 | 33 | 33 | -0.4 % [-13.8, +0.4] | 0.2744 | 1.0000 | -0.56 | 8/20 | 3.40 -> 4.17 | 0.651 -> 0.649 | not demonstrated (saturated) |
| eb2_rand50dn_x2 | 261 | 225 | -12.3 % [-19.5, -5.8] | 0.0064 | 1.0000 | -0.10 | 0/20 | 4.83 -> 5.52 | 0.958 -> 0.931 | SDN loses |
| eb2_rand50dn_x5 | 155 | 137 | -9.3 % [-21.2, -3.8] | 0.0459 | 1.0000 | -0.09 | 0/20 | 2.55 -> 2.97 | 0.884 -> 0.857 | not demonstrated |
| eb2_rand50dn_x10 | 87 | 65 | -20.0 % [-30.7, -4.1] | 0.0064 | 1.0000 | -0.15 | 2/20 | 2.01 -> 2.42 | 0.837 -> 0.797 | SDN loses |

## EB2: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 164 | 169 | +1.2 % [+0.0, +10.4] | 0.0146 | 0.9854 | +0.00 | 0/20 | 5.70 -> 5.74 | 0.849 -> 0.860 | not demonstrated |
| eb2_rand50sp_x5 | 82 | 95 | +1.0 % [+0.0, +6.6] | 0.4730 | 0.8685 | +0.00 | 0/20 | 3.38 -> 3.33 | 0.729 -> 0.756 | not demonstrated |
| eb2_rand50sp_x10 | 33 | 35 | +0.0 % [+0.0, +2.2] | 1.0000 | 0.8685 | +0.00 | 8/20 | 3.40 -> 3.38 | 0.651 -> 0.651 | not demonstrated (saturated) |
| eb2_rand50dn_x2 | 261 | 268 | -0.0 % [-9.7, +4.4] | 1.0000 | 0.8685 | +0.00 | 0/20 | 4.83 -> 5.11 | 0.958 -> 0.954 | not demonstrated |
| eb2_rand50dn_x5 | 155 | 163 | +2.3 % [-1.8, +9.0] | 0.4928 | 0.9854 | -0.00 | 0/20 | 2.55 -> 2.59 | 0.884 -> 0.897 | not demonstrated |
| eb2_rand50dn_x10 | 87 | 91 | +0.0 % [-1.6, +9.6] | 0.5728 | 0.8685 | +0.00 | 2/20 | 2.01 -> 1.97 | 0.837 -> 0.840 | not demonstrated |

## EB2: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 164 | 183 | +16.8 % [+6.4, +24.0] | 0.0003 | 1.0000 | -0.03 | 0/20 | 5.70 -> 6.01 | 0.849 -> 0.864 | SDN wins |
| eb2_rand50sp_x5 | 82 | 99 | +22.4 % [+6.5, +29.8] | 0.0007 | 1.0000 | -0.01 | 0/20 | 3.38 -> 3.49 | 0.729 -> 0.760 | SDN wins |
| eb2_rand50sp_x10 | 33 | 37 | +14.4 % [+6.6, +32.8] | 0.0017 | 1.0000 | -0.16 | 8/20 | 3.40 -> 3.68 | 0.651 -> 0.695 | SDN wins (saturated) |
| eb2_rand50dn_x2 | 261 | 307 | +9.1 % [+6.2, +21.4] | 0.0017 | 1.0000 | +0.00 | 0/20 | 4.83 -> 5.04 | 0.958 -> 0.963 | not demonstrated |
| eb2_rand50dn_x5 | 155 | 194 | +22.9 % [+14.6, +38.7] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.55 -> 2.61 | 0.884 -> 0.916 | SDN wins |
| eb2_rand50dn_x10 | 87 | 107 | +23.9 % [+6.6, +27.2] | 0.0007 | 1.0000 | -0.01 | 2/20 | 2.01 -> 2.12 | 0.837 -> 0.852 | SDN wins |

## EC: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 238 | 219 | -8.0 % [-11.1, -3.6] | 0.0001 | 1.0000 | +0.00 | 0/20 | 2.22 -> 2.41 | 0.939 -> 0.923 | not demonstrated |
| ec_r90_x10 | 147 | 142 | -6.2 % [-8.9, -2.5] | 0.0004 | 1.0000 | +0.00 | 0/20 | 1.40 -> 1.56 | 0.868 -> 0.855 | not demonstrated |
| ec_r70_x5 | 196 | 192 | -5.1 % [-14.4, +1.6] | 0.0328 | 1.0000 | +0.00 | 0/20 | 2.78 -> 3.03 | 0.931 -> 0.922 | not demonstrated |
| ec_r70_x10 | 125 | 118 | -6.1 % [-11.6, -2.7] | 0.0128 | 1.0000 | +0.00 | 0/20 | 1.83 -> 2.07 | 0.882 -> 0.879 | not demonstrated |

## EC: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 238 | 219 | -7.6 % [-11.1, -2.8] | 0.0003 | 1.0000 | +0.00 | 0/20 | 2.22 -> 2.41 | 0.939 -> 0.923 | not demonstrated |
| ec_r90_x10 | 147 | 142 | -6.2 % [-8.9, -2.5] | 0.0008 | 1.0000 | +0.00 | 0/20 | 1.40 -> 1.56 | 0.868 -> 0.857 | not demonstrated |
| ec_r70_x5 | 196 | 192 | -5.1 % [-14.4, +1.6] | 0.0328 | 1.0000 | +0.00 | 0/20 | 2.78 -> 3.03 | 0.931 -> 0.922 | not demonstrated |
| ec_r70_x10 | 125 | 118 | -6.1 % [-11.6, -2.7] | 0.0128 | 1.0000 | +0.00 | 0/20 | 1.83 -> 2.07 | 0.882 -> 0.879 | not demonstrated |

## EC: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 238 | 238 | +0.1 % [-2.8, +2.0] | 1.0000 | 0.0034 | +0.00 | 0/20 | 2.22 -> 2.37 | 0.939 -> 0.942 | equivalent |
| ec_r90_x10 | 147 | 147 | -1.4 % [-3.0, +0.6] | 0.6752 | 0.0142 | +0.00 | 0/20 | 1.40 -> 1.50 | 0.868 -> 0.867 | equivalent |
| ec_r70_x5 | 196 | 200 | -0.2 % [-4.1, +3.2] | 1.0000 | 0.0296 | +0.00 | 0/20 | 2.78 -> 2.89 | 0.931 -> 0.928 | equivalent |
| ec_r70_x10 | 125 | 124 | +0.1 % [-3.6, +2.8] | 1.0000 | 0.0379 | +0.00 | 0/20 | 1.83 -> 1.99 | 0.882 -> 0.886 | equivalent |

## EC: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 238 | 287 | +20.2 % [+6.0, +23.2] | 0.0004 | 1.0000 | +0.00 | 0/20 | 2.22 -> 2.24 | 0.939 -> 0.950 | SDN wins |
| ec_r90_x10 | 147 | 198 | +28.7 % [+9.4, +36.0] | 0.0004 | 1.0000 | +0.00 | 0/20 | 1.40 -> 1.41 | 0.868 -> 0.906 | SDN wins |
| ec_r70_x5 | 196 | 226 | +13.2 % [+1.5, +18.3] | 0.0004 | 1.0000 | +0.00 | 0/20 | 2.78 -> 2.85 | 0.931 -> 0.944 | SDN wins |
| ec_r70_x10 | 125 | 154 | +18.6 % [+11.8, +26.1] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.83 -> 1.88 | 0.882 -> 0.911 | SDN wins |

## ED: jain vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 234 | 173 | -20.5 % [-27.6, -14.5] | 0.0000 | 1.0000 | -0.02 | 0/20 | 1.15 -> 1.36 | 0.901 -> 0.853 | SDN loses |
| ed_rep_x10 | 235 | 167 | -29.1 % [-44.6, -19.4] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.18 -> 1.56 | 0.927 -> 0.865 | SDN loses |
| ed_once_x20 | 138 | 95 | -14.2 % [-30.6, -8.4] | 0.0000 | 1.0000 | -0.01 | 0/20 | 0.84 -> 1.07 | 0.822 -> 0.757 | SDN loses |
| ed_rep_x20 | 138 | 103 | -23.7 % [-35.2, -15.2] | 0.0000 | 1.0000 | -0.21 | 0/20 | 0.86 -> 1.18 | 0.866 -> 0.818 | SDN loses |

## ED: dnh vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 234 | 173 | -20.5 % [-27.6, -14.5] | 0.0000 | 1.0000 | -0.02 | 0/20 | 1.15 -> 1.36 | 0.901 -> 0.853 | SDN loses |
| ed_rep_x10 | 235 | 167 | -29.1 % [-44.6, -19.4] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.18 -> 1.56 | 0.927 -> 0.865 | SDN loses |
| ed_once_x20 | 138 | 96 | -11.3 % [-30.3, -7.9] | 0.0000 | 1.0000 | -0.01 | 0/20 | 0.84 -> 1.06 | 0.822 -> 0.757 | SDN loses |
| ed_rep_x20 | 138 | 100 | -23.7 % [-35.2, -15.2] | 0.0000 | 1.0000 | -0.22 | 0/20 | 0.86 -> 1.22 | 0.866 -> 0.825 | SDN loses |

## ED: fixed vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 234 | 236 | -1.2 % [-2.1, +0.4] | 0.3118 | 0.0166 | -0.01 | 0/20 | 1.15 -> 1.26 | 0.901 -> 0.905 | equivalent |
| ed_rep_x10 | 235 | 227 | -3.3 % [-10.7, -0.7] | 0.0134 | 0.8529 | -0.05 | 0/20 | 1.18 -> 1.37 | 0.927 -> 0.921 | not demonstrated |
| ed_once_x20 | 138 | 134 | -1.9 % [-3.5, +0.0] | 0.1274 | 0.0166 | -0.00 | 0/20 | 0.84 -> 0.94 | 0.822 -> 0.842 | equivalent |
| ed_rep_x20 | 138 | 134 | -3.0 % [-3.6, -0.2] | 0.0197 | 0.0166 | -0.05 | 0/20 | 0.86 -> 1.02 | 0.866 -> 0.884 | equivalent |

## ED: energy vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 234 | 235 | +0.0 % [+0.0, +1.3] | 0.3013 | 0.1586 | +0.00 | 0/20 | 1.15 -> 1.15 | 0.901 -> 0.905 | not demonstrated |
| ed_rep_x10 | 235 | 281 | +17.5 % [+0.0, +23.4] | 0.0015 | 1.0000 | +0.00 | 0/20 | 1.18 -> 1.19 | 0.927 -> 0.949 | SDN wins |
| ed_once_x20 | 138 | 139 | +1.1 % [+0.1, +19.8] | 0.0093 | 1.0000 | +0.00 | 0/20 | 0.84 -> 0.85 | 0.822 -> 0.836 | not demonstrated |
| ed_rep_x20 | 138 | 174 | +26.9 % [+23.1, +35.6] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.86 -> 0.87 | 0.866 -> 0.911 | SDN wins |

## EE: jain vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 145 | 154 | +2.6 % [-2.7, +6.6] | 0.3073 | 0.6786 | +0.05 | 0/20 | 15.66 -> 15.27 | 0.721 -> 0.736 | not demonstrated |
| ee_kill1_x10 | 61 | 62 | +1.7 % [-2.6, +4.6] | 0.4980 | 0.0533 | +0.11 | 0/20 | 2.89 -> 2.80 | 0.603 -> 0.606 | not demonstrated |
| ee_kill2_x1 | 122 | 118 | -4.7 % [-16.3, +0.0] | 0.0736 | 1.0000 | -1.88 | 0/20 | 16.34 -> 18.36 | 0.703 -> 0.704 | not demonstrated |
| ee_kill2_x10 | 118 | 71 | -37.3 % [-63.0, -14.9] | 0.0003 | 1.0000 | -5.03 | 0/20 | 2.17 -> 3.36 | 0.802 -> 0.780 | SDN loses |

## EE: dnh vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 145 | 154 | +2.6 % [-2.7, +6.6] | 0.3073 | 0.6786 | +0.05 | 0/20 | 15.66 -> 15.27 | 0.721 -> 0.736 | not demonstrated |
| ee_kill1_x10 | 61 | 62 | +1.7 % [-2.6, +4.6] | 0.4980 | 0.0533 | +0.11 | 0/20 | 2.89 -> 2.80 | 0.603 -> 0.606 | not demonstrated |
| ee_kill2_x1 | 122 | 118 | -4.7 % [-16.3, +0.0] | 0.0736 | 1.0000 | -1.88 | 0/20 | 16.34 -> 18.36 | 0.703 -> 0.704 | not demonstrated |
| ee_kill2_x10 | 118 | 71 | -37.3 % [-63.0, -14.9] | 0.0003 | 1.0000 | -5.03 | 0/20 | 2.17 -> 3.36 | 0.802 -> 0.780 | SDN loses |

## EE: fixed vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 145 | 147 | +0.2 % [-1.9, +3.3] | 1.0000 | 0.0431 | -0.00 | 0/20 | 15.66 -> 15.16 | 0.721 -> 0.733 | equivalent |
| ee_kill1_x10 | 61 | 61 | +0.0 % [+0.0, +0.2] | 1.0000 | 0.0007 | -0.00 | 0/20 | 2.89 -> 2.89 | 0.603 -> 0.604 | equivalent |
| ee_kill2_x1 | 122 | 122 | +0.0 % [+0.0, +0.0] | 1.0000 | 0.0007 | -0.21 | 0/20 | 16.34 -> 16.38 | 0.703 -> 0.718 | equivalent |
| ee_kill2_x10 | 118 | 111 | +0.0 % [-7.5, +0.0] | 0.6709 | 0.3099 | -0.13 | 0/20 | 2.17 -> 2.28 | 0.802 -> 0.803 | not demonstrated |

## EE: energy vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 145 | 146 | +0.0 % [-3.9, +1.4] | 1.0000 | 0.1149 | -0.03 | 0/20 | 15.66 -> 15.78 | 0.721 -> 0.731 | not demonstrated |
| ee_kill1_x10 | 61 | 61 | +0.0 % [-2.1, +2.0] | 1.0000 | 0.0190 | +0.00 | 0/20 | 2.89 -> 2.83 | 0.603 -> 0.613 | equivalent |
| ee_kill2_x1 | 122 | 123 | +0.0 % [+0.0, +0.0] | 1.0000 | 0.0001 | -0.06 | 0/20 | 16.34 -> 16.50 | 0.703 -> 0.710 | equivalent |
| ee_kill2_x10 | 118 | 119 | +0.0 % [-0.6, +1.2] | 1.0000 | 0.0080 | -0.04 | 0/20 | 2.17 -> 2.20 | 0.802 -> 0.821 | equivalent |

## EF: jain vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 471 | 438 | -13.0 % [-17.2, -4.8] | 0.0008 | 1.0000 | +0.00 | 0/20 | 7.63 -> 7.76 | 0.984 -> 0.965 | SDN loses |
| ef_ctrl_x10 | 168 | 181 | +7.8 % [+2.1, +13.0] | 0.0008 | 1.0000 | +0.00 | 0/20 | 1.25 -> 1.26 | 0.868 -> 0.886 | not demonstrated |

## EF: dnh vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 471 | 438 | -13.0 % [-17.2, -4.8] | 0.0008 | 1.0000 | +0.00 | 0/20 | 7.63 -> 7.76 | 0.984 -> 0.965 | SDN loses |
| ef_ctrl_x10 | 168 | 181 | +7.8 % [+2.1, +13.0] | 0.0008 | 1.0000 | +0.00 | 0/20 | 1.25 -> 1.26 | 0.868 -> 0.886 | not demonstrated |

## EF: fixed vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 471 | 436 | -7.6 % [-12.7, -5.3] | 0.0063 | 0.9430 | +0.00 | 0/20 | 7.63 -> 7.77 | 0.984 -> 0.974 | not demonstrated |
| ef_ctrl_x10 | 168 | 170 | +0.0 % [+0.0, +1.0] | 0.1016 | 0.0001 | +0.00 | 0/20 | 1.25 -> 1.25 | 0.868 -> 0.877 | equivalent |

## EF: energy vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 471 | 525 | +5.9 % [+0.0, +15.9] | 0.0215 | 1.0000 | +0.00 | 0/20 | 7.63 -> 7.59 | 0.984 -> 0.989 | not demonstrated |
| ef_ctrl_x10 | 168 | 225 | +32.1 % [+0.0, +43.9] | 0.0020 | 1.0000 | +0.00 | 0/20 | 1.25 -> 1.24 | 0.868 -> 0.910 | SDN wins |

## EX: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 98 | 93 | -5.5 % [-7.9, -4.9] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.73 -> 2.01 | 0.773 -> 0.766 | not demonstrated |
| ex_i100_x30 | 32 | 31 | -16.4 % [-30.3, -5.8] | 0.0010 | 1.0000 | -0.28 | 0/20 | 1.43 -> 2.04 | 0.653 -> 0.719 | SDN loses |
| ex_i50_x10 | 101 | 99 | -3.3 % [-5.2, -1.3] | 0.0005 | 1.0000 | -0.00 | 0/20 | 1.64 -> 1.91 | 0.760 -> 0.782 | not demonstrated |
| ex_i50_x30 | 35 | 35 | -1.5 % [-3.6, -0.8] | 0.0010 | 0.1517 | -0.04 | 0/20 | 1.20 -> 1.50 | 0.591 -> 0.650 | not demonstrated |

## EX: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 98 | 93 | -5.5 % [-7.9, -4.9] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.73 -> 2.01 | 0.773 -> 0.766 | not demonstrated |
| ex_i100_x30 | 32 | 43 | +21.5 % [-6.4, +31.9] | 0.3073 | 1.0000 | -0.04 | 0/20 | 1.43 -> 1.78 | 0.653 -> 0.784 | not demonstrated |
| ex_i50_x10 | 101 | 99 | -3.3 % [-5.2, -1.3] | 0.0005 | 1.0000 | -0.00 | 0/20 | 1.64 -> 1.91 | 0.760 -> 0.782 | not demonstrated |
| ex_i50_x30 | 35 | 43 | -0.1 % [-1.1, +1.8] | 0.7562 | 0.1392 | -0.02 | 0/20 | 1.20 -> 1.39 | 0.591 -> 0.699 | not demonstrated |

## EX: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 98 | 97 | -0.8 % [-3.6, -0.3] | 0.0157 | 0.0000 | +0.00 | 0/20 | 1.73 -> 1.85 | 0.773 -> 0.788 | equivalent |
| ex_i100_x30 | 32 | 43 | +15.1 % [-7.5, +36.3] | 0.3162 | 0.7021 | -0.04 | 0/20 | 1.43 -> 1.79 | 0.653 -> 0.777 | not demonstrated |
| ex_i50_x10 | 101 | 100 | -0.1 % [-0.4, +0.5] | 0.7562 | 0.0000 | +0.00 | 0/20 | 1.64 -> 1.76 | 0.760 -> 0.781 | equivalent |
| ex_i50_x30 | 35 | 35 | +0.6 % [-0.3, +0.9] | 0.3162 | 0.0000 | +0.00 | 0/20 | 1.20 -> 1.32 | 0.591 -> 0.643 | equivalent |

## EX: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 98 | 142 | +42.1 % [+0.0, +44.2] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.73 -> 1.75 | 0.773 -> 0.846 | SDN wins |
| ex_i100_x30 | 32 | 48 | +39.6 % [+0.3, +50.5] | 0.0007 | 1.0000 | +0.01 | 0/20 | 1.43 -> 1.44 | 0.653 -> 0.767 | SDN wins |
| ex_i50_x10 | 101 | 147 | +44.2 % [+0.0, +46.6] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.64 -> 1.67 | 0.760 -> 0.838 | SDN wins |
| ex_i50_x30 | 35 | 54 | +49.0 % [+0.0, +55.1] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.20 -> 1.21 | 0.591 -> 0.708 | SDN wins |

## AB: fixedno1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 162 | 161 | -5.9 % [-7.5, -2.3] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.29 -> 1.44 | 0.876 -> 0.871 | not demonstrated |
| ab_ea_i100_x30 | 62 | 59 | -6.6 % [-8.6, -5.0] | 0.0008 | 1.0000 | -0.00 | 0/20 | 0.82 -> 1.03 | 0.712 -> 0.742 | not demonstrated |
| ab_eb_rand25hi_x5 | 219 | 170 | -25.9 % [-33.4, -6.9] | 0.0008 | 1.0000 | -0.06 | 0/20 | 2.18 -> 2.51 | 0.920 -> 0.895 | SDN loses |
| ab_ec_r70_x10 | 125 | 123 | -2.4 % [-8.6, +0.8] | 0.0897 | 1.0000 | +0.00 | 0/20 | 1.83 -> 1.99 | 0.882 -> 0.895 | not demonstrated |

## AB: fixedno2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 162 | 163 | +0.0 % [-0.9, +0.2] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.29 -> 1.35 | 0.876 -> 0.881 | equivalent |
| ab_ea_i100_x30 | 62 | 62 | -2.4 % [-4.7, -1.1] | 0.0003 | 0.0322 | +0.00 | 0/20 | 0.82 -> 0.92 | 0.712 -> 0.738 | equivalent |
| ab_eb_rand25hi_x5 | 219 | 216 | -5.6 % [-13.0, +4.1] | 0.5306 | 0.6079 | +0.00 | 0/20 | 2.18 -> 2.29 | 0.920 -> 0.934 | not demonstrated |
| ab_ec_r70_x10 | 125 | 126 | +0.6 % [-3.6, +3.6] | 1.0000 | 0.0637 | -0.01 | 0/20 | 1.83 -> 2.00 | 0.882 -> 0.886 | not demonstrated |

## AB: fixedno3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 162 | 163 | +0.0 % [-0.9, +0.2] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.29 -> 1.35 | 0.876 -> 0.881 | equivalent |
| ab_ea_i100_x30 | 62 | 62 | -2.4 % [-4.7, -1.1] | 0.0003 | 0.0322 | +0.00 | 0/20 | 0.82 -> 0.92 | 0.712 -> 0.738 | equivalent |
| ab_eb_rand25hi_x5 | 219 | 211 | -6.2 % [-13.0, -1.8] | 0.3162 | 0.6892 | +0.00 | 0/20 | 2.18 -> 2.29 | 0.920 -> 0.932 | not demonstrated |
| ab_ec_r70_x10 | 125 | 124 | +0.1 % [-3.6, +2.8] | 1.0000 | 0.0759 | +0.00 | 0/20 | 1.83 -> 1.99 | 0.882 -> 0.886 | not demonstrated |

## AB: fixedno4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 162 | 163 | +0.0 % [-0.5, +0.9] | 1.0000 | 0.0012 | +0.00 | 0/20 | 1.29 -> 1.35 | 0.876 -> 0.883 | equivalent |
| ab_ea_i100_x30 | 62 | 61 | -2.2 % [-3.9, -1.1] | 0.0723 | 0.0041 | +0.00 | 0/20 | 0.82 -> 0.91 | 0.712 -> 0.743 | equivalent |
| ab_eb_rand25hi_x5 | 219 | 215 | -6.0 % [-15.8, +8.6] | 0.9354 | 0.4927 | +0.00 | 0/20 | 2.18 -> 2.28 | 0.920 -> 0.934 | not demonstrated |
| ab_ec_r70_x10 | 125 | 124 | +0.2 % [-4.6, +7.6] | 1.0000 | 0.1650 | +0.00 | 0/20 | 1.83 -> 1.92 | 0.882 -> 0.887 | not demonstrated |

## AB: fixedno5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 162 | 163 | +0.0 % [-0.9, +0.2] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.29 -> 1.35 | 0.876 -> 0.881 | equivalent |
| ab_ea_i100_x30 | 62 | 62 | -2.4 % [-4.7, -1.1] | 0.0003 | 0.0322 | +0.00 | 0/20 | 0.82 -> 0.92 | 0.712 -> 0.738 | equivalent |
| ab_eb_rand25hi_x5 | 219 | 211 | -6.2 % [-13.0, -1.8] | 0.3162 | 0.6892 | +0.00 | 0/20 | 2.18 -> 2.29 | 0.920 -> 0.932 | not demonstrated |
| ab_ec_r70_x10 | 125 | 124 | +0.1 % [-3.6, +2.8] | 1.0000 | 0.0759 | +0.00 | 0/20 | 1.83 -> 1.99 | 0.882 -> 0.886 | not demonstrated |

## AB: fixedno6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 162 | 163 | +0.0 % [-0.9, +0.2] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.29 -> 1.35 | 0.876 -> 0.881 | equivalent |
| ab_ea_i100_x30 | 62 | 62 | -2.4 % [-4.7, -1.1] | 0.0003 | 0.0322 | +0.00 | 0/20 | 0.82 -> 0.92 | 0.712 -> 0.738 | equivalent |
| ab_eb_rand25hi_x5 | 219 | 211 | -6.2 % [-13.0, -1.8] | 0.3162 | 0.6892 | +0.00 | 0/20 | 2.18 -> 2.29 | 0.920 -> 0.932 | not demonstrated |
| ab_ec_r70_x10 | 125 | 124 | +0.1 % [-3.6, +2.8] | 1.0000 | 0.0759 | +0.00 | 0/20 | 1.83 -> 1.99 | 0.882 -> 0.886 | not demonstrated |

## AB: dnhp1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 162 | 163 | +0.0 % [-0.5, +0.9] | 1.0000 | 0.0012 | +0.00 | 0/20 | 1.29 -> 1.35 | 0.876 -> 0.883 | equivalent |
| ab_ea_i100_x30 | 62 | 61 | -2.2 % [-3.9, -1.1] | 0.0723 | 0.0041 | +0.00 | 0/20 | 0.82 -> 0.91 | 0.712 -> 0.743 | equivalent |
| ab_eb_rand25hi_x5 | 219 | 219 | -6.0 % [-15.8, +10.2] | 1.0000 | 0.4492 | +0.00 | 0/20 | 2.18 -> 2.28 | 0.920 -> 0.934 | not demonstrated |
| ab_ec_r70_x10 | 125 | 125 | +0.2 % [-6.5, +8.7] | 1.0000 | 0.1650 | +0.00 | 0/20 | 1.83 -> 1.93 | 0.882 -> 0.889 | not demonstrated |

## AB: dnhp2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 162 | 160 | -4.9 % [-7.9, -2.0] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.29 -> 1.45 | 0.876 -> 0.865 | not demonstrated |
| ab_ea_i100_x30 | 62 | 59 | -6.5 % [-9.7, -5.1] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.82 -> 1.01 | 0.712 -> 0.740 | not demonstrated |
| ab_eb_rand25hi_x5 | 219 | 181 | -20.8 % [-28.9, -11.8] | 0.0001 | 1.0000 | -0.06 | 0/20 | 2.18 -> 2.50 | 0.920 -> 0.890 | SDN loses |
| ab_ec_r70_x10 | 125 | 122 | -2.2 % [-9.7, +6.5] | 0.4749 | 1.0000 | -0.01 | 0/20 | 1.83 -> 2.00 | 0.882 -> 0.886 | not demonstrated |

## AB: dnhp3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 162 | 160 | -4.9 % [-7.9, -2.9] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.29 -> 1.45 | 0.876 -> 0.865 | not demonstrated |
| ab_ea_i100_x30 | 62 | 59 | -7.4 % [-11.9, -6.2] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.82 -> 1.01 | 0.712 -> 0.740 | not demonstrated |
| ab_eb_rand25hi_x5 | 219 | 167 | -25.0 % [-31.1, -16.4] | 0.0001 | 1.0000 | -0.07 | 0/20 | 2.18 -> 2.50 | 0.920 -> 0.895 | SDN loses |
| ab_ec_r70_x10 | 125 | 118 | -6.1 % [-11.6, -2.7] | 0.0064 | 1.0000 | +0.00 | 0/20 | 1.83 -> 2.07 | 0.882 -> 0.879 | not demonstrated |

## AB: dnhp4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 162 | 161 | -6.3 % [-7.6, -3.4] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.29 -> 1.45 | 0.876 -> 0.871 | not demonstrated |
| ab_ea_i100_x30 | 62 | 59 | -7.0 % [-8.6, -5.7] | 0.0005 | 1.0000 | -0.00 | 0/20 | 0.82 -> 1.03 | 0.712 -> 0.744 | not demonstrated |
| ab_eb_rand25hi_x5 | 219 | 165 | -29.6 % [-33.8, -6.9] | 0.0005 | 1.0000 | -0.07 | 0/20 | 2.18 -> 2.51 | 0.920 -> 0.891 | SDN loses |
| ab_ec_r70_x10 | 125 | 116 | -12.4 % [-17.2, -7.5] | 0.0005 | 1.0000 | +0.00 | 0/20 | 1.83 -> 2.12 | 0.882 -> 0.861 | SDN loses |

## AB: dnhp5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 162 | 160 | -4.9 % [-7.9, -2.9] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.29 -> 1.45 | 0.876 -> 0.865 | not demonstrated |
| ab_ea_i100_x30 | 62 | 59 | -7.4 % [-11.9, -6.2] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.82 -> 1.01 | 0.712 -> 0.740 | not demonstrated |
| ab_eb_rand25hi_x5 | 219 | 167 | -25.0 % [-31.1, -16.4] | 0.0001 | 1.0000 | -0.07 | 0/20 | 2.18 -> 2.50 | 0.920 -> 0.895 | SDN loses |
| ab_ec_r70_x10 | 125 | 118 | -6.1 % [-11.6, -2.7] | 0.0064 | 1.0000 | +0.00 | 0/20 | 1.83 -> 2.07 | 0.882 -> 0.879 | not demonstrated |

## AB: dnhp6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 162 | 160 | -4.9 % [-7.9, -2.9] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.29 -> 1.45 | 0.876 -> 0.865 | not demonstrated |
| ab_ea_i100_x30 | 62 | 59 | -7.4 % [-11.9, -6.2] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.82 -> 1.01 | 0.712 -> 0.740 | not demonstrated |
| ab_eb_rand25hi_x5 | 219 | 167 | -25.0 % [-31.1, -16.4] | 0.0001 | 1.0000 | -0.07 | 0/20 | 2.18 -> 2.50 | 0.920 -> 0.895 | SDN loses |
| ab_ec_r70_x10 | 125 | 118 | -6.1 % [-11.6, -2.7] | 0.0064 | 1.0000 | +0.00 | 0/20 | 1.83 -> 2.07 | 0.882 -> 0.879 | not demonstrated |

## AB: energyraw vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 162 | 220 | +33.4 % [+0.0, +37.6] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.29 -> 1.29 | 0.876 -> 0.913 | SDN wins |
| ab_ea_i100_x30 | 62 | 91 | +43.5 % [+0.0, +47.3] | 0.0010 | 1.0000 | +0.00 | 0/20 | 0.82 -> 0.83 | 0.712 -> 0.803 | SDN wins |
| ab_eb_rand25hi_x5 | 219 | 264 | +19.9 % [+6.5, +25.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.18 -> 2.26 | 0.920 -> 0.941 | SDN wins |
| ab_ec_r70_x10 | 125 | 158 | +24.9 % [+19.0, +29.2] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.83 -> 1.87 | 0.882 -> 0.913 | SDN wins |

