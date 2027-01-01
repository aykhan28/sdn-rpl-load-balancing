# Phase 2 energy: arm vs base (parameters `rpl_unicast`)

Lifetime to the first client battery; seed-paired; Holm within group and arm. Rule: docs/PHASE2_PLAN.md.

## EA: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 762 | 747 | -2.0 % [-6.8, -0.6] | 0.0023 | 0.8937 | +0.00 | 0/20 | 4.46 -> 4.68 | 0.987 -> 0.977 | not demonstrated |
| ea_i100_x5 | 334 | 330 | -1.3 % [-2.0, -1.0] | 0.0002 | 0.0000 | +0.00 | 0/20 | 1.28 -> 1.41 | 0.878 -> 0.872 | equivalent |
| ea_i100_x10 | 194 | 192 | -2.2 % [-2.8, -1.7] | 0.0001 | 0.0544 | +0.00 | 0/20 | 0.88 -> 1.02 | 0.774 -> 0.794 | not demonstrated |
| ea_i100_x20 | 101 | 98 | -3.9 % [-4.2, -2.6] | 0.0000 | 0.0243 | +0.00 | 0/20 | 0.71 -> 0.86 | 0.666 -> 0.701 | equivalent |
| ea_i100_x30 | 67 | 62 | -6.5 % [-7.2, -5.7] | 0.0000 | 0.9982 | +0.00 | 0/20 | 0.67 -> 0.85 | 0.621 -> 0.668 | not demonstrated |
| ea_i75_x1 | 765 | 746 | -2.2 % [-6.1, -0.8] | 0.0000 | 0.8937 | +0.00 | 0/20 | 4.44 -> 4.66 | 0.987 -> 0.979 | not demonstrated |
| ea_i75_x5 | 334 | 333 | -0.4 % [-1.1, +0.2] | 0.5270 | 0.0000 | +0.00 | 0/20 | 1.28 -> 1.41 | 0.877 -> 0.878 | equivalent |
| ea_i75_x10 | 198 | 195 | -0.8 % [-1.8, -0.5] | 0.0021 | 0.0046 | +0.00 | 0/20 | 0.87 -> 0.95 | 0.779 -> 0.796 | equivalent |
| ea_i75_x20 | 104 | 102 | -1.8 % [-2.5, -1.3] | 0.0001 | 0.0544 | +0.00 | 0/20 | 0.69 -> 0.83 | 0.664 -> 0.704 | not demonstrated |
| ea_i75_x30 | 69 | 68 | -1.9 % [-2.6, -1.6] | 0.0001 | 0.6527 | +0.00 | 0/20 | 0.64 -> 0.79 | 0.616 -> 0.667 | not demonstrated |
| ea_i50_x1 | 763 | 750 | -2.2 % [-3.2, -0.5] | 0.0024 | 0.1453 | +0.00 | 0/20 | 4.44 -> 4.65 | 0.987 -> 0.980 | not demonstrated |
| ea_i50_x5 | 335 | 333 | -0.2 % [-0.7, +0.3] | 1.0000 | 0.0046 | +0.00 | 0/20 | 1.27 -> 1.40 | 0.877 -> 0.868 | equivalent |
| ea_i50_x10 | 195 | 196 | +0.1 % [-0.2, +0.5] | 1.0000 | 0.0046 | +0.00 | 0/20 | 0.87 -> 0.99 | 0.772 -> 0.797 | equivalent |
| ea_i50_x20 | 105 | 105 | +0.1 % [-0.5, +0.6] | 1.0000 | 0.0544 | +0.00 | 0/20 | 0.68 -> 0.80 | 0.664 -> 0.713 | not demonstrated |
| ea_i50_x30 | 70 | 71 | +0.5 % [-0.4, +0.7] | 1.0000 | 0.6527 | +0.00 | 0/20 | 0.62 -> 0.75 | 0.614 -> 0.658 | not demonstrated |

## EA: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 762 | 747 | -2.0 % [-6.8, -0.6] | 0.0023 | 0.8937 | +0.00 | 0/20 | 4.46 -> 4.68 | 0.987 -> 0.977 | not demonstrated |
| ea_i100_x5 | 334 | 330 | -1.3 % [-2.0, -1.0] | 0.0002 | 0.0000 | +0.00 | 0/20 | 1.28 -> 1.41 | 0.878 -> 0.872 | equivalent |
| ea_i100_x10 | 194 | 192 | -2.2 % [-2.8, -1.7] | 0.0001 | 0.0544 | +0.00 | 0/20 | 0.88 -> 1.02 | 0.774 -> 0.794 | not demonstrated |
| ea_i100_x20 | 101 | 97 | -3.9 % [-4.3, -2.6] | 0.0000 | 0.0415 | +0.00 | 0/20 | 0.71 -> 0.86 | 0.666 -> 0.701 | equivalent |
| ea_i100_x30 | 67 | 62 | -6.5 % [-7.2, -5.7] | 0.0000 | 0.9982 | +0.00 | 0/20 | 0.67 -> 0.85 | 0.621 -> 0.668 | not demonstrated |
| ea_i75_x1 | 765 | 748 | -1.6 % [-6.1, -0.8] | 0.0000 | 0.8937 | +0.00 | 0/20 | 4.44 -> 4.66 | 0.987 -> 0.979 | not demonstrated |
| ea_i75_x5 | 334 | 333 | -0.4 % [-1.1, +0.2] | 0.5270 | 0.0000 | +0.00 | 0/20 | 1.28 -> 1.41 | 0.877 -> 0.878 | equivalent |
| ea_i75_x10 | 198 | 195 | -0.8 % [-1.8, -0.5] | 0.0021 | 0.0046 | +0.00 | 0/20 | 0.87 -> 0.95 | 0.779 -> 0.796 | equivalent |
| ea_i75_x20 | 104 | 102 | -1.8 % [-2.5, -1.3] | 0.0001 | 0.0544 | +0.00 | 0/20 | 0.69 -> 0.83 | 0.664 -> 0.704 | not demonstrated |
| ea_i75_x30 | 69 | 68 | -1.9 % [-2.6, -1.6] | 0.0001 | 0.6527 | +0.00 | 0/20 | 0.64 -> 0.79 | 0.616 -> 0.667 | not demonstrated |
| ea_i50_x1 | 763 | 753 | -1.5 % [-3.2, -0.5] | 0.0024 | 0.1322 | +0.00 | 0/20 | 4.44 -> 4.65 | 0.987 -> 0.980 | not demonstrated |
| ea_i50_x5 | 335 | 333 | -0.2 % [-0.7, +0.3] | 1.0000 | 0.0046 | +0.00 | 0/20 | 1.27 -> 1.41 | 0.877 -> 0.868 | equivalent |
| ea_i50_x10 | 195 | 196 | +0.1 % [-0.2, +0.5] | 1.0000 | 0.0046 | +0.00 | 0/20 | 0.87 -> 0.99 | 0.772 -> 0.797 | equivalent |
| ea_i50_x20 | 105 | 105 | +0.1 % [-0.5, +0.6] | 1.0000 | 0.0544 | +0.00 | 0/20 | 0.68 -> 0.80 | 0.664 -> 0.713 | not demonstrated |
| ea_i50_x30 | 70 | 71 | +0.5 % [-0.4, +0.7] | 1.0000 | 0.6527 | +0.00 | 0/20 | 0.62 -> 0.75 | 0.614 -> 0.658 | not demonstrated |

## EA: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 762 | 760 | -0.9 % [-1.3, -0.4] | 0.0031 | 0.0010 | +0.00 | 0/20 | 4.46 -> 4.58 | 0.987 -> 0.984 | equivalent |
| ea_i100_x5 | 334 | 331 | -0.7 % [-0.9, -0.1] | 0.0036 | 0.0000 | +0.00 | 0/20 | 1.28 -> 1.35 | 0.878 -> 0.882 | equivalent |
| ea_i100_x10 | 194 | 192 | -0.9 % [-1.1, -0.5] | 0.0011 | 0.0000 | +0.00 | 0/20 | 0.88 -> 0.93 | 0.774 -> 0.788 | equivalent |
| ea_i100_x20 | 101 | 100 | -1.6 % [-2.0, -0.9] | 0.0011 | 0.0000 | +0.00 | 0/20 | 0.71 -> 0.78 | 0.666 -> 0.692 | equivalent |
| ea_i100_x30 | 67 | 66 | -3.4 % [-4.0, -2.6] | 0.0001 | 0.0010 | +0.00 | 0/20 | 0.67 -> 0.76 | 0.621 -> 0.655 | equivalent |
| ea_i75_x1 | 765 | 762 | -0.5 % [-1.0, -0.2] | 0.0681 | 0.0001 | +0.00 | 0/20 | 4.44 -> 4.59 | 0.987 -> 0.984 | equivalent |
| ea_i75_x5 | 334 | 333 | -0.3 % [-0.8, +0.4] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.28 -> 1.35 | 0.877 -> 0.884 | equivalent |
| ea_i75_x10 | 198 | 196 | -0.5 % [-1.4, -0.2] | 0.0162 | 0.0000 | +0.00 | 0/20 | 0.87 -> 0.94 | 0.779 -> 0.794 | equivalent |
| ea_i75_x20 | 104 | 103 | -0.3 % [-0.7, -0.1] | 0.0079 | 0.0000 | +0.00 | 0/20 | 0.69 -> 0.75 | 0.664 -> 0.697 | equivalent |
| ea_i75_x30 | 69 | 69 | -1.3 % [-1.7, -0.7] | 0.0197 | 0.0010 | +0.00 | 0/20 | 0.64 -> 0.71 | 0.616 -> 0.656 | equivalent |
| ea_i50_x1 | 763 | 762 | -0.4 % [-0.8, +0.2] | 0.1762 | 0.0001 | +0.00 | 0/20 | 4.44 -> 4.58 | 0.987 -> 0.984 | equivalent |
| ea_i50_x5 | 335 | 335 | +0.1 % [-0.1, +0.4] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.27 -> 1.34 | 0.877 -> 0.883 | equivalent |
| ea_i50_x10 | 195 | 196 | +0.4 % [+0.1, +0.7] | 0.0197 | 0.0000 | +0.00 | 0/20 | 0.87 -> 0.93 | 0.772 -> 0.792 | equivalent |
| ea_i50_x20 | 105 | 105 | +0.0 % [-0.1, +0.2] | 1.0000 | 0.0000 | +0.00 | 0/20 | 0.68 -> 0.72 | 0.664 -> 0.690 | equivalent |
| ea_i50_x30 | 70 | 71 | +0.4 % [+0.3, +0.9] | 0.0079 | 0.0000 | +0.00 | 0/20 | 0.62 -> 0.68 | 0.614 -> 0.656 | equivalent |

## EA: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 762 | 821 | +7.0 % [+5.7, +7.4] | 0.0007 | 1.0000 | +0.00 | 0/20 | 4.46 -> 4.52 | 0.987 -> 0.989 | not demonstrated |
| ea_i100_x5 | 334 | 444 | +32.9 % [+31.2, +33.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.28 -> 1.29 | 0.878 -> 0.920 | SDN wins |
| ea_i100_x10 | 194 | 280 | +42.1 % [+0.0, +43.3] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.88 -> 0.89 | 0.774 -> 0.849 | SDN wins |
| ea_i100_x20 | 101 | 152 | +50.0 % [+47.6, +50.8] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.71 -> 0.71 | 0.666 -> 0.767 | SDN wins |
| ea_i100_x30 | 67 | 100 | +47.1 % [+0.0, +49.0] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.67 -> 0.67 | 0.621 -> 0.727 | SDN wins |
| ea_i75_x1 | 765 | 819 | +6.5 % [+5.8, +7.2] | 0.0007 | 1.0000 | +0.00 | 0/20 | 4.44 -> 4.50 | 0.987 -> 0.989 | not demonstrated |
| ea_i75_x5 | 334 | 445 | +32.3 % [+31.5, +34.1] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.28 -> 1.29 | 0.877 -> 0.920 | SDN wins |
| ea_i75_x10 | 198 | 281 | +40.5 % [+0.0, +42.3] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.87 -> 0.88 | 0.779 -> 0.848 | SDN wins |
| ea_i75_x20 | 104 | 155 | +48.5 % [+47.3, +49.6] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.69 -> 0.69 | 0.664 -> 0.765 | SDN wins |
| ea_i75_x30 | 69 | 104 | +48.0 % [+0.0, +50.6] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.64 -> 0.65 | 0.616 -> 0.723 | SDN wins |
| ea_i50_x1 | 763 | 820 | +7.0 % [+6.1, +7.9] | 0.0007 | 1.0000 | +0.00 | 0/20 | 4.44 -> 4.50 | 0.987 -> 0.988 | not demonstrated |
| ea_i50_x5 | 335 | 447 | +33.0 % [+31.9, +34.5] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.27 -> 1.29 | 0.877 -> 0.920 | SDN wins |
| ea_i50_x10 | 195 | 283 | +44.1 % [+0.0, +44.9] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.87 -> 0.87 | 0.772 -> 0.850 | SDN wins |
| ea_i50_x20 | 105 | 159 | +51.5 % [+50.2, +52.4] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.68 -> 0.68 | 0.664 -> 0.769 | SDN wins |
| ea_i50_x30 | 70 | 108 | +52.7 % [+0.0, +53.5] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.62 -> 0.63 | 0.614 -> 0.724 | SDN wins |

## EB: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 394 | 403 | +0.1 % [-0.5, +11.6] | 0.6073 | 1.0000 | -0.04 | 0/20 | 2.95 -> 3.07 | 0.896 -> 0.898 | not demonstrated |
| eb_grid25_x5 | 194 | 217 | +2.7 % [+0.1, +7.9] | 0.2468 | 1.0000 | -0.03 | 0/20 | 1.77 -> 1.87 | 0.764 -> 0.788 | not demonstrated |
| eb_grid25_x10 | 106 | 111 | +0.0 % [-7.3, +10.3] | 0.6705 | 1.0000 | -0.21 | 0/20 | 1.44 -> 1.56 | 0.686 -> 0.716 | not demonstrated |
| eb_rand25lo_x2 | 657 | 485 | -22.0 % [-28.8, -13.9] | 0.0071 | 1.0000 | -0.11 | 0/20 | 2.42 -> 2.60 | 0.979 -> 0.945 | SDN loses |
| eb_rand25lo_x5 | 441 | 247 | -31.1 % [-39.9, -23.8] | 0.0012 | 1.0000 | -0.05 | 0/20 | 1.24 -> 1.40 | 0.935 -> 0.814 | SDN loses |
| eb_rand25lo_x10 | 262 | 173 | -25.4 % [-34.8, -6.3] | 0.0217 | 1.0000 | -0.04 | 0/20 | 0.86 -> 0.97 | 0.868 -> 0.791 | SDN loses |
| eb_rand25hi_x2 | 532 | 477 | -9.6 % [-18.1, +0.8] | 0.2408 | 1.0000 | -0.08 | 0/20 | 2.49 -> 2.61 | 0.951 -> 0.941 | not demonstrated |
| eb_rand25hi_x5 | 291 | 222 | -21.3 % [-30.8, -16.1] | 0.0059 | 1.0000 | -0.07 | 0/20 | 1.35 -> 1.44 | 0.863 -> 0.809 | SDN loses |
| eb_rand25hi_x10 | 177 | 124 | -29.7 % [-33.7, -24.8] | 0.0001 | 1.0000 | -0.05 | 0/20 | 0.99 -> 1.15 | 0.807 -> 0.706 | SDN loses |
| eb_rand50hi_x2 | 288 | 270 | -1.4 % [-12.4, +2.4] | 0.6073 | 1.0000 | -0.14 | 0/20 | 2.95 -> 3.05 | 0.852 -> 0.845 | not demonstrated |
| eb_rand50hi_x5 | 123 | 123 | -10.2 % [-21.5, +0.0] | 0.1220 | 1.0000 | -0.10 | 0/20 | 1.80 -> 1.90 | 0.670 -> 0.654 | not demonstrated |
| eb_rand50hi_x10 | 60 | 54 | -0.0 % [-9.9, +0.0] | 0.2468 | 1.0000 | -0.16 | 1/20 | 1.69 -> 1.78 | 0.585 -> 0.581 | not demonstrated |

## EB: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 394 | 403 | +0.1 % [-0.5, +11.6] | 0.6073 | 1.0000 | -0.04 | 0/20 | 2.95 -> 3.07 | 0.896 -> 0.898 | not demonstrated |
| eb_grid25_x5 | 194 | 217 | +2.7 % [+0.1, +7.9] | 0.2468 | 1.0000 | -0.03 | 0/20 | 1.77 -> 1.87 | 0.764 -> 0.788 | not demonstrated |
| eb_grid25_x10 | 106 | 111 | +0.0 % [-7.3, +10.3] | 0.6705 | 1.0000 | -0.21 | 0/20 | 1.44 -> 1.56 | 0.686 -> 0.716 | not demonstrated |
| eb_rand25lo_x2 | 657 | 485 | -22.0 % [-28.8, -13.9] | 0.0071 | 1.0000 | -0.11 | 0/20 | 2.42 -> 2.60 | 0.979 -> 0.945 | SDN loses |
| eb_rand25lo_x5 | 441 | 247 | -31.1 % [-39.9, -23.8] | 0.0012 | 1.0000 | -0.05 | 0/20 | 1.24 -> 1.40 | 0.935 -> 0.814 | SDN loses |
| eb_rand25lo_x10 | 262 | 173 | -25.4 % [-34.8, -6.3] | 0.0217 | 1.0000 | -0.04 | 0/20 | 0.86 -> 0.97 | 0.868 -> 0.791 | SDN loses |
| eb_rand25hi_x2 | 532 | 477 | -9.6 % [-18.1, +0.8] | 0.2408 | 1.0000 | -0.08 | 0/20 | 2.49 -> 2.61 | 0.951 -> 0.941 | not demonstrated |
| eb_rand25hi_x5 | 291 | 222 | -21.3 % [-30.8, -16.1] | 0.0059 | 1.0000 | -0.07 | 0/20 | 1.35 -> 1.44 | 0.863 -> 0.809 | SDN loses |
| eb_rand25hi_x10 | 177 | 124 | -29.7 % [-33.7, -24.8] | 0.0001 | 1.0000 | -0.05 | 0/20 | 0.99 -> 1.15 | 0.807 -> 0.706 | SDN loses |
| eb_rand50hi_x2 | 288 | 270 | -1.4 % [-12.4, +2.4] | 0.6073 | 1.0000 | -0.14 | 0/20 | 2.95 -> 3.05 | 0.852 -> 0.845 | not demonstrated |
| eb_rand50hi_x5 | 123 | 123 | -10.2 % [-21.5, +0.0] | 0.1220 | 1.0000 | -0.10 | 0/20 | 1.80 -> 1.90 | 0.670 -> 0.654 | not demonstrated |
| eb_rand50hi_x10 | 60 | 53 | -1.8 % [-17.8, +0.0] | 0.2705 | 1.0000 | -0.13 | 1/20 | 1.69 -> 1.78 | 0.585 -> 0.580 | not demonstrated |

## EB: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 394 | 442 | +12.9 % [+0.0, +17.1] | 0.0066 | 1.0000 | +0.00 | 0/20 | 2.95 -> 3.02 | 0.896 -> 0.912 | SDN wins |
| eb_grid25_x5 | 194 | 228 | +15.0 % [+4.8, +25.4] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.77 -> 1.78 | 0.764 -> 0.793 | SDN wins |
| eb_grid25_x10 | 106 | 120 | +11.1 % [+4.0, +19.1] | 0.0036 | 1.0000 | +0.00 | 0/20 | 1.44 -> 1.46 | 0.686 -> 0.715 | SDN wins |
| eb_rand25lo_x2 | 657 | 660 | +0.0 % [-1.1, +0.0] | 1.0000 | 0.0530 | +0.00 | 0/20 | 2.42 -> 2.43 | 0.979 -> 0.978 | not demonstrated |
| eb_rand25lo_x5 | 441 | 437 | +0.0 % [-0.5, +0.3] | 1.0000 | 0.7372 | +0.00 | 0/20 | 1.24 -> 1.25 | 0.935 -> 0.931 | not demonstrated |
| eb_rand25lo_x10 | 262 | 245 | +0.0 % [-0.6, +0.0] | 1.0000 | 0.0566 | +0.00 | 0/20 | 0.86 -> 0.86 | 0.868 -> 0.861 | not demonstrated |
| eb_rand25hi_x2 | 532 | 489 | -0.4 % [-5.7, +1.1] | 1.0000 | 1.0000 | -0.08 | 0/20 | 2.49 -> 2.56 | 0.951 -> 0.948 | not demonstrated |
| eb_rand25hi_x5 | 291 | 293 | -3.8 % [-16.8, +6.9] | 1.0000 | 1.0000 | +0.00 | 0/20 | 1.35 -> 1.37 | 0.863 -> 0.878 | not demonstrated |
| eb_rand25hi_x10 | 177 | 175 | -3.1 % [-14.1, +3.0] | 1.0000 | 1.0000 | +0.00 | 0/20 | 0.99 -> 1.01 | 0.807 -> 0.792 | not demonstrated |
| eb_rand50hi_x2 | 288 | 291 | +2.5 % [+0.2, +11.1] | 0.6994 | 1.0000 | -0.03 | 0/20 | 2.95 -> 2.98 | 0.852 -> 0.861 | not demonstrated |
| eb_rand50hi_x5 | 123 | 128 | +1.3 % [-0.3, +14.3] | 1.0000 | 1.0000 | -0.01 | 0/20 | 1.80 -> 1.81 | 0.670 -> 0.683 | not demonstrated |
| eb_rand50hi_x10 | 60 | 60 | +0.0 % [+0.0, +2.2] | 0.4922 | 1.0000 | +0.00 | 1/20 | 1.69 -> 1.69 | 0.585 -> 0.591 | not demonstrated |

## EB: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 394 | 463 | +20.8 % [+11.2, +29.9] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.95 -> 3.09 | 0.896 -> 0.914 | SDN wins |
| eb_grid25_x5 | 194 | 250 | +27.6 % [+19.7, +35.7] | 0.0000 | 1.0000 | -0.02 | 0/20 | 1.77 -> 1.88 | 0.764 -> 0.821 | SDN wins |
| eb_grid25_x10 | 106 | 138 | +28.7 % [+15.6, +34.4] | 0.0000 | 1.0000 | -0.09 | 0/20 | 1.44 -> 1.57 | 0.686 -> 0.748 | SDN wins |
| eb_rand25lo_x2 | 657 | 714 | +8.1 % [+0.0, +16.6] | 0.0007 | 1.0000 | +0.00 | 0/20 | 2.42 -> 2.42 | 0.979 -> 0.981 | not demonstrated |
| eb_rand25lo_x5 | 441 | 448 | +7.4 % [+0.0, +17.0] | 0.0020 | 1.0000 | +0.00 | 0/20 | 1.24 -> 1.24 | 0.935 -> 0.935 | not demonstrated |
| eb_rand25lo_x10 | 262 | 266 | +1.0 % [+0.0, +17.8] | 0.0020 | 1.0000 | +0.00 | 0/20 | 0.86 -> 0.86 | 0.868 -> 0.870 | not demonstrated |
| eb_rand25hi_x2 | 532 | 653 | +20.4 % [+13.8, +27.1] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.49 -> 2.53 | 0.951 -> 0.970 | SDN wins |
| eb_rand25hi_x5 | 291 | 410 | +34.3 % [+13.6, +43.7] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.35 -> 1.36 | 0.863 -> 0.909 | SDN wins |
| eb_rand25hi_x10 | 177 | 237 | +33.5 % [+12.5, +40.9] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.99 -> 1.01 | 0.807 -> 0.848 | SDN wins |
| eb_rand50hi_x2 | 288 | 374 | +25.5 % [+18.9, +34.9] | 0.0000 | 1.0000 | -0.00 | 0/20 | 2.95 -> 3.03 | 0.852 -> 0.882 | SDN wins |
| eb_rand50hi_x5 | 123 | 183 | +23.3 % [+14.6, +50.7] | 0.0000 | 1.0000 | -0.01 | 0/20 | 1.80 -> 1.89 | 0.670 -> 0.738 | SDN wins |
| eb_rand50hi_x10 | 60 | 79 | +32.1 % [+16.0, +40.3] | 0.0000 | 1.0000 | -0.27 | 1/20 | 1.69 -> 1.85 | 0.585 -> 0.654 | SDN wins |

## EB2: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 248 | 235 | +0.0 % [-10.0, +3.6] | 0.8536 | 1.0000 | -0.19 | 0/20 | 3.29 -> 3.47 | 0.809 -> 0.765 | not demonstrated |
| eb2_rand50sp_x5 | 112 | 96 | -4.3 % [-20.1, +0.0] | 0.2203 | 1.0000 | -0.06 | 0/20 | 2.20 -> 2.41 | 0.629 -> 0.603 | not demonstrated |
| eb2_rand50sp_x10 | 48 | 41 | -6.3 % [-12.4, +0.0] | 0.2203 | 1.0000 | -0.25 | 0/20 | 2.24 -> 2.55 | 0.524 -> 0.497 | not demonstrated |
| eb2_rand50dn_x2 | 393 | 367 | -6.7 % [-15.5, +1.3] | 0.2203 | 1.0000 | -0.10 | 0/20 | 2.67 -> 2.80 | 0.926 -> 0.910 | not demonstrated |
| eb2_rand50dn_x5 | 209 | 188 | -6.6 % [-18.7, +3.0] | 0.4323 | 1.0000 | -0.09 | 0/20 | 1.51 -> 1.64 | 0.792 -> 0.787 | not demonstrated |
| eb2_rand50dn_x10 | 110 | 84 | -11.9 % [-26.6, -2.0] | 0.1209 | 1.0000 | -0.15 | 0/20 | 1.23 -> 1.41 | 0.729 -> 0.696 | not demonstrated |

## EB2: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 248 | 235 | +0.0 % [-10.0, +3.6] | 0.8536 | 1.0000 | -0.19 | 0/20 | 3.29 -> 3.47 | 0.809 -> 0.765 | not demonstrated |
| eb2_rand50sp_x5 | 112 | 96 | -4.3 % [-20.1, +0.0] | 0.2203 | 1.0000 | -0.06 | 0/20 | 2.20 -> 2.41 | 0.629 -> 0.603 | not demonstrated |
| eb2_rand50sp_x10 | 48 | 41 | -5.7 % [-11.9, +0.0] | 0.3138 | 1.0000 | -0.56 | 0/20 | 2.24 -> 2.55 | 0.524 -> 0.509 | not demonstrated |
| eb2_rand50dn_x2 | 393 | 367 | -6.7 % [-15.5, +1.3] | 0.2203 | 1.0000 | -0.10 | 0/20 | 2.67 -> 2.80 | 0.926 -> 0.910 | not demonstrated |
| eb2_rand50dn_x5 | 209 | 188 | -6.6 % [-18.7, +3.0] | 0.4323 | 1.0000 | -0.09 | 0/20 | 1.51 -> 1.64 | 0.792 -> 0.787 | not demonstrated |
| eb2_rand50dn_x10 | 110 | 84 | -11.9 % [-26.6, -2.0] | 0.1209 | 1.0000 | -0.15 | 0/20 | 1.23 -> 1.41 | 0.729 -> 0.696 | not demonstrated |

## EB2: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 248 | 273 | +2.6 % [+0.0, +10.8] | 0.0073 | 1.0000 | +0.00 | 0/20 | 3.29 -> 3.30 | 0.809 -> 0.830 | not demonstrated |
| eb2_rand50sp_x5 | 112 | 118 | +0.0 % [-0.6, +3.7] | 0.8350 | 0.1318 | +0.00 | 0/20 | 2.20 -> 2.21 | 0.629 -> 0.664 | not demonstrated |
| eb2_rand50sp_x10 | 48 | 48 | +0.0 % [+0.0, +2.6] | 0.8350 | 0.0424 | +0.00 | 0/20 | 2.24 -> 2.21 | 0.524 -> 0.521 | equivalent |
| eb2_rand50dn_x2 | 393 | 430 | +6.2 % [-0.7, +9.6] | 0.1449 | 1.0000 | +0.00 | 0/20 | 2.67 -> 2.71 | 0.926 -> 0.934 | not demonstrated |
| eb2_rand50dn_x5 | 209 | 225 | +6.7 % [+0.0, +12.5] | 0.0618 | 1.0000 | -0.00 | 0/20 | 1.51 -> 1.52 | 0.792 -> 0.818 | not demonstrated |
| eb2_rand50dn_x10 | 110 | 118 | +0.0 % [-0.1, +5.4] | 0.8350 | 0.8138 | +0.00 | 0/20 | 1.23 -> 1.23 | 0.729 -> 0.739 | not demonstrated |

## EB2: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 248 | 322 | +29.9 % [+18.3, +36.7] | 0.0000 | 1.0000 | -0.03 | 0/20 | 3.29 -> 3.36 | 0.809 -> 0.844 | SDN wins |
| eb2_rand50sp_x5 | 112 | 149 | +34.3 % [+10.3, +42.8] | 0.0000 | 1.0000 | -0.01 | 0/20 | 2.20 -> 2.24 | 0.629 -> 0.704 | SDN wins |
| eb2_rand50sp_x10 | 48 | 56 | +10.2 % [+2.0, +20.5] | 0.0007 | 1.0000 | -0.16 | 0/20 | 2.24 -> 2.30 | 0.524 -> 0.599 | SDN wins |
| eb2_rand50dn_x2 | 393 | 515 | +22.1 % [+15.1, +30.2] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.67 -> 2.72 | 0.926 -> 0.946 | SDN wins |
| eb2_rand50dn_x5 | 209 | 275 | +31.3 % [+24.3, +53.0] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.51 -> 1.55 | 0.792 -> 0.844 | SDN wins |
| eb2_rand50dn_x10 | 110 | 141 | +27.9 % [+7.4, +34.5] | 0.0000 | 1.0000 | -0.01 | 0/20 | 1.23 -> 1.27 | 0.729 -> 0.770 | SDN wins |

## EC: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 311 | 306 | -1.7 % [-2.4, -0.9] | 0.0030 | 0.1392 | +0.00 | 0/20 | 1.34 -> 1.49 | 0.867 -> 0.869 | not demonstrated |
| ec_r90_x10 | 177 | 173 | -2.5 % [-3.1, -1.5] | 0.0001 | 0.8937 | +0.00 | 0/20 | 0.94 -> 1.07 | 0.757 -> 0.770 | not demonstrated |
| ec_r70_x5 | 267 | 261 | -3.6 % [-9.6, -1.1] | 0.0479 | 1.0000 | +0.00 | 0/20 | 1.50 -> 1.73 | 0.849 -> 0.845 | not demonstrated |
| ec_r70_x10 | 154 | 149 | -4.4 % [-14.4, +2.0] | 0.0973 | 1.0000 | +0.00 | 0/20 | 1.12 -> 1.35 | 0.769 -> 0.769 | not demonstrated |

## EC: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 311 | 306 | -1.5 % [-2.3, -0.7] | 0.0043 | 0.0214 | +0.00 | 0/20 | 1.34 -> 1.49 | 0.867 -> 0.869 | equivalent |
| ec_r90_x10 | 177 | 173 | -2.5 % [-3.1, -1.5] | 0.0001 | 0.8937 | +0.00 | 0/20 | 0.94 -> 1.07 | 0.757 -> 0.770 | not demonstrated |
| ec_r70_x5 | 267 | 261 | -3.6 % [-9.6, -1.1] | 0.0479 | 1.0000 | +0.00 | 0/20 | 1.50 -> 1.73 | 0.849 -> 0.845 | not demonstrated |
| ec_r70_x10 | 154 | 149 | -4.4 % [-14.4, +2.0] | 0.0973 | 1.0000 | +0.00 | 0/20 | 1.12 -> 1.35 | 0.769 -> 0.769 | not demonstrated |

## EC: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 311 | 309 | -0.5 % [-1.0, -0.1] | 0.5309 | 0.0013 | +0.00 | 0/20 | 1.34 -> 1.41 | 0.867 -> 0.875 | equivalent |
| ec_r90_x10 | 177 | 175 | -0.6 % [-1.3, -0.1] | 0.5309 | 0.0000 | +0.00 | 0/20 | 0.94 -> 1.01 | 0.757 -> 0.777 | equivalent |
| ec_r70_x5 | 267 | 263 | -0.0 % [-2.0, +0.5] | 1.0000 | 0.0013 | +0.00 | 0/20 | 1.50 -> 1.61 | 0.849 -> 0.854 | equivalent |
| ec_r70_x10 | 154 | 157 | -0.2 % [-3.7, +5.9] | 1.0000 | 0.0266 | +0.00 | 0/20 | 1.12 -> 1.23 | 0.769 -> 0.801 | equivalent |

## EC: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 311 | 410 | +30.0 % [+20.2, +32.6] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.34 -> 1.35 | 0.867 -> 0.909 | SDN wins |
| ec_r90_x10 | 177 | 252 | +39.0 % [+12.5, +42.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 0.94 -> 0.95 | 0.757 -> 0.834 | SDN wins |
| ec_r70_x5 | 267 | 330 | +17.6 % [+1.3, +25.7] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.50 -> 1.53 | 0.849 -> 0.886 | SDN wins |
| ec_r70_x10 | 154 | 196 | +22.6 % [+14.0, +33.9] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.12 -> 1.14 | 0.769 -> 0.811 | SDN wins |

## ED: jain vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 283 | 200 | -22.7 % [-30.1, -5.6] | 0.0000 | 1.0000 | -0.02 | 0/20 | 0.86 -> 1.04 | 0.842 -> 0.800 | SDN loses |
| ed_rep_x10 | 286 | 244 | -20.3 % [-36.9, -9.5] | 0.0000 | 1.0000 | -0.22 | 0/20 | 0.86 -> 1.09 | 0.885 -> 0.854 | SDN loses |
| ed_once_x20 | 153 | 103 | -11.9 % [-30.8, -5.5] | 0.0001 | 1.0000 | -0.01 | 0/20 | 0.69 -> 0.89 | 0.755 -> 0.706 | SDN loses |
| ed_rep_x20 | 156 | 128 | -14.9 % [-25.9, -5.5] | 0.0001 | 1.0000 | -0.21 | 0/20 | 0.69 -> 0.92 | 0.818 -> 0.798 | SDN loses |

## ED: dnh vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 283 | 200 | -22.7 % [-30.1, -5.6] | 0.0000 | 1.0000 | -0.02 | 0/20 | 0.86 -> 1.04 | 0.842 -> 0.800 | SDN loses |
| ed_rep_x10 | 286 | 244 | -20.3 % [-36.9, -9.5] | 0.0000 | 1.0000 | -0.22 | 0/20 | 0.86 -> 1.09 | 0.885 -> 0.854 | SDN loses |
| ed_once_x20 | 153 | 105 | -8.0 % [-29.5, -5.1] | 0.0001 | 1.0000 | -0.01 | 0/20 | 0.69 -> 0.89 | 0.755 -> 0.711 | not demonstrated |
| ed_rep_x20 | 156 | 124 | -15.0 % [-26.0, -5.5] | 0.0001 | 1.0000 | -0.22 | 0/20 | 0.69 -> 0.95 | 0.818 -> 0.798 | SDN loses |

## ED: fixed vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 283 | 281 | -0.7 % [-1.3, +0.0] | 0.0460 | 0.0107 | -0.01 | 0/20 | 0.86 -> 0.93 | 0.842 -> 0.859 | equivalent |
| ed_rep_x10 | 286 | 282 | -0.8 % [-1.4, -0.3] | 0.0460 | 0.0014 | -0.05 | 0/20 | 0.86 -> 0.95 | 0.885 -> 0.905 | equivalent |
| ed_once_x20 | 153 | 150 | -1.8 % [-2.5, -1.4] | 0.0057 | 0.0107 | -0.00 | 0/20 | 0.69 -> 0.77 | 0.755 -> 0.782 | equivalent |
| ed_rep_x20 | 156 | 152 | -1.8 % [-3.9, -1.0] | 0.0084 | 0.0021 | -0.05 | 0/20 | 0.69 -> 0.78 | 0.818 -> 0.844 | equivalent |

## ED: energy vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 283 | 283 | +0.0 % [+0.0, +0.5] | 0.1846 | 0.1448 | +0.00 | 0/20 | 0.86 -> 0.86 | 0.842 -> 0.854 | not demonstrated |
| ed_rep_x10 | 286 | 359 | +25.3 % [+0.0, +27.7] | 0.0015 | 1.0000 | +0.00 | 0/20 | 0.86 -> 0.87 | 0.885 -> 0.920 | SDN wins |
| ed_once_x20 | 153 | 153 | +0.1 % [-0.3, +22.8] | 0.1846 | 1.0000 | +0.00 | 0/20 | 0.69 -> 0.69 | 0.755 -> 0.771 | not demonstrated |
| ed_rep_x20 | 156 | 202 | +30.4 % [+28.4, +39.6] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.69 -> 0.70 | 0.818 -> 0.874 | SDN wins |

## EE: jain vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 439 | 444 | -1.1 % [-2.0, +0.5] | 0.1274 | 0.0000 | +0.05 | 0/20 | 5.67 -> 5.60 | 0.868 -> 0.874 | equivalent |
| ee_kill1_x10 | 70 | 70 | +0.1 % [-0.2, +1.1] | 0.1429 | 0.0001 | +0.11 | 0/20 | 1.89 -> 1.82 | 0.494 -> 0.474 | equivalent |
| ee_kill2_x1 | 683 | 655 | -4.0 % [-7.9, -1.8] | 0.0000 | 1.0000 | -1.88 | 0/20 | 5.09 -> 5.30 | 0.969 -> 0.964 | not demonstrated |
| ee_kill2_x10 | 177 | 162 | -8.8 % [-12.3, -7.6] | 0.0000 | 1.0000 | -5.03 | 0/20 | 1.14 -> 1.25 | 0.736 -> 0.730 | not demonstrated |

## EE: dnh vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 439 | 444 | -1.1 % [-2.0, +0.5] | 0.1274 | 0.0000 | +0.05 | 0/20 | 5.67 -> 5.60 | 0.868 -> 0.874 | equivalent |
| ee_kill1_x10 | 70 | 70 | +0.1 % [-0.2, +1.1] | 0.1429 | 0.0001 | +0.11 | 0/20 | 1.89 -> 1.82 | 0.494 -> 0.474 | equivalent |
| ee_kill2_x1 | 683 | 655 | -4.0 % [-7.9, -1.8] | 0.0000 | 1.0000 | -1.88 | 0/20 | 5.09 -> 5.30 | 0.969 -> 0.964 | not demonstrated |
| ee_kill2_x10 | 177 | 162 | -8.8 % [-12.3, -7.6] | 0.0000 | 1.0000 | -5.03 | 0/20 | 1.14 -> 1.25 | 0.736 -> 0.730 | not demonstrated |

## EE: fixed vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 439 | 444 | +0.4 % [-0.6, +0.7] | 1.0000 | 0.0000 | -0.00 | 0/20 | 5.67 -> 5.64 | 0.868 -> 0.874 | equivalent |
| ee_kill1_x10 | 70 | 70 | +0.0 % [-0.1, +0.0] | 1.0000 | 0.0000 | -0.00 | 0/20 | 1.89 -> 1.87 | 0.494 -> 0.493 | equivalent |
| ee_kill2_x1 | 683 | 663 | -4.4 % [-7.1, +0.2] | 0.0137 | 0.5217 | -0.21 | 0/20 | 5.09 -> 5.15 | 0.969 -> 0.966 | not demonstrated |
| ee_kill2_x10 | 177 | 170 | -4.2 % [-8.2, +0.0] | 0.0010 | 0.5365 | -0.13 | 0/20 | 1.14 -> 1.16 | 0.736 -> 0.720 | not demonstrated |

## EE: energy vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 439 | 446 | +0.0 % [-0.5, +0.4] | 0.9780 | 0.0000 | -0.03 | 0/20 | 5.67 -> 5.70 | 0.868 -> 0.873 | equivalent |
| ee_kill1_x10 | 70 | 70 | +0.0 % [-0.0, +0.7] | 0.9774 | 0.0105 | +0.00 | 0/20 | 1.89 -> 1.84 | 0.494 -> 0.499 | equivalent |
| ee_kill2_x1 | 683 | 683 | -0.5 % [-1.5, +0.4] | 0.7738 | 0.0001 | -0.06 | 0/20 | 5.09 -> 5.09 | 0.969 -> 0.972 | equivalent |
| ee_kill2_x10 | 177 | 179 | +0.0 % [+0.0, +4.5] | 0.1064 | 0.0215 | -0.04 | 0/20 | 1.14 -> 1.14 | 0.736 -> 0.760 | equivalent |

## EF: jain vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 767 | 772 | -0.2 % [-1.0, +1.1] | 1.0000 | 0.0291 | +0.00 | 0/20 | 4.45 -> 4.47 | 0.987 -> 0.987 | equivalent |
| ef_ctrl_x10 | 193 | 193 | -0.1 % [-0.9, +0.5] | 1.0000 | 0.0000 | +0.00 | 0/20 | 0.88 -> 0.90 | 0.773 -> 0.789 | equivalent |

## EF: dnh vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 767 | 772 | -0.2 % [-1.0, +1.1] | 1.0000 | 0.0291 | +0.00 | 0/20 | 4.45 -> 4.47 | 0.987 -> 0.987 | equivalent |
| ef_ctrl_x10 | 193 | 193 | -0.1 % [-0.9, +0.5] | 1.0000 | 0.0000 | +0.00 | 0/20 | 0.88 -> 0.90 | 0.773 -> 0.789 | equivalent |

## EF: fixed vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 767 | 765 | +0.1 % [-0.6, +0.4] | 0.7012 | 0.0000 | +0.00 | 0/20 | 4.45 -> 4.46 | 0.987 -> 0.987 | equivalent |
| ef_ctrl_x10 | 193 | 193 | +0.0 % [-0.5, +0.0] | 0.1660 | 0.0000 | +0.00 | 0/20 | 0.88 -> 0.89 | 0.773 -> 0.779 | equivalent |

## EF: energy vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 767 | 895 | +16.2 % [+14.0, +17.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 4.45 -> 4.45 | 0.987 -> 0.992 | SDN wins |
| ef_ctrl_x10 | 193 | 283 | +45.5 % [+0.0, +48.2] | 0.0010 | 1.0000 | +0.00 | 0/20 | 0.88 -> 0.88 | 0.773 -> 0.852 | SDN wins |

## EX: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 107 | 105 | -2.5 % [-3.6, -1.8] | 0.0000 | 0.1517 | +0.00 | 0/20 | 1.31 -> 1.60 | 0.662 -> 0.687 | not demonstrated |
| ex_i100_x30 | 34 | 32 | -14.3 % [-31.4, -4.3] | 0.0051 | 0.9893 | -0.28 | 0/20 | 1.21 -> 1.76 | 0.562 -> 0.649 | SDN loses |
| ex_i50_x10 | 110 | 110 | +0.3 % [-3.0, +0.9] | 0.8182 | 0.5958 | -0.00 | 0/20 | 1.28 -> 1.52 | 0.662 -> 0.707 | not demonstrated |
| ex_i50_x30 | 36 | 36 | -0.0 % [-0.9, +0.3] | 0.8182 | 0.1517 | -0.04 | 0/20 | 1.07 -> 1.36 | 0.536 -> 0.609 | not demonstrated |

## EX: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 107 | 105 | -2.5 % [-3.6, -1.8] | 0.0000 | 0.1517 | +0.00 | 0/20 | 1.31 -> 1.60 | 0.662 -> 0.687 | not demonstrated |
| ex_i100_x30 | 34 | 47 | +24.5 % [-4.8, +40.0] | 0.3162 | 0.7955 | -0.04 | 0/20 | 1.21 -> 1.49 | 0.562 -> 0.720 | not demonstrated |
| ex_i50_x10 | 110 | 110 | +0.3 % [-3.0, +0.9] | 0.5459 | 0.5958 | -0.00 | 0/20 | 1.28 -> 1.52 | 0.662 -> 0.707 | not demonstrated |
| ex_i50_x30 | 36 | 45 | +0.3 % [-0.1, +2.0] | 0.3162 | 0.1517 | -0.02 | 0/20 | 1.07 -> 1.24 | 0.536 -> 0.655 | not demonstrated |

## EX: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 107 | 107 | -0.8 % [-1.3, -0.3] | 0.0026 | 0.0000 | +0.00 | 0/20 | 1.31 -> 1.43 | 0.662 -> 0.691 | equivalent |
| ex_i100_x30 | 34 | 46 | +15.9 % [-7.5, +41.5] | 0.1322 | 0.7738 | -0.04 | 0/20 | 1.21 -> 1.51 | 0.562 -> 0.720 | not demonstrated |
| ex_i50_x10 | 110 | 111 | +0.3 % [-0.2, +0.7] | 0.1322 | 0.0000 | +0.00 | 0/20 | 1.28 -> 1.37 | 0.662 -> 0.694 | equivalent |
| ex_i50_x30 | 36 | 36 | +0.4 % [+0.1, +0.6] | 0.1322 | 0.0000 | +0.00 | 0/20 | 1.07 -> 1.18 | 0.536 -> 0.588 | equivalent |

## EX: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 107 | 163 | +51.0 % [+0.0, +52.1] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.31 -> 1.32 | 0.662 -> 0.768 | SDN wins |
| ex_i100_x30 | 34 | 50 | +43.2 % [+0.1, +53.6] | 0.0007 | 1.0000 | +0.01 | 0/20 | 1.21 -> 1.22 | 0.562 -> 0.691 | SDN wins |
| ex_i50_x10 | 110 | 168 | +51.2 % [+0.0, +52.6] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.28 -> 1.28 | 0.662 -> 0.768 | SDN wins |
| ex_i50_x30 | 36 | 57 | +50.2 % [+0.0, +58.3] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.07 -> 1.07 | 0.536 -> 0.659 | SDN wins |

## AB: fixedno1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 194 | 191 | -1.6 % [-2.5, -1.0] | 0.0000 | 0.0242 | +0.00 | 0/20 | 0.88 -> 1.00 | 0.774 -> 0.792 | equivalent |
| ab_ea_i100_x30 | 67 | 63 | -6.4 % [-7.0, -5.5] | 0.0010 | 1.0000 | -0.00 | 0/20 | 0.67 -> 0.86 | 0.621 -> 0.664 | not demonstrated |
| ab_eb_rand25hi_x5 | 291 | 232 | -21.3 % [-34.8, -5.6] | 0.0029 | 1.0000 | -0.06 | 0/20 | 1.35 -> 1.44 | 0.863 -> 0.828 | SDN loses |
| ab_ec_r70_x10 | 154 | 151 | -4.0 % [-11.1, -0.6] | 0.0296 | 1.0000 | +0.00 | 0/20 | 1.12 -> 1.23 | 0.769 -> 0.790 | not demonstrated |

## AB: fixedno2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 194 | 192 | -0.9 % [-1.1, -0.5] | 0.0002 | 0.0000 | +0.00 | 0/20 | 0.88 -> 0.93 | 0.774 -> 0.788 | equivalent |
| ab_ea_i100_x30 | 67 | 66 | -3.4 % [-4.0, -2.6] | 0.0000 | 0.0030 | +0.00 | 0/20 | 0.67 -> 0.76 | 0.621 -> 0.655 | equivalent |
| ab_eb_rand25hi_x5 | 291 | 302 | -3.8 % [-16.8, +10.3] | 1.0000 | 0.4062 | +0.00 | 0/20 | 1.35 -> 1.37 | 0.863 -> 0.882 | not demonstrated |
| ab_ec_r70_x10 | 154 | 157 | +1.0 % [-4.2, +5.9] | 1.0000 | 0.0826 | -0.01 | 0/20 | 1.12 -> 1.23 | 0.769 -> 0.804 | not demonstrated |

## AB: fixedno3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 194 | 192 | -0.9 % [-1.1, -0.5] | 0.0002 | 0.0000 | +0.00 | 0/20 | 0.88 -> 0.93 | 0.774 -> 0.788 | equivalent |
| ab_ea_i100_x30 | 67 | 66 | -3.4 % [-4.0, -2.6] | 0.0000 | 0.0030 | +0.00 | 0/20 | 0.67 -> 0.76 | 0.621 -> 0.655 | equivalent |
| ab_eb_rand25hi_x5 | 291 | 293 | -3.8 % [-16.8, +6.9] | 0.9048 | 0.4636 | +0.00 | 0/20 | 1.35 -> 1.37 | 0.863 -> 0.878 | not demonstrated |
| ab_ec_r70_x10 | 154 | 157 | -0.2 % [-3.7, +5.9] | 0.9843 | 0.0532 | +0.00 | 0/20 | 1.12 -> 1.23 | 0.769 -> 0.801 | not demonstrated |

## AB: fixedno4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 194 | 191 | -1.2 % [-1.7, -0.2] | 0.0003 | 0.0000 | +0.00 | 0/20 | 0.88 -> 0.93 | 0.774 -> 0.789 | equivalent |
| ab_ea_i100_x30 | 67 | 66 | -2.9 % [-3.6, -1.8] | 0.0035 | 0.0011 | +0.00 | 0/20 | 0.67 -> 0.76 | 0.621 -> 0.655 | equivalent |
| ab_eb_rand25hi_x5 | 291 | 305 | -3.0 % [-11.6, +16.3] | 1.0000 | 0.1841 | +0.00 | 0/20 | 1.35 -> 1.37 | 0.863 -> 0.884 | not demonstrated |
| ab_ec_r70_x10 | 154 | 145 | -0.2 % [-3.2, +2.4] | 1.0000 | 0.0759 | +0.00 | 0/20 | 1.12 -> 1.21 | 0.769 -> 0.773 | not demonstrated |

## AB: fixedno5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 194 | 192 | -0.9 % [-1.1, -0.5] | 0.0002 | 0.0000 | +0.00 | 0/20 | 0.88 -> 0.93 | 0.774 -> 0.788 | equivalent |
| ab_ea_i100_x30 | 67 | 66 | -3.4 % [-4.0, -2.6] | 0.0000 | 0.0030 | +0.00 | 0/20 | 0.67 -> 0.76 | 0.621 -> 0.655 | equivalent |
| ab_eb_rand25hi_x5 | 291 | 293 | -3.8 % [-16.8, +6.9] | 0.9048 | 0.4636 | +0.00 | 0/20 | 1.35 -> 1.37 | 0.863 -> 0.878 | not demonstrated |
| ab_ec_r70_x10 | 154 | 157 | -0.2 % [-3.7, +5.9] | 0.9843 | 0.0532 | +0.00 | 0/20 | 1.12 -> 1.23 | 0.769 -> 0.801 | not demonstrated |

## AB: fixedno6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 194 | 192 | -0.9 % [-1.1, -0.5] | 0.0002 | 0.0000 | +0.00 | 0/20 | 0.88 -> 0.93 | 0.774 -> 0.788 | equivalent |
| ab_ea_i100_x30 | 67 | 66 | -3.4 % [-4.0, -2.6] | 0.0000 | 0.0030 | +0.00 | 0/20 | 0.67 -> 0.76 | 0.621 -> 0.655 | equivalent |
| ab_eb_rand25hi_x5 | 291 | 293 | -3.8 % [-16.8, +6.9] | 0.9048 | 0.4636 | +0.00 | 0/20 | 1.35 -> 1.37 | 0.863 -> 0.878 | not demonstrated |
| ab_ec_r70_x10 | 154 | 157 | -0.2 % [-3.7, +5.9] | 0.9843 | 0.0532 | +0.00 | 0/20 | 1.12 -> 1.23 | 0.769 -> 0.801 | not demonstrated |

## AB: dnhp1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 194 | 191 | -1.2 % [-1.7, -0.2] | 0.0003 | 0.0000 | +0.00 | 0/20 | 0.88 -> 0.93 | 0.774 -> 0.789 | equivalent |
| ab_ea_i100_x30 | 67 | 66 | -2.9 % [-3.6, -1.8] | 0.0035 | 0.0011 | +0.00 | 0/20 | 0.67 -> 0.76 | 0.621 -> 0.655 | equivalent |
| ab_eb_rand25hi_x5 | 291 | 310 | -3.0 % [-11.6, +16.3] | 1.0000 | 0.1841 | +0.00 | 0/20 | 1.35 -> 1.37 | 0.863 -> 0.884 | not demonstrated |
| ab_ec_r70_x10 | 154 | 145 | -0.7 % [-6.2, +2.4] | 1.0000 | 0.1536 | +0.00 | 0/20 | 1.12 -> 1.22 | 0.769 -> 0.773 | not demonstrated |

## AB: dnhp2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 194 | 192 | -2.1 % [-2.6, -1.6] | 0.0000 | 0.0242 | +0.00 | 0/20 | 0.88 -> 1.02 | 0.774 -> 0.794 | equivalent |
| ab_ea_i100_x30 | 67 | 63 | -6.4 % [-7.0, -5.3] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.67 -> 0.85 | 0.621 -> 0.668 | not demonstrated |
| ab_eb_rand25hi_x5 | 291 | 235 | -19.2 % [-30.8, -5.2] | 0.0012 | 1.0000 | -0.06 | 0/20 | 1.35 -> 1.44 | 0.863 -> 0.817 | SDN loses |
| ab_ec_r70_x10 | 154 | 148 | -1.5 % [-7.1, +4.7] | 0.5958 | 0.5524 | -0.01 | 0/20 | 1.12 -> 1.24 | 0.769 -> 0.783 | not demonstrated |

## AB: dnhp3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 194 | 192 | -2.2 % [-2.8, -1.7] | 0.0000 | 0.0242 | +0.00 | 0/20 | 0.88 -> 1.02 | 0.774 -> 0.794 | equivalent |
| ab_ea_i100_x30 | 67 | 62 | -6.5 % [-7.2, -5.7] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.67 -> 0.85 | 0.621 -> 0.668 | not demonstrated |
| ab_eb_rand25hi_x5 | 291 | 222 | -21.3 % [-30.8, -16.1] | 0.0012 | 1.0000 | -0.07 | 0/20 | 1.35 -> 1.44 | 0.863 -> 0.809 | SDN loses |
| ab_ec_r70_x10 | 154 | 149 | -4.4 % [-14.4, +2.0] | 0.0973 | 1.0000 | +0.00 | 0/20 | 1.12 -> 1.35 | 0.769 -> 0.769 | not demonstrated |

## AB: dnhp4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 194 | 191 | -2.2 % [-2.7, -1.1] | 0.0000 | 0.0242 | +0.00 | 0/20 | 0.88 -> 1.03 | 0.774 -> 0.792 | equivalent |
| ab_ea_i100_x30 | 67 | 62 | -6.5 % [-7.0, -6.0] | 0.0010 | 1.0000 | -0.00 | 0/20 | 0.67 -> 0.86 | 0.621 -> 0.675 | not demonstrated |
| ab_eb_rand25hi_x5 | 291 | 223 | -24.0 % [-34.8, -12.2] | 0.0017 | 1.0000 | -0.07 | 0/20 | 1.35 -> 1.44 | 0.863 -> 0.823 | SDN loses |
| ab_ec_r70_x10 | 154 | 144 | -8.7 % [-17.0, -1.7] | 0.0032 | 1.0000 | +0.00 | 0/20 | 1.12 -> 1.36 | 0.769 -> 0.740 | not demonstrated |

## AB: dnhp5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 194 | 192 | -2.2 % [-2.8, -1.7] | 0.0000 | 0.0242 | +0.00 | 0/20 | 0.88 -> 1.02 | 0.774 -> 0.794 | equivalent |
| ab_ea_i100_x30 | 67 | 62 | -6.5 % [-7.2, -5.7] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.67 -> 0.85 | 0.621 -> 0.668 | not demonstrated |
| ab_eb_rand25hi_x5 | 291 | 222 | -21.3 % [-30.8, -16.1] | 0.0012 | 1.0000 | -0.07 | 0/20 | 1.35 -> 1.44 | 0.863 -> 0.809 | SDN loses |
| ab_ec_r70_x10 | 154 | 149 | -4.4 % [-14.4, +2.0] | 0.0973 | 1.0000 | +0.00 | 0/20 | 1.12 -> 1.35 | 0.769 -> 0.769 | not demonstrated |

## AB: dnhp6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 194 | 192 | -2.2 % [-2.8, -1.7] | 0.0000 | 0.0242 | +0.00 | 0/20 | 0.88 -> 1.02 | 0.774 -> 0.794 | equivalent |
| ab_ea_i100_x30 | 67 | 62 | -6.5 % [-7.2, -5.7] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.67 -> 0.85 | 0.621 -> 0.668 | not demonstrated |
| ab_eb_rand25hi_x5 | 291 | 222 | -21.3 % [-30.8, -16.1] | 0.0012 | 1.0000 | -0.07 | 0/20 | 1.35 -> 1.44 | 0.863 -> 0.809 | SDN loses |
| ab_ec_r70_x10 | 154 | 149 | -4.4 % [-14.4, +2.0] | 0.0973 | 1.0000 | +0.00 | 0/20 | 1.12 -> 1.35 | 0.769 -> 0.769 | not demonstrated |

## AB: energyraw vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 194 | 282 | +44.1 % [+0.0, +44.5] | 0.0010 | 1.0000 | +0.00 | 0/20 | 0.88 -> 0.88 | 0.774 -> 0.850 | SDN wins |
| ab_ea_i100_x30 | 67 | 100 | +49.3 % [+0.0, +52.1] | 0.0010 | 1.0000 | +0.00 | 0/20 | 0.67 -> 0.67 | 0.621 -> 0.728 | SDN wins |
| ab_eb_rand25hi_x5 | 291 | 416 | +31.8 % [+17.4, +44.7] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.35 -> 1.36 | 0.863 -> 0.913 | SDN wins |
| ab_ec_r70_x10 | 154 | 203 | +32.0 % [+17.4, +39.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.12 -> 1.14 | 0.769 -> 0.821 | SDN wins |

