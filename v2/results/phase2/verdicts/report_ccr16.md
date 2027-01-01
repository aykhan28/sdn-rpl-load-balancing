# Phase 2 energy: arm vs base (parameters `ccr16`)

Lifetime to the first client battery; seed-paired; Holm within group and arm. Rule: docs/PHASE2_PLAN.md.

## EA: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 408 | 390 | -4.5 % [-6.3, -2.3] | 0.0002 | 1.0000 | +0.00 | 0/20 | 9.67 -> 10.08 | 0.996 -> 0.993 | not demonstrated |
| ea_i100_x5 | 240 | 235 | -2.4 % [-3.2, -1.9] | 0.0002 | 0.0001 | +0.00 | 0/20 | 2.37 -> 2.52 | 0.957 -> 0.951 | equivalent |
| ea_i100_x10 | 157 | 156 | -3.5 % [-4.2, -1.6] | 0.0000 | 0.0687 | +0.00 | 0/20 | 1.45 -> 1.60 | 0.899 -> 0.902 | not demonstrated |
| ea_i100_x20 | 90 | 87 | -3.9 % [-4.9, -3.1] | 0.0000 | 0.2919 | +0.00 | 0/20 | 1.00 -> 1.17 | 0.797 -> 0.812 | not demonstrated |
| ea_i100_x30 | 61 | 57 | -6.4 % [-8.1, -5.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.88 -> 1.08 | 0.739 -> 0.763 | not demonstrated |
| ea_i75_x1 | 406 | 394 | -3.9 % [-6.5, -2.0] | 0.0001 | 1.0000 | +0.00 | 0/20 | 9.63 -> 9.99 | 0.996 -> 0.992 | not demonstrated |
| ea_i75_x5 | 239 | 237 | -1.5 % [-2.6, -0.8] | 0.0057 | 0.0001 | +0.00 | 0/20 | 2.36 -> 2.51 | 0.957 -> 0.955 | equivalent |
| ea_i75_x10 | 160 | 158 | -1.5 % [-2.7, -0.3] | 0.0029 | 0.0046 | +0.00 | 0/20 | 1.43 -> 1.52 | 0.901 -> 0.904 | equivalent |
| ea_i75_x20 | 92 | 90 | -2.6 % [-3.3, -1.8] | 0.0000 | 0.0604 | +0.00 | 0/20 | 0.98 -> 1.13 | 0.797 -> 0.812 | not demonstrated |
| ea_i75_x30 | 63 | 62 | -2.2 % [-3.3, -1.7] | 0.0001 | 0.6527 | +0.00 | 0/20 | 0.85 -> 1.00 | 0.735 -> 0.760 | not demonstrated |
| ea_i50_x1 | 408 | 393 | -3.4 % [-5.0, -1.8] | 0.0001 | 0.2655 | +0.00 | 0/20 | 9.62 -> 9.96 | 0.996 -> 0.992 | not demonstrated |
| ea_i50_x5 | 241 | 236 | -2.2 % [-3.1, -1.7] | 0.0016 | 0.0046 | +0.00 | 0/20 | 2.36 -> 2.51 | 0.957 -> 0.950 | equivalent |
| ea_i50_x10 | 158 | 158 | -0.8 % [-1.2, -0.0] | 0.0242 | 0.0046 | +0.00 | 0/20 | 1.42 -> 1.56 | 0.896 -> 0.904 | equivalent |
| ea_i50_x20 | 93 | 92 | -0.7 % [-1.2, -0.3] | 0.0095 | 0.0604 | +0.00 | 0/20 | 0.97 -> 1.10 | 0.796 -> 0.819 | not demonstrated |
| ea_i50_x30 | 64 | 65 | -0.4 % [-1.2, +0.4] | 0.1893 | 0.6527 | +0.00 | 0/20 | 0.83 -> 0.96 | 0.732 -> 0.757 | not demonstrated |

## EA: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 408 | 390 | -4.5 % [-6.3, -2.3] | 0.0002 | 1.0000 | +0.00 | 0/20 | 9.67 -> 10.08 | 0.996 -> 0.993 | not demonstrated |
| ea_i100_x5 | 240 | 235 | -2.4 % [-3.2, -1.9] | 0.0002 | 0.0001 | +0.00 | 0/20 | 2.37 -> 2.52 | 0.957 -> 0.951 | equivalent |
| ea_i100_x10 | 157 | 156 | -3.5 % [-4.2, -1.6] | 0.0000 | 0.0687 | +0.00 | 0/20 | 1.45 -> 1.60 | 0.899 -> 0.902 | not demonstrated |
| ea_i100_x20 | 90 | 86 | -4.2 % [-5.0, -3.1] | 0.0000 | 0.4949 | +0.00 | 0/20 | 1.00 -> 1.17 | 0.797 -> 0.812 | not demonstrated |
| ea_i100_x30 | 61 | 57 | -6.4 % [-8.1, -5.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.88 -> 1.08 | 0.739 -> 0.763 | not demonstrated |
| ea_i75_x1 | 406 | 394 | -3.9 % [-6.1, -2.0] | 0.0001 | 1.0000 | +0.00 | 0/20 | 9.63 -> 9.99 | 0.996 -> 0.992 | not demonstrated |
| ea_i75_x5 | 239 | 237 | -1.5 % [-2.6, -0.8] | 0.0057 | 0.0001 | +0.00 | 0/20 | 2.36 -> 2.51 | 0.957 -> 0.955 | equivalent |
| ea_i75_x10 | 160 | 158 | -1.5 % [-2.7, -0.3] | 0.0029 | 0.0046 | +0.00 | 0/20 | 1.43 -> 1.52 | 0.901 -> 0.904 | equivalent |
| ea_i75_x20 | 92 | 90 | -2.6 % [-3.3, -1.8] | 0.0000 | 0.0604 | +0.00 | 0/20 | 0.98 -> 1.13 | 0.797 -> 0.812 | not demonstrated |
| ea_i75_x30 | 63 | 62 | -2.2 % [-3.3, -1.7] | 0.0001 | 0.6527 | +0.00 | 0/20 | 0.85 -> 1.00 | 0.735 -> 0.760 | not demonstrated |
| ea_i50_x1 | 408 | 394 | -3.4 % [-4.7, -1.8] | 0.0001 | 0.1035 | +0.00 | 0/20 | 9.62 -> 9.96 | 0.996 -> 0.992 | not demonstrated |
| ea_i50_x5 | 241 | 235 | -2.3 % [-3.4, -1.7] | 0.0016 | 0.0046 | +0.00 | 0/20 | 2.36 -> 2.51 | 0.957 -> 0.950 | equivalent |
| ea_i50_x10 | 158 | 158 | -0.8 % [-1.2, -0.0] | 0.0242 | 0.0046 | +0.00 | 0/20 | 1.42 -> 1.56 | 0.896 -> 0.904 | equivalent |
| ea_i50_x20 | 93 | 92 | -0.7 % [-1.2, -0.3] | 0.0095 | 0.0604 | +0.00 | 0/20 | 0.97 -> 1.10 | 0.796 -> 0.819 | not demonstrated |
| ea_i50_x30 | 64 | 65 | -0.4 % [-1.2, +0.4] | 0.1893 | 0.6527 | +0.00 | 0/20 | 0.83 -> 0.96 | 0.732 -> 0.757 | not demonstrated |

## EA: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 408 | 404 | -2.9 % [-3.9, -0.6] | 0.0072 | 0.0007 | +0.00 | 0/20 | 9.67 -> 9.88 | 0.996 -> 0.994 | equivalent |
| ea_i100_x5 | 240 | 239 | -0.4 % [-1.0, +0.0] | 0.1420 | 0.0000 | +0.00 | 0/20 | 2.37 -> 2.45 | 0.957 -> 0.958 | equivalent |
| ea_i100_x10 | 157 | 156 | -0.3 % [-0.9, -0.0] | 0.0072 | 0.0000 | +0.00 | 0/20 | 1.45 -> 1.51 | 0.899 -> 0.904 | equivalent |
| ea_i100_x20 | 90 | 88 | -1.6 % [-2.5, -0.4] | 0.0015 | 0.0000 | +0.00 | 0/20 | 1.00 -> 1.08 | 0.797 -> 0.809 | equivalent |
| ea_i100_x30 | 61 | 60 | -3.1 % [-3.6, -2.1] | 0.0001 | 0.0006 | +0.00 | 0/20 | 0.88 -> 0.97 | 0.739 -> 0.758 | equivalent |
| ea_i75_x1 | 406 | 403 | -1.0 % [-3.0, -0.5] | 0.0042 | 0.0000 | +0.00 | 0/20 | 9.63 -> 9.90 | 0.996 -> 0.994 | equivalent |
| ea_i75_x5 | 239 | 239 | -0.4 % [-0.8, +0.4] | 0.8828 | 0.0000 | +0.00 | 0/20 | 2.36 -> 2.45 | 0.957 -> 0.958 | equivalent |
| ea_i75_x10 | 160 | 159 | -0.4 % [-1.0, +0.0] | 0.0758 | 0.0000 | +0.00 | 0/20 | 1.43 -> 1.50 | 0.901 -> 0.907 | equivalent |
| ea_i75_x20 | 92 | 91 | -0.4 % [-1.0, -0.1] | 0.0303 | 0.0000 | +0.00 | 0/20 | 0.98 -> 1.05 | 0.797 -> 0.813 | equivalent |
| ea_i75_x30 | 63 | 63 | -1.3 % [-1.6, -0.5] | 0.0303 | 0.0007 | +0.00 | 0/20 | 0.85 -> 0.92 | 0.735 -> 0.760 | equivalent |
| ea_i50_x1 | 408 | 406 | -0.7 % [-1.5, +0.2] | 0.1812 | 0.0000 | +0.00 | 0/20 | 9.62 -> 9.85 | 0.996 -> 0.994 | equivalent |
| ea_i50_x5 | 241 | 241 | +0.0 % [-0.8, +0.5] | 1.0000 | 0.0000 | +0.00 | 0/20 | 2.36 -> 2.44 | 0.957 -> 0.958 | equivalent |
| ea_i50_x10 | 158 | 159 | +0.5 % [-0.2, +0.7] | 0.7574 | 0.0000 | +0.00 | 0/20 | 1.42 -> 1.49 | 0.896 -> 0.904 | equivalent |
| ea_i50_x20 | 93 | 93 | +0.0 % [-0.1, +0.2] | 1.0000 | 0.0000 | +0.00 | 0/20 | 0.97 -> 1.02 | 0.796 -> 0.812 | equivalent |
| ea_i50_x30 | 64 | 65 | +0.3 % [+0.1, +0.9] | 0.0042 | 0.0000 | +0.00 | 0/20 | 0.83 -> 0.89 | 0.732 -> 0.762 | equivalent |

## EA: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 408 | 432 | +5.1 % [+3.6, +5.9] | 0.0007 | 1.0000 | +0.00 | 0/20 | 9.67 -> 9.77 | 0.996 -> 0.996 | not demonstrated |
| ea_i100_x5 | 240 | 294 | +22.1 % [+20.0, +23.6] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.37 -> 2.39 | 0.957 -> 0.972 | SDN wins |
| ea_i100_x10 | 157 | 210 | +32.2 % [+0.0, +33.8] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.45 -> 1.45 | 0.899 -> 0.933 | SDN wins |
| ea_i100_x20 | 90 | 128 | +41.8 % [+39.5, +43.8] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.00 -> 1.01 | 0.797 -> 0.864 | SDN wins |
| ea_i100_x30 | 61 | 88 | +41.1 % [+0.0, +43.5] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.88 -> 0.89 | 0.739 -> 0.816 | SDN wins |
| ea_i75_x1 | 406 | 433 | +5.8 % [+3.1, +6.5] | 0.0007 | 1.0000 | +0.00 | 0/20 | 9.63 -> 9.70 | 0.996 -> 0.996 | not demonstrated |
| ea_i75_x5 | 239 | 296 | +23.0 % [+22.3, +23.9] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.36 -> 2.38 | 0.957 -> 0.972 | SDN wins |
| ea_i75_x10 | 160 | 211 | +30.2 % [+0.0, +32.8] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.43 -> 1.44 | 0.901 -> 0.932 | SDN wins |
| ea_i75_x20 | 92 | 130 | +41.1 % [+39.7, +42.1] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.98 -> 0.99 | 0.797 -> 0.863 | SDN wins |
| ea_i75_x30 | 63 | 91 | +42.4 % [+0.0, +44.8] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.85 -> 0.85 | 0.735 -> 0.812 | SDN wins |
| ea_i50_x1 | 408 | 431 | +5.2 % [+3.5, +6.1] | 0.0007 | 1.0000 | +0.00 | 0/20 | 9.62 -> 9.68 | 0.996 -> 0.996 | not demonstrated |
| ea_i50_x5 | 241 | 297 | +22.9 % [+21.2, +24.0] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.36 -> 2.37 | 0.957 -> 0.972 | SDN wins |
| ea_i50_x10 | 158 | 212 | +32.5 % [+0.0, +34.7] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.42 -> 1.43 | 0.896 -> 0.933 | SDN wins |
| ea_i50_x20 | 93 | 132 | +42.2 % [+41.3, +43.5] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.97 -> 0.97 | 0.796 -> 0.864 | SDN wins |
| ea_i50_x30 | 64 | 94 | +44.7 % [+0.0, +46.7] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.83 -> 0.83 | 0.732 -> 0.813 | SDN wins |

## EB: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 264 | 268 | +0.0 % [-2.5, +6.5] | 0.9748 | 1.0000 | -0.04 | 0/20 | 5.83 -> 6.13 | 0.968 -> 0.967 | not demonstrated |
| eb_grid25_x5 | 155 | 168 | +1.2 % [-0.8, +6.3] | 0.4341 | 1.0000 | -0.03 | 0/20 | 3.00 -> 3.18 | 0.901 -> 0.910 | not demonstrated |
| eb_grid25_x10 | 92 | 95 | +0.0 % [-6.4, +9.5] | 0.9748 | 1.0000 | -0.21 | 0/20 | 2.18 -> 2.32 | 0.834 -> 0.847 | not demonstrated |
| eb_rand25lo_x2 | 363 | 300 | -13.9 % [-19.0, -7.4] | 0.0087 | 1.0000 | -0.11 | 0/20 | 5.14 -> 5.52 | 0.994 -> 0.980 | SDN loses |
| eb_rand25lo_x5 | 280 | 186 | -22.4 % [-32.1, -19.2] | 0.0009 | 1.0000 | -0.05 | 0/20 | 2.36 -> 2.62 | 0.979 -> 0.933 | SDN loses |
| eb_rand25lo_x10 | 191 | 141 | -19.0 % [-28.8, -5.6] | 0.0217 | 1.0000 | -0.04 | 0/20 | 1.48 -> 1.62 | 0.946 -> 0.909 | SDN loses |
| eb_rand25hi_x2 | 320 | 291 | -7.3 % [-16.4, +0.2] | 0.0985 | 1.0000 | -0.08 | 0/20 | 5.23 -> 5.53 | 0.986 -> 0.977 | not demonstrated |
| eb_rand25hi_x5 | 214 | 170 | -18.3 % [-24.7, -10.8] | 0.0026 | 1.0000 | -0.07 | 0/20 | 2.51 -> 2.70 | 0.952 -> 0.929 | SDN loses |
| eb_rand25hi_x10 | 143 | 108 | -25.4 % [-28.3, -20.0] | 0.0001 | 1.0000 | -0.05 | 0/20 | 1.65 -> 1.84 | 0.912 -> 0.854 | SDN loses |
| eb_rand50hi_x2 | 205 | 199 | -5.8 % [-12.4, +0.0] | 0.1938 | 1.0000 | -0.14 | 0/20 | 5.96 -> 6.27 | 0.953 -> 0.947 | not demonstrated |
| eb_rand50hi_x5 | 103 | 103 | -9.2 % [-18.3, +0.0] | 0.0985 | 1.0000 | -0.10 | 0/20 | 3.17 -> 3.36 | 0.849 -> 0.839 | not demonstrated |
| eb_rand50hi_x10 | 53 | 49 | -2.1 % [-10.1, +0.0] | 0.1477 | 1.0000 | -0.16 | 1/20 | 2.62 -> 2.77 | 0.748 -> 0.747 | not demonstrated |

## EB: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 264 | 268 | +0.0 % [-2.5, +6.5] | 0.9748 | 1.0000 | -0.04 | 0/20 | 5.83 -> 6.13 | 0.968 -> 0.967 | not demonstrated |
| eb_grid25_x5 | 155 | 168 | +1.2 % [-0.8, +6.3] | 0.4341 | 1.0000 | -0.03 | 0/20 | 3.00 -> 3.18 | 0.901 -> 0.910 | not demonstrated |
| eb_grid25_x10 | 92 | 95 | +0.0 % [-6.4, +9.5] | 0.9748 | 1.0000 | -0.21 | 0/20 | 2.18 -> 2.32 | 0.834 -> 0.847 | not demonstrated |
| eb_rand25lo_x2 | 363 | 300 | -13.9 % [-19.0, -7.4] | 0.0087 | 1.0000 | -0.11 | 0/20 | 5.14 -> 5.52 | 0.994 -> 0.980 | SDN loses |
| eb_rand25lo_x5 | 280 | 186 | -22.4 % [-32.1, -19.2] | 0.0009 | 1.0000 | -0.05 | 0/20 | 2.36 -> 2.62 | 0.979 -> 0.933 | SDN loses |
| eb_rand25lo_x10 | 191 | 141 | -19.0 % [-28.8, -5.6] | 0.0217 | 1.0000 | -0.04 | 0/20 | 1.48 -> 1.62 | 0.946 -> 0.909 | SDN loses |
| eb_rand25hi_x2 | 320 | 291 | -7.3 % [-16.4, +0.2] | 0.0985 | 1.0000 | -0.08 | 0/20 | 5.23 -> 5.53 | 0.986 -> 0.977 | not demonstrated |
| eb_rand25hi_x5 | 214 | 170 | -18.3 % [-24.7, -10.8] | 0.0026 | 1.0000 | -0.07 | 0/20 | 2.51 -> 2.70 | 0.952 -> 0.929 | SDN loses |
| eb_rand25hi_x10 | 143 | 108 | -25.4 % [-28.3, -20.0] | 0.0001 | 1.0000 | -0.05 | 0/20 | 1.65 -> 1.84 | 0.912 -> 0.854 | SDN loses |
| eb_rand50hi_x2 | 205 | 199 | -5.8 % [-12.4, +0.0] | 0.1938 | 1.0000 | -0.14 | 0/20 | 5.96 -> 6.27 | 0.953 -> 0.947 | not demonstrated |
| eb_rand50hi_x5 | 103 | 103 | -9.2 % [-18.3, +0.0] | 0.0985 | 1.0000 | -0.10 | 0/20 | 3.17 -> 3.36 | 0.849 -> 0.839 | not demonstrated |
| eb_rand50hi_x10 | 53 | 48 | -2.5 % [-16.9, +0.0] | 0.1013 | 1.0000 | -0.13 | 1/20 | 2.62 -> 2.77 | 0.748 -> 0.743 | not demonstrated |

## EB: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 264 | 285 | +8.1 % [+1.0, +12.1] | 0.0021 | 1.0000 | +0.00 | 0/20 | 5.83 -> 5.96 | 0.968 -> 0.974 | not demonstrated |
| eb_grid25_x5 | 155 | 176 | +12.8 % [+3.7, +21.1] | 0.0008 | 1.0000 | +0.00 | 0/20 | 3.00 -> 3.04 | 0.901 -> 0.917 | SDN wins |
| eb_grid25_x10 | 92 | 103 | +10.3 % [+4.0, +17.2] | 0.0005 | 1.0000 | +0.00 | 0/20 | 2.18 -> 2.16 | 0.834 -> 0.847 | SDN wins |
| eb_rand25lo_x2 | 363 | 358 | +0.0 % [-2.1, +0.0] | 1.0000 | 0.0094 | +0.00 | 0/20 | 5.14 -> 5.21 | 0.994 -> 0.993 | equivalent |
| eb_rand25lo_x5 | 280 | 279 | +0.0 % [+0.0, +0.9] | 1.0000 | 0.2041 | +0.00 | 0/20 | 2.36 -> 2.37 | 0.979 -> 0.977 | not demonstrated |
| eb_rand25lo_x10 | 191 | 177 | -0.2 % [-1.7, +0.0] | 1.0000 | 0.0641 | +0.00 | 0/20 | 1.48 -> 1.49 | 0.946 -> 0.940 | not demonstrated |
| eb_rand25hi_x2 | 320 | 308 | -1.1 % [-7.7, +2.2] | 1.0000 | 0.9110 | -0.08 | 0/20 | 5.23 -> 5.42 | 0.986 -> 0.985 | not demonstrated |
| eb_rand25hi_x5 | 214 | 211 | -4.2 % [-10.2, +4.1] | 1.0000 | 1.0000 | +0.00 | 0/20 | 2.51 -> 2.59 | 0.952 -> 0.959 | not demonstrated |
| eb_rand25hi_x10 | 143 | 138 | -1.9 % [-11.2, +2.7] | 1.0000 | 1.0000 | +0.00 | 0/20 | 1.65 -> 1.68 | 0.912 -> 0.906 | not demonstrated |
| eb_rand50hi_x2 | 205 | 213 | +3.1 % [-0.1, +7.8] | 0.6994 | 1.0000 | -0.03 | 0/20 | 5.96 -> 6.06 | 0.953 -> 0.955 | not demonstrated |
| eb_rand50hi_x5 | 103 | 108 | +1.2 % [-0.4, +13.4] | 0.9081 | 1.0000 | -0.01 | 0/20 | 3.17 -> 3.19 | 0.849 -> 0.854 | not demonstrated |
| eb_rand50hi_x10 | 53 | 53 | +0.0 % [+0.0, +3.0] | 0.3516 | 1.0000 | +0.00 | 1/20 | 2.62 -> 2.63 | 0.748 -> 0.752 | not demonstrated |

## EB: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 264 | 290 | +13.6 % [+4.4, +18.0] | 0.0001 | 1.0000 | +0.00 | 0/20 | 5.83 -> 6.10 | 0.968 -> 0.972 | SDN wins |
| eb_grid25_x5 | 155 | 188 | +20.4 % [+14.8, +28.4] | 0.0000 | 1.0000 | -0.02 | 0/20 | 3.00 -> 3.12 | 0.901 -> 0.927 | SDN wins |
| eb_grid25_x10 | 92 | 115 | +22.7 % [+14.0, +30.0] | 0.0000 | 1.0000 | -0.09 | 0/20 | 2.18 -> 2.31 | 0.834 -> 0.866 | SDN wins |
| eb_rand25lo_x2 | 363 | 377 | +2.4 % [+0.0, +7.0] | 0.0007 | 1.0000 | +0.00 | 0/20 | 5.14 -> 5.24 | 0.994 -> 0.994 | not demonstrated |
| eb_rand25lo_x5 | 280 | 285 | +1.3 % [+0.0, +10.2] | 0.0020 | 1.0000 | +0.00 | 0/20 | 2.36 -> 2.37 | 0.979 -> 0.979 | not demonstrated |
| eb_rand25lo_x10 | 191 | 196 | +0.0 % [+0.0, +15.0] | 0.0093 | 1.0000 | +0.00 | 0/20 | 1.48 -> 1.48 | 0.946 -> 0.946 | not demonstrated |
| eb_rand25hi_x2 | 320 | 348 | +10.0 % [+6.9, +12.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 5.23 -> 5.31 | 0.986 -> 0.989 | SDN wins |
| eb_rand25hi_x5 | 214 | 255 | +18.7 % [+6.2, +24.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 2.51 -> 2.54 | 0.952 -> 0.966 | SDN wins |
| eb_rand25hi_x10 | 143 | 173 | +24.0 % [+8.9, +28.8] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.65 -> 1.67 | 0.912 -> 0.927 | SDN wins |
| eb_rand50hi_x2 | 205 | 244 | +15.3 % [+7.7, +21.9] | 0.0000 | 1.0000 | -0.00 | 0/20 | 5.96 -> 6.16 | 0.953 -> 0.959 | SDN wins |
| eb_rand50hi_x5 | 103 | 140 | +17.2 % [+11.7, +38.4] | 0.0000 | 1.0000 | -0.01 | 0/20 | 3.17 -> 3.29 | 0.849 -> 0.887 | SDN wins |
| eb_rand50hi_x10 | 53 | 65 | +23.1 % [+10.7, +29.4] | 0.0003 | 1.0000 | -0.27 | 1/20 | 2.62 -> 2.92 | 0.748 -> 0.792 | SDN wins |

## EB2: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 182 | 169 | -1.1 % [-12.0, +1.4] | 0.3778 | 1.0000 | -0.19 | 0/20 | 6.20 -> 6.54 | 0.924 -> 0.902 | not demonstrated |
| eb2_rand50sp_x5 | 96 | 82 | -2.9 % [-20.0, +0.2] | 0.2553 | 1.0000 | -0.06 | 0/20 | 3.48 -> 3.81 | 0.798 -> 0.769 | not demonstrated |
| eb2_rand50sp_x10 | 42 | 36 | -3.4 % [-6.7, +0.0] | 0.3162 | 1.0000 | -0.25 | 1/20 | 3.12 -> 3.59 | 0.674 -> 0.640 | not demonstrated |
| eb2_rand50dn_x2 | 257 | 236 | -4.8 % [-10.9, -0.7] | 0.0140 | 1.0000 | -0.10 | 0/20 | 5.78 -> 6.13 | 0.978 -> 0.972 | not demonstrated |
| eb2_rand50dn_x5 | 154 | 144 | -5.9 % [-13.1, +1.1] | 0.3162 | 1.0000 | -0.09 | 0/20 | 2.92 -> 3.15 | 0.923 -> 0.914 | not demonstrated |
| eb2_rand50dn_x10 | 91 | 72 | -16.2 % [-24.2, -2.1] | 0.0467 | 1.0000 | -0.15 | 0/20 | 2.07 -> 2.37 | 0.871 -> 0.841 | SDN loses |

## EB2: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 182 | 169 | -1.1 % [-12.0, +1.4] | 0.3778 | 1.0000 | -0.19 | 0/20 | 6.20 -> 6.54 | 0.924 -> 0.902 | not demonstrated |
| eb2_rand50sp_x5 | 96 | 82 | -2.9 % [-20.0, +0.2] | 0.2553 | 1.0000 | -0.06 | 0/20 | 3.48 -> 3.81 | 0.798 -> 0.769 | not demonstrated |
| eb2_rand50sp_x10 | 42 | 37 | -3.4 % [-6.7, +0.0] | 0.3162 | 1.0000 | -0.56 | 1/20 | 3.12 -> 3.55 | 0.674 -> 0.658 | not demonstrated |
| eb2_rand50dn_x2 | 257 | 236 | -4.8 % [-10.9, -0.7] | 0.0140 | 1.0000 | -0.10 | 0/20 | 5.78 -> 6.13 | 0.978 -> 0.972 | not demonstrated |
| eb2_rand50dn_x5 | 154 | 144 | -5.9 % [-13.1, +1.1] | 0.3162 | 1.0000 | -0.09 | 0/20 | 2.92 -> 3.15 | 0.923 -> 0.914 | not demonstrated |
| eb2_rand50dn_x10 | 91 | 72 | -16.2 % [-24.2, -2.1] | 0.0467 | 1.0000 | -0.15 | 0/20 | 2.07 -> 2.37 | 0.871 -> 0.841 | SDN loses |

## EB2: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 182 | 198 | +1.7 % [+0.0, +8.7] | 0.0044 | 1.0000 | +0.00 | 0/20 | 6.20 -> 6.22 | 0.924 -> 0.937 | not demonstrated |
| eb2_rand50sp_x5 | 96 | 99 | +0.0 % [-0.1, +3.6] | 0.9908 | 0.1821 | +0.00 | 0/20 | 3.48 -> 3.47 | 0.798 -> 0.820 | not demonstrated |
| eb2_rand50sp_x10 | 42 | 42 | +0.0 % [+0.0, +1.3] | 0.9908 | 0.1821 | +0.00 | 1/20 | 3.12 -> 3.08 | 0.674 -> 0.669 | not demonstrated |
| eb2_rand50dn_x2 | 257 | 264 | +1.7 % [-3.4, +5.4] | 0.9908 | 0.1821 | +0.00 | 0/20 | 5.78 -> 5.89 | 0.978 -> 0.979 | not demonstrated |
| eb2_rand50dn_x5 | 154 | 166 | +3.7 % [-0.7, +10.1] | 0.1291 | 1.0000 | -0.00 | 0/20 | 2.92 -> 2.93 | 0.923 -> 0.933 | not demonstrated |
| eb2_rand50dn_x10 | 91 | 92 | +0.0 % [+0.0, +6.2] | 0.7637 | 0.5791 | +0.00 | 0/20 | 2.07 -> 2.09 | 0.871 -> 0.879 | not demonstrated |

## EB2: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 182 | 216 | +21.8 % [+10.6, +26.5] | 0.0000 | 1.0000 | -0.03 | 0/20 | 6.20 -> 6.32 | 0.924 -> 0.938 | SDN wins |
| eb2_rand50sp_x5 | 96 | 117 | +25.0 % [+7.7, +34.0] | 0.0000 | 1.0000 | -0.01 | 0/20 | 3.48 -> 3.58 | 0.798 -> 0.840 | SDN wins |
| eb2_rand50sp_x10 | 42 | 44 | +12.7 % [+1.9, +20.2] | 0.0004 | 1.0000 | -0.16 | 1/20 | 3.12 -> 3.29 | 0.674 -> 0.717 | SDN wins |
| eb2_rand50dn_x2 | 257 | 290 | +11.8 % [+8.1, +16.2] | 0.0000 | 1.0000 | +0.00 | 0/20 | 5.78 -> 5.89 | 0.978 -> 0.982 | SDN wins |
| eb2_rand50dn_x5 | 154 | 190 | +21.8 % [+15.7, +36.0] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.92 -> 2.96 | 0.923 -> 0.944 | SDN wins |
| eb2_rand50dn_x10 | 91 | 109 | +19.5 % [+6.0, +28.1] | 0.0003 | 1.0000 | -0.01 | 0/20 | 2.07 -> 2.16 | 0.871 -> 0.882 | SDN wins |

## EC: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 227 | 220 | -3.4 % [-3.9, -1.9] | 0.0012 | 0.3299 | +0.00 | 0/20 | 2.46 -> 2.63 | 0.954 -> 0.951 | not demonstrated |
| ec_r90_x10 | 145 | 142 | -3.0 % [-3.7, -1.6] | 0.0000 | 0.8937 | +0.00 | 0/20 | 1.52 -> 1.67 | 0.889 -> 0.886 | not demonstrated |
| ec_r70_x5 | 198 | 193 | -4.2 % [-9.0, -0.6] | 0.0479 | 1.0000 | +0.00 | 0/20 | 2.75 -> 2.98 | 0.946 -> 0.935 | not demonstrated |
| ec_r70_x10 | 126 | 123 | -4.4 % [-11.0, +0.8] | 0.0479 | 1.0000 | +0.00 | 0/20 | 1.79 -> 2.02 | 0.889 -> 0.882 | not demonstrated |

## EC: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 227 | 220 | -3.1 % [-3.8, -1.5] | 0.0014 | 0.0800 | +0.00 | 0/20 | 2.46 -> 2.63 | 0.954 -> 0.951 | not demonstrated |
| ec_r90_x10 | 145 | 142 | -3.0 % [-3.7, -1.6] | 0.0000 | 0.8937 | +0.00 | 0/20 | 1.52 -> 1.67 | 0.889 -> 0.888 | not demonstrated |
| ec_r70_x5 | 198 | 193 | -4.2 % [-9.0, -0.6] | 0.0479 | 1.0000 | +0.00 | 0/20 | 2.75 -> 2.98 | 0.946 -> 0.935 | not demonstrated |
| ec_r70_x10 | 126 | 123 | -4.4 % [-11.0, +0.8] | 0.0479 | 1.0000 | +0.00 | 0/20 | 1.79 -> 2.02 | 0.889 -> 0.882 | not demonstrated |

## EC: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 227 | 227 | -0.1 % [-0.9, +0.2] | 1.0000 | 0.0005 | +0.00 | 0/20 | 2.46 -> 2.56 | 0.954 -> 0.956 | equivalent |
| ec_r90_x10 | 145 | 144 | -0.3 % [-1.3, +0.2] | 0.1975 | 0.0000 | +0.00 | 0/20 | 1.52 -> 1.60 | 0.889 -> 0.893 | equivalent |
| ec_r70_x5 | 198 | 198 | -0.4 % [-2.3, +1.5] | 1.0000 | 0.0005 | +0.00 | 0/20 | 2.75 -> 2.86 | 0.946 -> 0.947 | equivalent |
| ec_r70_x10 | 126 | 128 | -0.1 % [-2.9, +3.6] | 1.0000 | 0.0164 | +0.00 | 0/20 | 1.79 -> 1.91 | 0.889 -> 0.897 | equivalent |

## EC: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 227 | 278 | +20.7 % [+13.0, +22.2] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.46 -> 2.48 | 0.954 -> 0.968 | SDN wins |
| ec_r90_x10 | 145 | 193 | +28.7 % [+9.4, +34.1] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.52 -> 1.53 | 0.889 -> 0.924 | SDN wins |
| ec_r70_x5 | 198 | 234 | +12.0 % [+1.2, +19.2] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.75 -> 2.79 | 0.946 -> 0.958 | SDN wins |
| ec_r70_x10 | 126 | 154 | +19.8 % [+12.3, +24.2] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.79 -> 1.81 | 0.889 -> 0.910 | SDN wins |

## ED: jain vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 212 | 163 | -18.4 % [-23.9, -5.2] | 0.0000 | 1.0000 | -0.02 | 0/20 | 1.38 -> 1.57 | 0.931 -> 0.898 | SDN loses |
| ed_rep_x10 | 217 | 181 | -19.4 % [-32.0, -12.3] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.40 -> 1.68 | 0.952 -> 0.922 | SDN loses |
| ed_once_x20 | 128 | 92 | -11.7 % [-27.1, -5.7] | 0.0000 | 1.0000 | -0.01 | 0/20 | 0.96 -> 1.18 | 0.855 -> 0.802 | SDN loses |
| ed_rep_x20 | 132 | 108 | -17.0 % [-27.2, -6.2] | 0.0000 | 1.0000 | -0.21 | 0/20 | 0.97 -> 1.23 | 0.898 -> 0.865 | SDN loses |

## ED: dnh vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 212 | 163 | -18.4 % [-23.9, -5.2] | 0.0000 | 1.0000 | -0.02 | 0/20 | 1.38 -> 1.57 | 0.931 -> 0.898 | SDN loses |
| ed_rep_x10 | 217 | 181 | -19.4 % [-32.0, -12.3] | 0.0000 | 1.0000 | -0.22 | 0/20 | 1.40 -> 1.68 | 0.952 -> 0.922 | SDN loses |
| ed_once_x20 | 128 | 93 | -8.0 % [-26.2, -5.3] | 0.0000 | 1.0000 | -0.01 | 0/20 | 0.96 -> 1.18 | 0.855 -> 0.806 | not demonstrated |
| ed_rep_x20 | 132 | 106 | -17.4 % [-27.2, -6.2] | 0.0000 | 1.0000 | -0.22 | 0/20 | 0.97 -> 1.27 | 0.898 -> 0.865 | SDN loses |

## ED: fixed vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 212 | 214 | -0.0 % [-1.1, +1.4] | 0.8983 | 0.0094 | -0.01 | 0/20 | 1.38 -> 1.46 | 0.931 -> 0.935 | equivalent |
| ed_rep_x10 | 217 | 213 | -0.5 % [-1.6, -0.0] | 0.1457 | 0.0014 | -0.05 | 0/20 | 1.40 -> 1.51 | 0.952 -> 0.956 | equivalent |
| ed_once_x20 | 128 | 127 | -1.1 % [-2.0, -0.3] | 0.0719 | 0.0094 | -0.00 | 0/20 | 0.96 -> 1.05 | 0.855 -> 0.870 | equivalent |
| ed_rep_x20 | 132 | 128 | -1.8 % [-3.5, -1.2] | 0.0359 | 0.0014 | -0.05 | 0/20 | 0.97 -> 1.08 | 0.898 -> 0.909 | equivalent |

## ED: energy vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 212 | 213 | +0.0 % [+0.0, +0.6] | 0.2334 | 0.1448 | +0.00 | 0/20 | 1.38 -> 1.38 | 0.931 -> 0.934 | not demonstrated |
| ed_rep_x10 | 217 | 253 | +16.2 % [+0.0, +18.6] | 0.0015 | 1.0000 | +0.00 | 0/20 | 1.40 -> 1.40 | 0.952 -> 0.966 | SDN wins |
| ed_once_x20 | 128 | 129 | +0.6 % [+0.1, +19.3] | 0.0133 | 1.0000 | +0.00 | 0/20 | 0.96 -> 0.97 | 0.855 -> 0.866 | not demonstrated |
| ed_rep_x20 | 132 | 162 | +23.0 % [+21.4, +31.3] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.97 -> 0.98 | 0.898 -> 0.932 | SDN wins |

## EE: jain vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 238 | 240 | +0.1 % [-1.7, +4.6] | 0.5547 | 0.0047 | +0.05 | 0/20 | 12.81 -> 12.54 | 0.924 -> 0.927 | equivalent |
| ee_kill1_x10 | 65 | 65 | +0.7 % [-0.8, +1.4] | 0.5547 | 0.0000 | +0.11 | 0/20 | 2.69 -> 2.57 | 0.627 -> 0.627 | equivalent |
| ee_kill2_x1 | 276 | 260 | -8.8 % [-21.4, +0.0] | 0.0101 | 1.0000 | -1.88 | 0/20 | 12.51 -> 13.27 | 0.952 -> 0.938 | not demonstrated |
| ee_kill2_x10 | 150 | 116 | -22.3 % [-37.2, -11.3] | 0.0000 | 1.0000 | -5.03 | 0/20 | 1.90 -> 2.31 | 0.891 -> 0.858 | SDN loses |

## EE: dnh vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 238 | 240 | +0.1 % [-1.7, +4.6] | 0.5547 | 0.0047 | +0.05 | 0/20 | 12.81 -> 12.54 | 0.924 -> 0.927 | equivalent |
| ee_kill1_x10 | 65 | 65 | +0.7 % [-0.8, +1.4] | 0.5547 | 0.0000 | +0.11 | 0/20 | 2.69 -> 2.57 | 0.627 -> 0.627 | equivalent |
| ee_kill2_x1 | 276 | 260 | -8.8 % [-21.4, +0.0] | 0.0101 | 1.0000 | -1.88 | 0/20 | 12.51 -> 13.27 | 0.952 -> 0.938 | not demonstrated |
| ee_kill2_x10 | 150 | 116 | -22.3 % [-37.2, -11.3] | 0.0000 | 1.0000 | -5.03 | 0/20 | 1.90 -> 2.31 | 0.891 -> 0.858 | SDN loses |

## EE: fixed vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 238 | 238 | +0.0 % [-0.8, +1.7] | 1.0000 | 0.0004 | -0.00 | 0/20 | 12.81 -> 12.55 | 0.924 -> 0.927 | equivalent |
| ee_kill1_x10 | 65 | 65 | +0.0 % [-0.4, +0.0] | 1.0000 | 0.0000 | -0.00 | 0/20 | 2.69 -> 2.66 | 0.627 -> 0.628 | equivalent |
| ee_kill2_x1 | 276 | 276 | +0.0 % [-0.2, +2.5] | 1.0000 | 0.0027 | -0.21 | 0/20 | 12.51 -> 12.53 | 0.952 -> 0.953 | equivalent |
| ee_kill2_x10 | 150 | 142 | -4.2 % [-9.1, +0.0] | 0.0010 | 0.6225 | -0.13 | 0/20 | 1.90 -> 1.94 | 0.891 -> 0.881 | not demonstrated |

## EE: energy vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 238 | 241 | +0.0 % [-1.0, +2.3] | 1.0000 | 0.0003 | -0.03 | 0/20 | 12.81 -> 12.83 | 0.924 -> 0.925 | equivalent |
| ee_kill1_x10 | 65 | 65 | +0.0 % [-0.8, +0.9] | 1.0000 | 0.0003 | +0.00 | 0/20 | 2.69 -> 2.58 | 0.627 -> 0.646 | equivalent |
| ee_kill2_x1 | 276 | 275 | +0.0 % [-2.1, +1.1] | 1.0000 | 0.0010 | -0.06 | 0/20 | 12.51 -> 12.54 | 0.952 -> 0.953 | equivalent |
| ee_kill2_x10 | 150 | 149 | +0.0 % [+0.0, +2.9] | 0.2725 | 0.0020 | -0.04 | 0/20 | 1.90 -> 1.90 | 0.891 -> 0.902 | equivalent |

## EF: jain vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 418 | 433 | +1.9 % [-2.3, +5.2] | 0.3118 | 0.0047 | +0.00 | 0/20 | 9.51 -> 9.60 | 0.996 -> 0.996 | equivalent |
| ef_ctrl_x10 | 158 | 160 | +1.5 % [+0.3, +2.8] | 0.0084 | 0.0000 | +0.00 | 0/20 | 1.43 -> 1.45 | 0.898 -> 0.908 | equivalent |

## EF: dnh vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 418 | 433 | +1.9 % [-2.3, +5.2] | 0.3118 | 0.0047 | +0.00 | 0/20 | 9.51 -> 9.60 | 0.996 -> 0.996 | equivalent |
| ef_ctrl_x10 | 158 | 160 | +1.5 % [+0.3, +2.8] | 0.0084 | 0.0000 | +0.00 | 0/20 | 1.43 -> 1.45 | 0.898 -> 0.908 | equivalent |

## EF: fixed vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 418 | 423 | +0.4 % [-0.1, +2.0] | 0.3496 | 0.0005 | +0.00 | 0/20 | 9.51 -> 9.57 | 0.996 -> 0.996 | equivalent |
| ef_ctrl_x10 | 158 | 159 | +0.0 % [+0.0, +0.5] | 0.3496 | 0.0000 | +0.00 | 0/20 | 1.43 -> 1.44 | 0.898 -> 0.902 | equivalent |

## EF: energy vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 418 | 452 | +7.3 % [+0.8, +10.3] | 0.0002 | 1.0000 | +0.00 | 0/20 | 9.51 -> 9.51 | 0.996 -> 0.998 | not demonstrated |
| ef_ctrl_x10 | 158 | 212 | +32.5 % [+0.0, +36.4] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.43 -> 1.43 | 0.898 -> 0.933 | SDN wins |

## EX: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 95 | 92 | -2.9 % [-4.2, -2.0] | 0.0000 | 0.1517 | +0.00 | 0/20 | 1.91 -> 2.20 | 0.801 -> 0.806 | not demonstrated |
| ex_i100_x30 | 32 | 30 | -15.1 % [-30.4, -4.5] | 0.0043 | 0.9893 | -0.28 | 0/20 | 1.47 -> 2.08 | 0.653 -> 0.717 | SDN loses |
| ex_i50_x10 | 97 | 97 | -0.1 % [-2.5, +0.5] | 0.3683 | 0.5958 | -0.00 | 0/20 | 1.85 -> 2.11 | 0.801 -> 0.821 | not demonstrated |
| ex_i50_x30 | 34 | 34 | -0.6 % [-1.5, +0.1] | 0.1063 | 0.1517 | -0.04 | 0/20 | 1.30 -> 1.61 | 0.625 -> 0.682 | not demonstrated |

## EX: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 95 | 92 | -2.9 % [-4.2, -2.0] | 0.0000 | 0.1392 | +0.00 | 0/20 | 1.91 -> 2.20 | 0.801 -> 0.806 | not demonstrated |
| ex_i100_x30 | 32 | 43 | +21.8 % [-4.8, +34.8] | 0.3162 | 0.7848 | -0.04 | 0/20 | 1.47 -> 1.79 | 0.653 -> 0.781 | not demonstrated |
| ex_i50_x10 | 97 | 97 | -0.1 % [-2.5, +0.5] | 0.3683 | 0.5958 | -0.00 | 0/20 | 1.85 -> 2.11 | 0.801 -> 0.821 | not demonstrated |
| ex_i50_x30 | 34 | 42 | +0.3 % [-0.2, +1.7] | 0.3299 | 0.1392 | -0.02 | 0/20 | 1.30 -> 1.48 | 0.625 -> 0.724 | not demonstrated |

## EX: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 95 | 94 | -0.9 % [-1.4, -0.3] | 0.0026 | 0.0000 | +0.00 | 0/20 | 1.91 -> 2.03 | 0.801 -> 0.816 | equivalent |
| ex_i100_x30 | 32 | 42 | +14.0 % [-7.6, +37.9] | 0.2108 | 0.7392 | -0.04 | 0/20 | 1.47 -> 1.81 | 0.653 -> 0.780 | not demonstrated |
| ex_i50_x10 | 97 | 97 | +0.0 % [-0.3, +0.6] | 0.5459 | 0.0000 | +0.00 | 0/20 | 1.85 -> 1.96 | 0.801 -> 0.818 | equivalent |
| ex_i50_x30 | 34 | 35 | +0.3 % [-0.0, +0.9] | 0.0887 | 0.0000 | +0.00 | 0/20 | 1.30 -> 1.41 | 0.625 -> 0.670 | equivalent |

## EX: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 95 | 135 | +41.7 % [+0.0, +43.2] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.91 -> 1.91 | 0.801 -> 0.866 | SDN wins |
| ex_i100_x30 | 32 | 47 | +39.7 % [+0.1, +49.8] | 0.0007 | 1.0000 | +0.01 | 0/20 | 1.47 -> 1.48 | 0.653 -> 0.763 | SDN wins |
| ex_i50_x10 | 97 | 138 | +42.0 % [+0.0, +43.6] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.85 -> 1.86 | 0.801 -> 0.866 | SDN wins |
| ex_i50_x30 | 34 | 52 | +45.2 % [+0.0, +52.6] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.30 -> 1.30 | 0.625 -> 0.731 | SDN wins |

## AB: fixedno1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 157 | 155 | -2.6 % [-3.2, -1.4] | 0.0000 | 0.0592 | +0.00 | 0/20 | 1.45 -> 1.58 | 0.899 -> 0.901 | not demonstrated |
| ab_ea_i100_x30 | 61 | 58 | -6.2 % [-7.3, -5.5] | 0.0010 | 1.0000 | -0.00 | 0/20 | 0.88 -> 1.08 | 0.739 -> 0.760 | not demonstrated |
| ab_eb_rand25hi_x5 | 214 | 178 | -16.1 % [-27.4, -8.1] | 0.0024 | 1.0000 | -0.06 | 0/20 | 2.51 -> 2.69 | 0.952 -> 0.936 | SDN loses |
| ab_ec_r70_x10 | 126 | 124 | -2.7 % [-9.7, -0.2] | 0.0400 | 1.0000 | +0.00 | 0/20 | 1.79 -> 1.92 | 0.889 -> 0.897 | not demonstrated |

## AB: fixedno2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 157 | 156 | -0.3 % [-0.9, -0.0] | 0.0020 | 0.0000 | +0.00 | 0/20 | 1.45 -> 1.51 | 0.899 -> 0.904 | equivalent |
| ab_ea_i100_x30 | 61 | 60 | -3.1 % [-3.6, -2.1] | 0.0000 | 0.0006 | +0.00 | 0/20 | 0.88 -> 0.97 | 0.739 -> 0.758 | equivalent |
| ab_eb_rand25hi_x5 | 214 | 217 | -4.2 % [-10.2, +8.0] | 1.0000 | 0.2729 | +0.00 | 0/20 | 2.51 -> 2.59 | 0.952 -> 0.960 | not demonstrated |
| ab_ec_r70_x10 | 126 | 128 | +1.3 % [-2.9, +3.6] | 1.0000 | 0.0328 | -0.01 | 0/20 | 1.79 -> 1.92 | 0.889 -> 0.897 | equivalent |

## AB: fixedno3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 157 | 156 | -0.3 % [-0.9, -0.0] | 0.0020 | 0.0000 | +0.00 | 0/20 | 1.45 -> 1.51 | 0.899 -> 0.904 | equivalent |
| ab_ea_i100_x30 | 61 | 60 | -3.1 % [-3.6, -2.1] | 0.0000 | 0.0006 | +0.00 | 0/20 | 0.88 -> 0.97 | 0.739 -> 0.758 | equivalent |
| ab_eb_rand25hi_x5 | 214 | 211 | -4.2 % [-10.2, +4.1] | 0.8609 | 0.3108 | +0.00 | 0/20 | 2.51 -> 2.59 | 0.952 -> 0.959 | not demonstrated |
| ab_ec_r70_x10 | 126 | 128 | -0.1 % [-2.9, +3.6] | 0.9217 | 0.0328 | +0.00 | 0/20 | 1.79 -> 1.91 | 0.889 -> 0.897 | equivalent |

## AB: fixedno4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 157 | 156 | -0.6 % [-1.5, -0.1] | 0.0054 | 0.0000 | +0.00 | 0/20 | 1.45 -> 1.50 | 0.899 -> 0.903 | equivalent |
| ab_ea_i100_x30 | 61 | 60 | -2.6 % [-3.3, -1.8] | 0.0054 | 0.0004 | +0.00 | 0/20 | 0.88 -> 0.97 | 0.739 -> 0.760 | equivalent |
| ab_eb_rand25hi_x5 | 214 | 218 | -3.0 % [-9.2, +12.2] | 1.0000 | 0.1387 | +0.00 | 0/20 | 2.51 -> 2.58 | 0.952 -> 0.961 | not demonstrated |
| ab_ec_r70_x10 | 126 | 122 | -0.2 % [-3.0, +3.7] | 1.0000 | 0.0637 | +0.00 | 0/20 | 1.79 -> 1.88 | 0.889 -> 0.890 | not demonstrated |

## AB: fixedno5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 157 | 156 | -0.3 % [-0.9, -0.0] | 0.0020 | 0.0000 | +0.00 | 0/20 | 1.45 -> 1.51 | 0.899 -> 0.904 | equivalent |
| ab_ea_i100_x30 | 61 | 60 | -3.1 % [-3.6, -2.1] | 0.0000 | 0.0006 | +0.00 | 0/20 | 0.88 -> 0.97 | 0.739 -> 0.758 | equivalent |
| ab_eb_rand25hi_x5 | 214 | 211 | -4.2 % [-10.2, +4.1] | 0.8609 | 0.3108 | +0.00 | 0/20 | 2.51 -> 2.59 | 0.952 -> 0.959 | not demonstrated |
| ab_ec_r70_x10 | 126 | 128 | -0.1 % [-2.9, +3.6] | 0.9217 | 0.0328 | +0.00 | 0/20 | 1.79 -> 1.91 | 0.889 -> 0.897 | equivalent |

## AB: fixedno6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 157 | 156 | -0.3 % [-0.9, -0.0] | 0.0020 | 0.0000 | +0.00 | 0/20 | 1.45 -> 1.51 | 0.899 -> 0.904 | equivalent |
| ab_ea_i100_x30 | 61 | 60 | -3.1 % [-3.6, -2.1] | 0.0000 | 0.0006 | +0.00 | 0/20 | 0.88 -> 0.97 | 0.739 -> 0.758 | equivalent |
| ab_eb_rand25hi_x5 | 214 | 211 | -4.2 % [-10.2, +4.1] | 0.8609 | 0.3108 | +0.00 | 0/20 | 2.51 -> 2.59 | 0.952 -> 0.959 | not demonstrated |
| ab_ec_r70_x10 | 126 | 128 | -0.1 % [-2.9, +3.6] | 0.9217 | 0.0328 | +0.00 | 0/20 | 1.79 -> 1.91 | 0.889 -> 0.897 | equivalent |

## AB: dnhp1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 157 | 156 | -0.6 % [-1.5, -0.1] | 0.0054 | 0.0000 | +0.00 | 0/20 | 1.45 -> 1.50 | 0.899 -> 0.903 | equivalent |
| ab_ea_i100_x30 | 61 | 60 | -2.6 % [-3.3, -1.8] | 0.0054 | 0.0004 | +0.00 | 0/20 | 0.88 -> 0.97 | 0.739 -> 0.760 | equivalent |
| ab_eb_rand25hi_x5 | 214 | 221 | -3.0 % [-9.2, +13.2] | 1.0000 | 0.1387 | +0.00 | 0/20 | 2.51 -> 2.58 | 0.952 -> 0.961 | not demonstrated |
| ab_ec_r70_x10 | 126 | 122 | -0.3 % [-5.7, +3.7] | 1.0000 | 0.0826 | +0.00 | 0/20 | 1.79 -> 1.88 | 0.889 -> 0.891 | not demonstrated |

## AB: dnhp2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 157 | 156 | -3.1 % [-4.2, -1.6] | 0.0000 | 0.0344 | +0.00 | 0/20 | 1.45 -> 1.60 | 0.899 -> 0.902 | equivalent |
| ab_ea_i100_x30 | 61 | 58 | -6.4 % [-7.6, -5.1] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.88 -> 1.07 | 0.739 -> 0.763 | not demonstrated |
| ab_eb_rand25hi_x5 | 214 | 183 | -13.1 % [-24.0, -6.6] | 0.0004 | 1.0000 | -0.06 | 0/20 | 2.51 -> 2.70 | 0.952 -> 0.933 | SDN loses |
| ab_ec_r70_x10 | 126 | 123 | -0.4 % [-6.3, +3.9] | 0.5958 | 0.4677 | -0.01 | 0/20 | 1.79 -> 1.92 | 0.889 -> 0.894 | not demonstrated |

## AB: dnhp3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 157 | 156 | -3.5 % [-4.2, -1.6] | 0.0000 | 0.0344 | +0.00 | 0/20 | 1.45 -> 1.60 | 0.899 -> 0.902 | equivalent |
| ab_ea_i100_x30 | 61 | 57 | -6.4 % [-8.1, -5.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.88 -> 1.08 | 0.739 -> 0.763 | not demonstrated |
| ab_eb_rand25hi_x5 | 214 | 170 | -18.3 % [-24.7, -10.8] | 0.0005 | 1.0000 | -0.07 | 0/20 | 2.51 -> 2.70 | 0.952 -> 0.929 | SDN loses |
| ab_ec_r70_x10 | 126 | 123 | -4.4 % [-11.0, +0.8] | 0.0328 | 1.0000 | +0.00 | 0/20 | 1.79 -> 2.02 | 0.889 -> 0.882 | not demonstrated |

## AB: dnhp4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 157 | 155 | -2.7 % [-3.4, -2.1] | 0.0000 | 0.0655 | +0.00 | 0/20 | 1.45 -> 1.60 | 0.899 -> 0.901 | not demonstrated |
| ab_ea_i100_x30 | 61 | 57 | -6.4 % [-7.3, -5.9] | 0.0010 | 1.0000 | -0.00 | 0/20 | 0.88 -> 1.08 | 0.739 -> 0.765 | not demonstrated |
| ab_eb_rand25hi_x5 | 214 | 172 | -19.5 % [-27.4, -8.5] | 0.0010 | 1.0000 | -0.07 | 0/20 | 2.51 -> 2.69 | 0.952 -> 0.932 | SDN loses |
| ab_ec_r70_x10 | 126 | 119 | -8.1 % [-14.7, -4.2] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.79 -> 2.05 | 0.889 -> 0.864 | not demonstrated |

## AB: dnhp5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 157 | 156 | -3.5 % [-4.2, -1.6] | 0.0000 | 0.0344 | +0.00 | 0/20 | 1.45 -> 1.60 | 0.899 -> 0.902 | equivalent |
| ab_ea_i100_x30 | 61 | 57 | -6.4 % [-8.1, -5.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.88 -> 1.08 | 0.739 -> 0.763 | not demonstrated |
| ab_eb_rand25hi_x5 | 214 | 170 | -18.3 % [-24.7, -10.8] | 0.0005 | 1.0000 | -0.07 | 0/20 | 2.51 -> 2.70 | 0.952 -> 0.929 | SDN loses |
| ab_ec_r70_x10 | 126 | 123 | -4.4 % [-11.0, +0.8] | 0.0328 | 1.0000 | +0.00 | 0/20 | 1.79 -> 2.02 | 0.889 -> 0.882 | not demonstrated |

## AB: dnhp6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 157 | 156 | -3.5 % [-4.2, -1.6] | 0.0000 | 0.0344 | +0.00 | 0/20 | 1.45 -> 1.60 | 0.899 -> 0.902 | equivalent |
| ab_ea_i100_x30 | 61 | 57 | -6.4 % [-8.1, -5.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.88 -> 1.08 | 0.739 -> 0.763 | not demonstrated |
| ab_eb_rand25hi_x5 | 214 | 170 | -18.3 % [-24.7, -10.8] | 0.0005 | 1.0000 | -0.07 | 0/20 | 2.51 -> 2.70 | 0.952 -> 0.929 | SDN loses |
| ab_ec_r70_x10 | 126 | 123 | -4.4 % [-11.0, +0.8] | 0.0328 | 1.0000 | +0.00 | 0/20 | 1.79 -> 2.02 | 0.889 -> 0.882 | not demonstrated |

## AB: energyraw vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 157 | 210 | +32.5 % [+0.0, +33.8] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.45 -> 1.45 | 0.899 -> 0.933 | SDN wins |
| ab_ea_i100_x30 | 61 | 89 | +42.6 % [+0.0, +46.5] | 0.0010 | 1.0000 | +0.00 | 0/20 | 0.88 -> 0.88 | 0.739 -> 0.816 | SDN wins |
| ab_eb_rand25hi_x5 | 214 | 261 | +17.8 % [+8.4, +29.0] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.51 -> 2.53 | 0.952 -> 0.966 | SDN wins |
| ab_ec_r70_x10 | 126 | 161 | +25.7 % [+17.7, +31.7] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.79 -> 1.81 | 0.889 -> 0.915 | SDN wins |

