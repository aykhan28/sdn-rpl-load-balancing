# Phase 2 energy: arm vs base (parameters `check0.25ms`)

Lifetime to the first client battery; seed-paired; Holm within group and arm. Rule: docs/PHASE2_PLAN.md.

## EA: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 620 | 552 | -10.9 % [-14.6, -6.4] | 0.0002 | 1.0000 | +0.00 | 0/20 | 5.52 -> 6.03 | 0.984 -> 0.971 | SDN loses |
| ea_i100_x5 | 302 | 288 | -4.9 % [-5.7, -3.0] | 0.0003 | 1.0000 | +0.00 | 0/20 | 1.52 -> 1.67 | 0.898 -> 0.885 | not demonstrated |
| ea_i100_x10 | 181 | 179 | -4.3 % [-6.0, -3.1] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.02 -> 1.16 | 0.816 -> 0.821 | not demonstrated |
| ea_i100_x20 | 97 | 94 | -4.6 % [-5.9, -3.5] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.78 -> 0.95 | 0.704 -> 0.733 | not demonstrated |
| ea_i100_x30 | 65 | 61 | -7.0 % [-10.0, -5.9] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.73 -> 0.92 | 0.659 -> 0.699 | not demonstrated |
| ea_i75_x1 | 607 | 566 | -10.0 % [-12.4, -4.6] | 0.0002 | 1.0000 | +0.00 | 0/20 | 5.53 -> 5.94 | 0.983 -> 0.968 | SDN loses |
| ea_i75_x5 | 298 | 292 | -3.2 % [-5.8, -2.0] | 0.0041 | 1.0000 | +0.00 | 0/20 | 1.50 -> 1.66 | 0.898 -> 0.893 | not demonstrated |
| ea_i75_x10 | 185 | 183 | -2.6 % [-3.9, -1.0] | 0.0013 | 0.0163 | +0.00 | 0/20 | 0.99 -> 1.09 | 0.816 -> 0.824 | equivalent |
| ea_i75_x20 | 100 | 97 | -3.8 % [-4.4, -2.4] | 0.0000 | 0.4551 | +0.00 | 0/20 | 0.75 -> 0.90 | 0.695 -> 0.732 | not demonstrated |
| ea_i75_x30 | 67 | 66 | -3.0 % [-4.6, -1.6] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.69 -> 0.84 | 0.647 -> 0.689 | not demonstrated |
| ea_i50_x1 | 616 | 560 | -7.8 % [-12.7, -4.9] | 0.0002 | 1.0000 | +0.00 | 0/20 | 5.49 -> 5.88 | 0.983 -> 0.969 | not demonstrated |
| ea_i50_x5 | 301 | 288 | -4.5 % [-6.2, -3.4] | 0.0008 | 1.0000 | +0.00 | 0/20 | 1.49 -> 1.65 | 0.896 -> 0.879 | not demonstrated |
| ea_i50_x10 | 183 | 182 | -1.8 % [-2.3, +0.2] | 0.0306 | 0.0076 | +0.00 | 0/20 | 0.98 -> 1.11 | 0.803 -> 0.822 | equivalent |
| ea_i50_x20 | 101 | 100 | -1.3 % [-2.1, -1.0] | 0.0041 | 0.0785 | +0.00 | 0/20 | 0.74 -> 0.87 | 0.694 -> 0.735 | not demonstrated |
| ea_i50_x30 | 69 | 69 | -0.7 % [-1.6, +0.2] | 0.0583 | 1.0000 | +0.00 | 0/20 | 0.67 -> 0.80 | 0.642 -> 0.679 | not demonstrated |

## EA: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 620 | 552 | -10.9 % [-14.6, -6.4] | 0.0002 | 1.0000 | +0.00 | 0/20 | 5.52 -> 6.03 | 0.984 -> 0.971 | SDN loses |
| ea_i100_x5 | 302 | 288 | -4.9 % [-5.7, -3.0] | 0.0003 | 1.0000 | +0.00 | 0/20 | 1.52 -> 1.67 | 0.898 -> 0.885 | not demonstrated |
| ea_i100_x10 | 181 | 179 | -4.3 % [-6.0, -3.1] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.02 -> 1.16 | 0.816 -> 0.821 | not demonstrated |
| ea_i100_x20 | 97 | 93 | -5.0 % [-6.0, -3.5] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.78 -> 0.95 | 0.704 -> 0.733 | not demonstrated |
| ea_i100_x30 | 65 | 61 | -7.0 % [-10.0, -5.9] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.73 -> 0.92 | 0.659 -> 0.699 | not demonstrated |
| ea_i75_x1 | 607 | 566 | -10.0 % [-12.4, -4.6] | 0.0002 | 1.0000 | +0.00 | 0/20 | 5.53 -> 5.94 | 0.983 -> 0.968 | SDN loses |
| ea_i75_x5 | 298 | 292 | -3.2 % [-5.8, -2.0] | 0.0041 | 1.0000 | +0.00 | 0/20 | 1.50 -> 1.66 | 0.898 -> 0.893 | not demonstrated |
| ea_i75_x10 | 185 | 183 | -2.6 % [-3.9, -1.0] | 0.0013 | 0.0163 | +0.00 | 0/20 | 0.99 -> 1.09 | 0.816 -> 0.824 | equivalent |
| ea_i75_x20 | 100 | 97 | -3.8 % [-4.4, -2.4] | 0.0000 | 0.4551 | +0.00 | 0/20 | 0.75 -> 0.90 | 0.695 -> 0.732 | not demonstrated |
| ea_i75_x30 | 67 | 66 | -3.0 % [-4.6, -1.6] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.69 -> 0.84 | 0.647 -> 0.689 | not demonstrated |
| ea_i50_x1 | 616 | 563 | -7.8 % [-11.6, -4.9] | 0.0002 | 1.0000 | +0.00 | 0/20 | 5.49 -> 5.88 | 0.983 -> 0.969 | not demonstrated |
| ea_i50_x5 | 301 | 287 | -4.6 % [-6.4, -3.4] | 0.0008 | 1.0000 | +0.00 | 0/20 | 1.49 -> 1.67 | 0.896 -> 0.879 | not demonstrated |
| ea_i50_x10 | 183 | 182 | -1.8 % [-2.3, +0.2] | 0.0306 | 0.0076 | +0.00 | 0/20 | 0.98 -> 1.11 | 0.803 -> 0.822 | equivalent |
| ea_i50_x20 | 101 | 100 | -1.3 % [-2.1, -1.0] | 0.0041 | 0.0785 | +0.00 | 0/20 | 0.74 -> 0.87 | 0.694 -> 0.735 | not demonstrated |
| ea_i50_x30 | 69 | 69 | -0.7 % [-1.6, +0.2] | 0.0583 | 1.0000 | +0.00 | 0/20 | 0.67 -> 0.80 | 0.642 -> 0.679 | not demonstrated |

## EA: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 620 | 595 | -7.2 % [-9.8, -2.5] | 0.0023 | 0.8919 | +0.00 | 0/20 | 5.52 -> 5.78 | 0.984 -> 0.974 | not demonstrated |
| ea_i100_x5 | 302 | 299 | -0.4 % [-1.7, +0.3] | 1.0000 | 0.0000 | +0.00 | 0/20 | 1.52 -> 1.60 | 0.898 -> 0.899 | equivalent |
| ea_i100_x10 | 181 | 180 | -0.3 % [-0.9, +0.0] | 0.4468 | 0.0000 | +0.00 | 0/20 | 1.02 -> 1.07 | 0.816 -> 0.826 | equivalent |
| ea_i100_x20 | 97 | 96 | -1.8 % [-2.6, -0.5] | 0.0027 | 0.0000 | +0.00 | 0/20 | 0.78 -> 0.86 | 0.704 -> 0.723 | equivalent |
| ea_i100_x30 | 65 | 64 | -3.1 % [-4.6, -1.6] | 0.0001 | 0.0073 | +0.00 | 0/20 | 0.73 -> 0.81 | 0.659 -> 0.691 | equivalent |
| ea_i75_x1 | 607 | 595 | -4.3 % [-7.0, -1.8] | 0.0027 | 0.7841 | +0.00 | 0/20 | 5.53 -> 5.81 | 0.983 -> 0.975 | not demonstrated |
| ea_i75_x5 | 298 | 297 | -0.7 % [-1.7, +0.2] | 1.0000 | 0.0002 | +0.00 | 0/20 | 1.50 -> 1.60 | 0.898 -> 0.899 | equivalent |
| ea_i75_x10 | 185 | 184 | -0.2 % [-1.4, +0.3] | 1.0000 | 0.0000 | +0.00 | 0/20 | 0.99 -> 1.07 | 0.816 -> 0.833 | equivalent |
| ea_i75_x20 | 100 | 99 | -0.6 % [-0.9, -0.0] | 0.0658 | 0.0000 | +0.00 | 0/20 | 0.75 -> 0.82 | 0.695 -> 0.724 | equivalent |
| ea_i75_x30 | 67 | 67 | -1.1 % [-1.7, -0.4] | 0.0616 | 0.0017 | +0.00 | 0/20 | 0.69 -> 0.76 | 0.647 -> 0.684 | equivalent |
| ea_i50_x1 | 616 | 610 | -2.1 % [-3.9, +0.3] | 0.2621 | 0.0073 | +0.00 | 0/20 | 5.49 -> 5.77 | 0.983 -> 0.976 | equivalent |
| ea_i50_x5 | 301 | 302 | -0.1 % [-1.0, +0.5] | 1.0000 | 0.0001 | +0.00 | 0/20 | 1.49 -> 1.58 | 0.896 -> 0.899 | equivalent |
| ea_i50_x10 | 183 | 185 | +0.9 % [-0.1, +1.0] | 1.0000 | 0.0000 | +0.00 | 0/20 | 0.98 -> 1.05 | 0.803 -> 0.819 | equivalent |
| ea_i50_x20 | 101 | 101 | +0.1 % [-0.3, +0.3] | 1.0000 | 0.0000 | +0.00 | 0/20 | 0.74 -> 0.79 | 0.694 -> 0.719 | equivalent |
| ea_i50_x30 | 69 | 69 | +0.4 % [-0.0, +0.9] | 0.2069 | 0.0000 | +0.00 | 0/20 | 0.67 -> 0.73 | 0.642 -> 0.686 | equivalent |

## EA: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 620 | 678 | +7.9 % [+3.7, +10.7] | 0.0007 | 1.0000 | +0.00 | 0/20 | 5.52 -> 5.65 | 0.984 -> 0.985 | not demonstrated |
| ea_i100_x5 | 302 | 392 | +29.5 % [+25.7, +33.5] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.52 -> 1.54 | 0.898 -> 0.931 | SDN wins |
| ea_i100_x10 | 181 | 256 | +39.5 % [+0.0, +42.9] | 0.0029 | 1.0000 | +0.00 | 0/20 | 1.02 -> 1.01 | 0.816 -> 0.873 | SDN wins |
| ea_i100_x20 | 97 | 145 | +47.9 % [+43.0, +49.6] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.78 -> 0.79 | 0.704 -> 0.797 | SDN wins |
| ea_i100_x30 | 65 | 96 | +46.4 % [+0.0, +47.8] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.73 -> 0.73 | 0.659 -> 0.758 | SDN wins |
| ea_i75_x1 | 607 | 680 | +10.3 % [+2.2, +12.3] | 0.0007 | 1.0000 | +0.00 | 0/20 | 5.53 -> 5.58 | 0.983 -> 0.985 | SDN wins |
| ea_i75_x5 | 298 | 397 | +31.9 % [+30.0, +34.2] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.50 -> 1.53 | 0.898 -> 0.933 | SDN wins |
| ea_i75_x10 | 185 | 261 | +34.8 % [+0.0, +41.2] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.99 -> 1.01 | 0.816 -> 0.869 | SDN wins |
| ea_i75_x20 | 100 | 147 | +45.7 % [+44.4, +47.7] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.75 -> 0.76 | 0.695 -> 0.791 | SDN wins |
| ea_i75_x30 | 67 | 100 | +45.8 % [+0.0, +49.2] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.69 -> 0.70 | 0.647 -> 0.746 | SDN wins |
| ea_i50_x1 | 616 | 676 | +8.9 % [+3.7, +10.1] | 0.0007 | 1.0000 | +0.00 | 0/20 | 5.49 -> 5.54 | 0.983 -> 0.983 | not demonstrated |
| ea_i50_x5 | 301 | 400 | +32.4 % [+26.7, +33.6] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.49 -> 1.52 | 0.896 -> 0.933 | SDN wins |
| ea_i50_x10 | 183 | 261 | +38.4 % [+0.0, +43.7] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.98 -> 0.99 | 0.803 -> 0.869 | SDN wins |
| ea_i50_x20 | 101 | 151 | +48.9 % [+47.2, +50.9] | 0.0007 | 1.0000 | +0.00 | 0/20 | 0.74 -> 0.75 | 0.694 -> 0.791 | SDN wins |
| ea_i50_x30 | 69 | 104 | +50.0 % [+0.0, +51.8] | 0.0029 | 1.0000 | +0.00 | 0/20 | 0.67 -> 0.67 | 0.642 -> 0.744 | SDN wins |

## EB: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 328 | 325 | +0.0 % [-3.0, +8.0] | 1.0000 | 1.0000 | -0.04 | 0/20 | 3.76 -> 4.07 | 0.908 -> 0.911 | not demonstrated |
| eb_grid25_x5 | 176 | 188 | +0.4 % [-2.3, +7.7] | 1.0000 | 1.0000 | -0.03 | 0/20 | 2.16 -> 2.34 | 0.815 -> 0.834 | not demonstrated |
| eb_grid25_x10 | 99 | 101 | +0.0 % [-7.4, +11.9] | 1.0000 | 1.0000 | -0.21 | 0/20 | 1.77 -> 1.92 | 0.760 -> 0.778 | not demonstrated |
| eb_rand25lo_x2 | 513 | 382 | -21.0 % [-26.9, -12.8] | 0.0030 | 1.0000 | -0.11 | 0/20 | 3.05 -> 3.53 | 0.982 -> 0.940 | SDN loses |
| eb_rand25lo_x5 | 377 | 218 | -29.6 % [-43.2, -26.0] | 0.0007 | 1.0000 | -0.05 | 0/20 | 1.51 -> 1.79 | 0.949 -> 0.855 | SDN loses |
| eb_rand25lo_x10 | 235 | 159 | -25.0 % [-35.5, -9.1] | 0.0057 | 1.0000 | -0.04 | 0/20 | 1.03 -> 1.21 | 0.893 -> 0.838 | SDN loses |
| eb_rand25hi_x2 | 434 | 362 | -13.8 % [-23.7, -0.6] | 0.0373 | 1.0000 | -0.08 | 0/20 | 3.20 -> 3.57 | 0.958 -> 0.934 | SDN loses |
| eb_rand25hi_x5 | 261 | 195 | -24.7 % [-30.6, -13.5] | 0.0008 | 1.0000 | -0.07 | 0/20 | 1.67 -> 1.89 | 0.894 -> 0.861 | SDN loses |
| eb_rand25hi_x10 | 160 | 118 | -28.2 % [-32.5, -22.7] | 0.0001 | 1.0000 | -0.05 | 0/20 | 1.22 -> 1.44 | 0.849 -> 0.768 | SDN loses |
| eb_rand50hi_x2 | 238 | 225 | -11.3 % [-16.4, -1.6] | 0.0566 | 1.0000 | -0.14 | 0/20 | 3.80 -> 4.21 | 0.882 -> 0.866 | not demonstrated |
| eb_rand50hi_x5 | 108 | 109 | -10.5 % [-23.0, +0.0] | 0.0697 | 1.0000 | -0.10 | 0/20 | 2.34 -> 2.53 | 0.734 -> 0.720 | not demonstrated |
| eb_rand50hi_x10 | 54 | 49 | -3.9 % [-11.4, +0.0] | 0.0671 | 1.0000 | -0.16 | 1/20 | 2.24 -> 2.40 | 0.674 -> 0.674 | not demonstrated |

## EB: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 328 | 325 | +0.0 % [-3.0, +8.0] | 1.0000 | 1.0000 | -0.04 | 0/20 | 3.76 -> 4.07 | 0.908 -> 0.911 | not demonstrated |
| eb_grid25_x5 | 176 | 188 | +0.4 % [-2.3, +7.7] | 1.0000 | 1.0000 | -0.03 | 0/20 | 2.16 -> 2.34 | 0.815 -> 0.834 | not demonstrated |
| eb_grid25_x10 | 99 | 101 | +0.0 % [-7.4, +11.9] | 1.0000 | 1.0000 | -0.21 | 0/20 | 1.77 -> 1.92 | 0.760 -> 0.778 | not demonstrated |
| eb_rand25lo_x2 | 513 | 382 | -21.0 % [-26.9, -12.8] | 0.0030 | 1.0000 | -0.11 | 0/20 | 3.05 -> 3.53 | 0.982 -> 0.940 | SDN loses |
| eb_rand25lo_x5 | 377 | 218 | -29.6 % [-43.2, -26.0] | 0.0007 | 1.0000 | -0.05 | 0/20 | 1.51 -> 1.79 | 0.949 -> 0.855 | SDN loses |
| eb_rand25lo_x10 | 235 | 159 | -25.0 % [-35.5, -9.1] | 0.0057 | 1.0000 | -0.04 | 0/20 | 1.03 -> 1.21 | 0.893 -> 0.838 | SDN loses |
| eb_rand25hi_x2 | 434 | 362 | -13.8 % [-23.7, -0.6] | 0.0373 | 1.0000 | -0.08 | 0/20 | 3.20 -> 3.57 | 0.958 -> 0.934 | SDN loses |
| eb_rand25hi_x5 | 261 | 195 | -24.7 % [-30.6, -13.5] | 0.0008 | 1.0000 | -0.07 | 0/20 | 1.67 -> 1.89 | 0.894 -> 0.861 | SDN loses |
| eb_rand25hi_x10 | 160 | 118 | -28.2 % [-32.5, -22.7] | 0.0001 | 1.0000 | -0.05 | 0/20 | 1.22 -> 1.44 | 0.849 -> 0.768 | SDN loses |
| eb_rand50hi_x2 | 238 | 225 | -11.3 % [-16.4, -1.6] | 0.0472 | 1.0000 | -0.14 | 0/20 | 3.80 -> 4.21 | 0.882 -> 0.866 | SDN loses |
| eb_rand50hi_x5 | 108 | 109 | -10.5 % [-23.0, +0.0] | 0.0697 | 1.0000 | -0.10 | 0/20 | 2.34 -> 2.53 | 0.734 -> 0.720 | not demonstrated |
| eb_rand50hi_x10 | 54 | 49 | -4.4 % [-17.7, +0.0] | 0.0403 | 1.0000 | -0.13 | 1/20 | 2.24 -> 2.40 | 0.674 -> 0.677 | not demonstrated |

## EB: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 328 | 358 | +9.0 % [+0.6, +17.0] | 0.0038 | 1.0000 | +0.00 | 0/20 | 3.76 -> 3.88 | 0.908 -> 0.926 | not demonstrated |
| eb_grid25_x5 | 176 | 204 | +15.1 % [+4.0, +24.4] | 0.0037 | 1.0000 | +0.00 | 0/20 | 2.16 -> 2.19 | 0.815 -> 0.838 | SDN wins |
| eb_grid25_x10 | 99 | 112 | +10.7 % [+4.5, +17.1] | 0.0013 | 1.0000 | +0.00 | 0/20 | 1.77 -> 1.73 | 0.760 -> 0.776 | SDN wins |
| eb_rand25lo_x2 | 513 | 505 | +0.0 % [-5.8, +0.8] | 0.7964 | 0.7472 | +0.00 | 0/20 | 3.05 -> 3.12 | 0.982 -> 0.976 | not demonstrated |
| eb_rand25lo_x5 | 377 | 373 | +0.0 % [-0.5, +0.0] | 0.9013 | 0.2767 | +0.00 | 0/20 | 1.51 -> 1.51 | 0.949 -> 0.945 | not demonstrated |
| eb_rand25lo_x10 | 235 | 213 | -1.5 % [-4.8, +0.0] | 0.5232 | 0.6624 | +0.00 | 0/20 | 1.03 -> 1.05 | 0.893 -> 0.886 | not demonstrated |
| eb_rand25hi_x2 | 434 | 400 | -5.0 % [-10.6, +4.4] | 0.9013 | 1.0000 | -0.08 | 0/20 | 3.20 -> 3.41 | 0.958 -> 0.953 | not demonstrated |
| eb_rand25hi_x5 | 261 | 253 | -5.8 % [-13.0, +3.0] | 0.9013 | 1.0000 | +0.00 | 0/20 | 1.67 -> 1.74 | 0.894 -> 0.908 | not demonstrated |
| eb_rand25hi_x10 | 160 | 155 | -3.5 % [-12.7, +2.2] | 0.7964 | 1.0000 | +0.00 | 0/20 | 1.22 -> 1.25 | 0.849 -> 0.836 | not demonstrated |
| eb_rand50hi_x2 | 238 | 249 | +0.8 % [-0.5, +6.6] | 0.9013 | 1.0000 | -0.03 | 0/20 | 3.80 -> 3.94 | 0.882 -> 0.888 | not demonstrated |
| eb_rand50hi_x5 | 108 | 116 | +3.9 % [+0.0, +13.7] | 0.5232 | 1.0000 | -0.01 | 0/20 | 2.34 -> 2.34 | 0.734 -> 0.745 | not demonstrated |
| eb_rand50hi_x10 | 54 | 54 | +0.0 % [+0.0, +3.7] | 0.3516 | 1.0000 | +0.00 | 1/20 | 2.24 -> 2.31 | 0.674 -> 0.674 | not demonstrated |

## EB: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 328 | 370 | +18.4 % [+4.4, +24.1] | 0.0003 | 1.0000 | +0.00 | 0/20 | 3.76 -> 4.07 | 0.908 -> 0.927 | SDN wins |
| eb_grid25_x5 | 176 | 218 | +22.8 % [+16.2, +36.5] | 0.0000 | 1.0000 | -0.02 | 0/20 | 2.16 -> 2.28 | 0.815 -> 0.858 | SDN wins |
| eb_grid25_x10 | 99 | 125 | +23.7 % [+17.5, +34.4] | 0.0000 | 1.0000 | -0.09 | 0/20 | 1.77 -> 1.91 | 0.760 -> 0.807 | SDN wins |
| eb_rand25lo_x2 | 513 | 556 | +5.4 % [+0.0, +8.9] | 0.0037 | 1.0000 | +0.00 | 0/20 | 3.05 -> 3.10 | 0.982 -> 0.982 | not demonstrated |
| eb_rand25lo_x5 | 377 | 386 | +0.0 % [+0.0, +11.9] | 0.0186 | 1.0000 | +0.00 | 0/20 | 1.51 -> 1.54 | 0.949 -> 0.949 | not demonstrated |
| eb_rand25lo_x10 | 235 | 240 | +0.0 % [+0.0, +16.7] | 0.0186 | 1.0000 | +0.00 | 0/20 | 1.03 -> 1.04 | 0.893 -> 0.896 | not demonstrated |
| eb_rand25hi_x2 | 434 | 496 | +15.5 % [+9.8, +17.2] | 0.0001 | 1.0000 | +0.00 | 0/20 | 3.20 -> 3.34 | 0.958 -> 0.969 | SDN wins |
| eb_rand25hi_x5 | 261 | 323 | +17.2 % [+7.3, +29.5] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.67 -> 1.70 | 0.894 -> 0.925 | SDN wins |
| eb_rand25hi_x10 | 160 | 202 | +27.6 % [+12.5, +35.9] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.22 -> 1.24 | 0.849 -> 0.879 | SDN wins |
| eb_rand50hi_x2 | 238 | 289 | +17.1 % [+7.9, +26.1] | 0.0000 | 1.0000 | -0.00 | 0/20 | 3.80 -> 4.06 | 0.882 -> 0.898 | SDN wins |
| eb_rand50hi_x5 | 108 | 155 | +21.8 % [+15.5, +39.9] | 0.0000 | 1.0000 | -0.01 | 0/20 | 2.34 -> 2.44 | 0.734 -> 0.800 | SDN wins |
| eb_rand50hi_x10 | 54 | 65 | +21.5 % [+7.6, +28.6] | 0.0008 | 1.0000 | -0.27 | 1/20 | 2.24 -> 2.59 | 0.674 -> 0.731 | SDN wins |

## EB2: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 206 | 178 | -3.8 % [-15.2, +0.0] | 0.2647 | 1.0000 | -0.19 | 0/20 | 4.18 -> 4.53 | 0.822 -> 0.784 | not demonstrated |
| eb2_rand50sp_x5 | 95 | 85 | -4.5 % [-25.3, +0.1] | 0.1938 | 1.0000 | -0.06 | 0/20 | 2.67 -> 2.97 | 0.685 -> 0.649 | not demonstrated |
| eb2_rand50sp_x10 | 38 | 36 | -1.2 % [-9.7, +0.0] | 0.2647 | 1.0000 | -0.25 | 1/20 | 2.78 -> 3.46 | 0.620 -> 0.583 | not demonstrated |
| eb2_rand50dn_x2 | 325 | 285 | -10.2 % [-15.6, -3.0] | 0.0061 | 1.0000 | -0.10 | 0/20 | 3.58 -> 4.05 | 0.941 -> 0.922 | SDN loses |
| eb2_rand50dn_x5 | 177 | 160 | -9.2 % [-17.6, -0.7] | 0.1938 | 1.0000 | -0.09 | 0/20 | 2.00 -> 2.31 | 0.850 -> 0.840 | not demonstrated |
| eb2_rand50dn_x10 | 96 | 74 | -19.0 % [-28.2, -4.5] | 0.0278 | 1.0000 | -0.15 | 0/20 | 1.64 -> 1.95 | 0.803 -> 0.779 | SDN loses |

## EB2: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 206 | 178 | -3.8 % [-15.2, +0.0] | 0.2647 | 1.0000 | -0.19 | 0/20 | 4.18 -> 4.53 | 0.822 -> 0.784 | not demonstrated |
| eb2_rand50sp_x5 | 95 | 85 | -4.5 % [-25.3, +0.1] | 0.1938 | 1.0000 | -0.06 | 0/20 | 2.67 -> 2.97 | 0.685 -> 0.649 | not demonstrated |
| eb2_rand50sp_x10 | 38 | 37 | -3.1 % [-8.5, +0.0] | 0.2647 | 1.0000 | -0.56 | 1/20 | 2.78 -> 3.39 | 0.620 -> 0.603 | not demonstrated |
| eb2_rand50dn_x2 | 325 | 285 | -10.2 % [-15.6, -3.0] | 0.0061 | 1.0000 | -0.10 | 0/20 | 3.58 -> 4.05 | 0.941 -> 0.922 | SDN loses |
| eb2_rand50dn_x5 | 177 | 160 | -9.2 % [-17.6, -0.7] | 0.1938 | 1.0000 | -0.09 | 0/20 | 2.00 -> 2.31 | 0.850 -> 0.840 | not demonstrated |
| eb2_rand50dn_x10 | 96 | 74 | -19.0 % [-28.2, -4.5] | 0.0278 | 1.0000 | -0.15 | 0/20 | 1.64 -> 1.95 | 0.803 -> 0.779 | SDN loses |

## EB2: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 206 | 220 | +1.7 % [+0.0, +10.5] | 0.0029 | 1.0000 | +0.00 | 0/20 | 4.18 -> 4.23 | 0.822 -> 0.843 | not demonstrated |
| eb2_rand50sp_x5 | 95 | 105 | +0.5 % [+0.0, +4.7] | 0.6057 | 0.3318 | +0.00 | 0/20 | 2.67 -> 2.66 | 0.685 -> 0.706 | not demonstrated |
| eb2_rand50sp_x10 | 38 | 39 | +0.0 % [+0.0, +1.7] | 1.0000 | 0.2175 | +0.00 | 1/20 | 2.78 -> 2.75 | 0.620 -> 0.601 | not demonstrated |
| eb2_rand50dn_x2 | 325 | 340 | +1.3 % [-7.9, +7.8] | 1.0000 | 0.3318 | +0.00 | 0/20 | 3.58 -> 3.76 | 0.941 -> 0.943 | not demonstrated |
| eb2_rand50dn_x5 | 177 | 190 | +3.5 % [-1.5, +10.9] | 0.2468 | 1.0000 | -0.00 | 0/20 | 2.00 -> 2.03 | 0.850 -> 0.865 | not demonstrated |
| eb2_rand50dn_x10 | 96 | 100 | +0.0 % [-1.0, +7.6] | 0.6489 | 0.5793 | +0.00 | 0/20 | 1.64 -> 1.63 | 0.803 -> 0.805 | not demonstrated |

## EB2: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 206 | 240 | +25.5 % [+11.2, +33.4] | 0.0000 | 1.0000 | -0.03 | 0/20 | 4.18 -> 4.38 | 0.822 -> 0.846 | SDN wins |
| eb2_rand50sp_x5 | 95 | 121 | +27.8 % [+7.2, +37.3] | 0.0000 | 1.0000 | -0.01 | 0/20 | 2.67 -> 2.77 | 0.685 -> 0.731 | SDN wins |
| eb2_rand50sp_x10 | 38 | 42 | +13.3 % [+5.2, +28.8] | 0.0007 | 1.0000 | -0.16 | 1/20 | 2.78 -> 3.01 | 0.620 -> 0.654 | SDN wins |
| eb2_rand50dn_x2 | 325 | 388 | +15.3 % [+10.6, +21.8] | 0.0000 | 1.0000 | +0.00 | 0/20 | 3.58 -> 3.75 | 0.941 -> 0.950 | SDN wins |
| eb2_rand50dn_x5 | 177 | 230 | +27.4 % [+18.5, +45.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 2.00 -> 2.05 | 0.850 -> 0.889 | SDN wins |
| eb2_rand50dn_x10 | 96 | 122 | +24.5 % [+7.1, +29.7] | 0.0003 | 1.0000 | -0.01 | 0/20 | 1.64 -> 1.72 | 0.803 -> 0.827 | SDN wins |

## EC: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 280 | 265 | -5.7 % [-8.3, -2.7] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.63 -> 1.80 | 0.899 -> 0.892 | not demonstrated |
| ec_r90_x10 | 164 | 160 | -4.4 % [-5.9, -2.3] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.10 -> 1.25 | 0.806 -> 0.804 | not demonstrated |
| ec_r70_x5 | 233 | 225 | -7.0 % [-13.3, +1.2] | 0.0344 | 1.0000 | +0.00 | 0/20 | 2.01 -> 2.24 | 0.898 -> 0.881 | not demonstrated |
| ec_r70_x10 | 139 | 135 | -6.3 % [-11.8, -0.8] | 0.0344 | 1.0000 | +0.00 | 0/20 | 1.42 -> 1.65 | 0.829 -> 0.832 | not demonstrated |

## EC: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 280 | 265 | -5.5 % [-7.9, -2.6] | 0.0018 | 1.0000 | +0.00 | 0/20 | 1.63 -> 1.80 | 0.899 -> 0.892 | not demonstrated |
| ec_r90_x10 | 164 | 160 | -4.4 % [-5.9, -2.3] | 0.0001 | 1.0000 | +0.00 | 0/20 | 1.10 -> 1.25 | 0.806 -> 0.806 | not demonstrated |
| ec_r70_x5 | 233 | 225 | -7.0 % [-13.3, +1.2] | 0.0344 | 1.0000 | +0.00 | 0/20 | 2.01 -> 2.24 | 0.898 -> 0.881 | not demonstrated |
| ec_r70_x10 | 139 | 135 | -6.3 % [-11.8, -0.8] | 0.0344 | 1.0000 | +0.00 | 0/20 | 1.42 -> 1.65 | 0.829 -> 0.832 | not demonstrated |

## EC: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 280 | 280 | +0.5 % [-1.7, +1.3] | 1.0000 | 0.0002 | +0.00 | 0/20 | 1.63 -> 1.75 | 0.899 -> 0.908 | equivalent |
| ec_r90_x10 | 164 | 163 | -0.9 % [-1.9, +0.3] | 0.3820 | 0.0002 | +0.00 | 0/20 | 1.10 -> 1.19 | 0.806 -> 0.816 | equivalent |
| ec_r70_x5 | 233 | 234 | +0.2 % [-3.1, +1.5] | 1.0000 | 0.0153 | +0.00 | 0/20 | 2.01 -> 2.12 | 0.898 -> 0.899 | equivalent |
| ec_r70_x10 | 139 | 140 | -0.0 % [-3.2, +4.2] | 1.0000 | 0.0319 | +0.00 | 0/20 | 1.42 -> 1.56 | 0.829 -> 0.843 | equivalent |

## EC: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 280 | 356 | +25.4 % [+14.3, +28.5] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.63 -> 1.65 | 0.899 -> 0.924 | SDN wins |
| ec_r90_x10 | 164 | 231 | +33.6 % [+12.1, +41.3] | 0.0002 | 1.0000 | +0.00 | 0/20 | 1.10 -> 1.11 | 0.806 -> 0.863 | SDN wins |
| ec_r70_x5 | 233 | 285 | +16.6 % [+1.7, +23.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 2.01 -> 2.05 | 0.898 -> 0.918 | SDN wins |
| ec_r70_x10 | 139 | 176 | +22.4 % [+14.7, +26.9] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.42 -> 1.45 | 0.829 -> 0.868 | SDN wins |

## ED: jain vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 265 | 190 | -22.8 % [-29.3, -9.8] | 0.0000 | 1.0000 | -0.02 | 0/20 | 0.93 -> 1.12 | 0.860 -> 0.813 | SDN loses |
| ed_rep_x10 | 269 | 204 | -25.9 % [-41.1, -16.6] | 0.0000 | 1.0000 | -0.22 | 0/20 | 0.95 -> 1.27 | 0.898 -> 0.850 | SDN loses |
| ed_once_x20 | 148 | 101 | -13.5 % [-30.6, -7.0] | 0.0000 | 1.0000 | -0.01 | 0/20 | 0.73 -> 0.95 | 0.777 -> 0.722 | SDN loses |
| ed_rep_x20 | 150 | 116 | -21.9 % [-31.8, -9.9] | 0.0000 | 1.0000 | -0.21 | 0/20 | 0.74 -> 1.02 | 0.833 -> 0.803 | SDN loses |

## ED: dnh vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 265 | 190 | -22.8 % [-29.3, -9.8] | 0.0000 | 1.0000 | -0.02 | 0/20 | 0.93 -> 1.12 | 0.860 -> 0.813 | SDN loses |
| ed_rep_x10 | 269 | 204 | -25.9 % [-41.1, -16.6] | 0.0000 | 1.0000 | -0.22 | 0/20 | 0.95 -> 1.27 | 0.898 -> 0.850 | SDN loses |
| ed_once_x20 | 148 | 102 | -9.9 % [-30.0, -6.6] | 0.0000 | 1.0000 | -0.01 | 0/20 | 0.73 -> 0.94 | 0.777 -> 0.725 | not demonstrated |
| ed_rep_x20 | 150 | 114 | -22.1 % [-31.8, -9.9] | 0.0000 | 1.0000 | -0.22 | 0/20 | 0.74 -> 1.06 | 0.833 -> 0.805 | SDN loses |

## ED: fixed vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 265 | 268 | -0.9 % [-1.5, +1.9] | 0.8124 | 0.0160 | -0.01 | 0/20 | 0.93 -> 1.03 | 0.860 -> 0.874 | equivalent |
| ed_rep_x10 | 269 | 262 | -2.2 % [-5.0, -0.1] | 0.0286 | 0.0242 | -0.05 | 0/20 | 0.95 -> 1.09 | 0.898 -> 0.909 | equivalent |
| ed_once_x20 | 148 | 145 | -1.7 % [-2.7, -0.8] | 0.0479 | 0.0160 | -0.00 | 0/20 | 0.73 -> 0.82 | 0.777 -> 0.805 | equivalent |
| ed_rep_x20 | 150 | 145 | -2.5 % [-3.9, -0.9] | 0.0286 | 0.0046 | -0.05 | 0/20 | 0.74 -> 0.87 | 0.833 -> 0.862 | equivalent |

## ED: energy vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 265 | 265 | +0.0 % [+0.0, +0.7] | 0.2661 | 0.1448 | +0.00 | 0/20 | 0.93 -> 0.93 | 0.860 -> 0.867 | not demonstrated |
| ed_rep_x10 | 269 | 330 | +22.0 % [+0.0, +25.7] | 0.0015 | 1.0000 | +0.00 | 0/20 | 0.95 -> 0.96 | 0.898 -> 0.929 | SDN wins |
| ed_once_x20 | 148 | 149 | +1.0 % [+0.1, +21.8] | 0.0093 | 1.0000 | +0.00 | 0/20 | 0.73 -> 0.74 | 0.777 -> 0.792 | not demonstrated |
| ed_rep_x20 | 150 | 191 | +28.6 % [+25.7, +38.1] | 0.0001 | 1.0000 | +0.00 | 0/20 | 0.74 -> 0.75 | 0.833 -> 0.888 | SDN wins |

## EE: jain vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 231 | 240 | +0.8 % [-2.4, +5.1] | 0.5885 | 0.3037 | +0.05 | 0/20 | 10.05 -> 9.82 | 0.765 -> 0.773 | not demonstrated |
| ee_kill1_x10 | 68 | 69 | -0.0 % [-1.5, +2.9] | 0.5885 | 0.0003 | +0.11 | 0/20 | 2.36 -> 2.26 | 0.551 -> 0.546 | equivalent |
| ee_kill2_x1 | 228 | 215 | -6.1 % [-20.0, +0.0] | 0.0229 | 1.0000 | -1.88 | 0/20 | 10.06 -> 11.21 | 0.774 -> 0.775 | not demonstrated |
| ee_kill2_x10 | 167 | 107 | -34.1 % [-56.4, -16.4] | 0.0000 | 1.0000 | -5.03 | 0/20 | 1.60 -> 2.26 | 0.824 -> 0.791 | SDN loses |

## EE: dnh vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 231 | 240 | +0.8 % [-2.4, +5.1] | 0.5885 | 0.3037 | +0.05 | 0/20 | 10.05 -> 9.82 | 0.765 -> 0.773 | not demonstrated |
| ee_kill1_x10 | 68 | 69 | -0.0 % [-1.5, +2.9] | 0.5885 | 0.0003 | +0.11 | 0/20 | 2.36 -> 2.26 | 0.551 -> 0.546 | equivalent |
| ee_kill2_x1 | 228 | 215 | -6.1 % [-20.0, +0.0] | 0.0229 | 1.0000 | -1.88 | 0/20 | 10.06 -> 11.21 | 0.774 -> 0.775 | not demonstrated |
| ee_kill2_x10 | 167 | 107 | -34.1 % [-56.4, -16.4] | 0.0000 | 1.0000 | -5.03 | 0/20 | 1.60 -> 2.26 | 0.824 -> 0.791 | SDN loses |

## EE: fixed vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 231 | 235 | +0.0 % [-1.7, +3.0] | 1.0000 | 0.0149 | -0.00 | 0/20 | 10.05 -> 9.75 | 0.765 -> 0.772 | equivalent |
| ee_kill1_x10 | 68 | 68 | +0.0 % [-0.2, +0.0] | 1.0000 | 0.0000 | -0.00 | 0/20 | 2.36 -> 2.33 | 0.551 -> 0.551 | equivalent |
| ee_kill2_x1 | 228 | 229 | +0.0 % [+0.0, +0.0] | 1.0000 | 0.0011 | -0.21 | 0/20 | 10.06 -> 10.10 | 0.774 -> 0.787 | equivalent |
| ee_kill2_x10 | 167 | 156 | -0.7 % [-9.5, +0.0] | 0.0068 | 0.5511 | -0.13 | 0/20 | 1.60 -> 1.67 | 0.824 -> 0.813 | not demonstrated |

## EE: energy vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 231 | 235 | +0.0 % [-1.2, +1.8] | 1.0000 | 0.0179 | -0.03 | 0/20 | 10.05 -> 10.10 | 0.765 -> 0.768 | equivalent |
| ee_kill1_x10 | 68 | 68 | +0.0 % [-1.5, +0.1] | 1.0000 | 0.0000 | +0.00 | 0/20 | 2.36 -> 2.27 | 0.551 -> 0.566 | equivalent |
| ee_kill2_x1 | 228 | 230 | +0.0 % [+0.0, +1.0] | 0.9297 | 0.0003 | -0.06 | 0/20 | 10.06 -> 10.16 | 0.774 -> 0.782 | equivalent |
| ee_kill2_x10 | 167 | 165 | +0.0 % [-2.6, +0.8] | 1.0000 | 0.0008 | -0.04 | 0/20 | 1.60 -> 1.60 | 0.824 -> 0.840 | equivalent |

## EF: jain vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 662 | 657 | -2.3 % [-7.7, +0.9] | 0.3118 | 0.2943 | +0.00 | 0/20 | 5.25 -> 5.35 | 0.982 -> 0.975 | not demonstrated |
| ef_ctrl_x10 | 184 | 191 | +4.0 % [+1.1, +7.1] | 0.0017 | 0.2943 | +0.00 | 0/20 | 0.99 -> 1.01 | 0.808 -> 0.834 | not demonstrated |

## EF: dnh vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 662 | 657 | -2.3 % [-7.7, +0.9] | 0.3118 | 0.2943 | +0.00 | 0/20 | 5.25 -> 5.35 | 0.982 -> 0.975 | not demonstrated |
| ef_ctrl_x10 | 184 | 191 | +4.0 % [+1.1, +7.1] | 0.0017 | 0.2943 | +0.00 | 0/20 | 0.99 -> 1.01 | 0.808 -> 0.834 | not demonstrated |

## EF: fixed vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 662 | 667 | +0.4 % [-5.6, +3.1] | 0.9563 | 0.0319 | +0.00 | 0/20 | 5.25 -> 5.35 | 0.982 -> 0.978 | equivalent |
| ef_ctrl_x10 | 184 | 186 | +0.0 % [+0.0, +0.6] | 0.2949 | 0.0000 | +0.00 | 0/20 | 0.99 -> 1.00 | 0.808 -> 0.818 | equivalent |

## EF: energy vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 662 | 752 | +9.9 % [+0.0, +22.1] | 0.0017 | 1.0000 | +0.00 | 0/20 | 5.25 -> 5.24 | 0.982 -> 0.989 | not demonstrated |
| ef_ctrl_x10 | 184 | 261 | +39.5 % [+0.0, +46.8] | 0.0017 | 1.0000 | +0.00 | 0/20 | 0.99 -> 0.99 | 0.808 -> 0.871 | SDN wins |

## EX: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 104 | 100 | -4.2 % [-5.6, -3.2] | 0.0000 | 0.8937 | +0.00 | 0/20 | 1.46 -> 1.74 | 0.705 -> 0.714 | not demonstrated |
| ex_i100_x30 | 33 | 31 | -16.1 % [-31.4, -4.9] | 0.0036 | 0.9904 | -0.28 | 0/20 | 1.31 -> 1.90 | 0.604 -> 0.684 | SDN loses |
| ex_i50_x10 | 107 | 106 | -1.4 % [-3.1, -0.3] | 0.0040 | 0.8937 | -0.00 | 0/20 | 1.39 -> 1.65 | 0.695 -> 0.733 | not demonstrated |
| ex_i50_x30 | 36 | 36 | -1.2 % [-2.1, -0.1] | 0.0040 | 0.1517 | -0.04 | 0/20 | 1.12 -> 1.42 | 0.557 -> 0.626 | not demonstrated |

## EX: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 104 | 100 | -4.2 % [-5.6, -3.2] | 0.0000 | 0.8937 | +0.00 | 0/20 | 1.46 -> 1.74 | 0.705 -> 0.714 | not demonstrated |
| ex_i100_x30 | 33 | 45 | +22.8 % [-6.1, +35.6] | 0.2108 | 0.8937 | -0.04 | 0/20 | 1.31 -> 1.63 | 0.604 -> 0.751 | not demonstrated |
| ex_i50_x10 | 107 | 106 | -1.4 % [-3.1, -0.3] | 0.0095 | 0.8937 | -0.00 | 0/20 | 1.39 -> 1.65 | 0.695 -> 0.733 | not demonstrated |
| ex_i50_x30 | 36 | 44 | +0.1 % [-0.3, +1.7] | 0.3683 | 0.1392 | -0.02 | 0/20 | 1.12 -> 1.30 | 0.557 -> 0.673 | not demonstrated |

## EX: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 104 | 103 | -0.7 % [-2.3, -0.2] | 0.0008 | 0.0000 | +0.00 | 0/20 | 1.46 -> 1.58 | 0.705 -> 0.730 | equivalent |
| ex_i100_x30 | 33 | 45 | +15.3 % [-7.7, +39.3] | 0.2108 | 0.7510 | -0.04 | 0/20 | 1.31 -> 1.65 | 0.604 -> 0.750 | not demonstrated |
| ex_i50_x10 | 107 | 107 | -0.1 % [-0.6, +0.7] | 0.8408 | 0.0000 | +0.00 | 0/20 | 1.39 -> 1.50 | 0.695 -> 0.726 | equivalent |
| ex_i50_x30 | 36 | 36 | +0.4 % [-0.1, +1.0] | 0.1453 | 0.0000 | +0.00 | 0/20 | 1.12 -> 1.24 | 0.557 -> 0.611 | equivalent |

## EX: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 104 | 156 | +47.8 % [+0.0, +49.2] | 0.0007 | 1.0000 | +0.00 | 0/20 | 1.46 -> 1.47 | 0.705 -> 0.796 | SDN wins |
| ex_i100_x30 | 33 | 49 | +41.7 % [+0.2, +52.6] | 0.0007 | 1.0000 | +0.01 | 0/20 | 1.31 -> 1.32 | 0.604 -> 0.727 | SDN wins |
| ex_i50_x10 | 107 | 159 | +49.0 % [+0.0, +50.5] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.39 -> 1.41 | 0.695 -> 0.791 | SDN wins |
| ex_i50_x30 | 36 | 56 | +49.3 % [+0.0, +56.9] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.12 -> 1.12 | 0.557 -> 0.677 | SDN wins |

## AB: fixedno1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 181 | 178 | -4.0 % [-5.4, -2.9] | 0.0001 | 0.9048 | +0.00 | 0/20 | 1.02 -> 1.14 | 0.816 -> 0.823 | not demonstrated |
| ab_ea_i100_x30 | 65 | 62 | -6.6 % [-8.2, -5.6] | 0.0010 | 1.0000 | -0.00 | 0/20 | 0.73 -> 0.93 | 0.659 -> 0.699 | not demonstrated |
| ab_eb_rand25hi_x5 | 261 | 203 | -21.4 % [-34.4, -10.0] | 0.0014 | 1.0000 | -0.06 | 0/20 | 1.67 -> 1.91 | 0.894 -> 0.867 | SDN loses |
| ab_ec_r70_x10 | 139 | 138 | -2.4 % [-10.7, +1.0] | 0.0696 | 1.0000 | +0.00 | 0/20 | 1.42 -> 1.56 | 0.829 -> 0.844 | not demonstrated |

## AB: fixedno2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 181 | 180 | -0.3 % [-0.9, +0.0] | 0.1915 | 0.0000 | +0.00 | 0/20 | 1.02 -> 1.07 | 0.816 -> 0.826 | equivalent |
| ab_ea_i100_x30 | 65 | 64 | -3.1 % [-4.6, -1.6] | 0.0000 | 0.0055 | +0.00 | 0/20 | 0.73 -> 0.81 | 0.659 -> 0.691 | equivalent |
| ab_eb_rand25hi_x5 | 261 | 260 | -5.8 % [-13.0, +7.1] | 0.7768 | 0.4204 | +0.00 | 0/20 | 1.67 -> 1.73 | 0.894 -> 0.908 | not demonstrated |
| ab_ec_r70_x10 | 139 | 141 | +1.3 % [-3.2, +4.2] | 1.0000 | 0.0583 | -0.01 | 0/20 | 1.42 -> 1.56 | 0.829 -> 0.843 | not demonstrated |

## AB: fixedno3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 181 | 180 | -0.3 % [-0.9, +0.0] | 0.1915 | 0.0000 | +0.00 | 0/20 | 1.02 -> 1.07 | 0.816 -> 0.826 | equivalent |
| ab_ea_i100_x30 | 65 | 64 | -3.1 % [-4.6, -1.6] | 0.0000 | 0.0055 | +0.00 | 0/20 | 0.73 -> 0.81 | 0.659 -> 0.691 | equivalent |
| ab_eb_rand25hi_x5 | 261 | 253 | -5.8 % [-13.0, +3.0] | 0.5547 | 0.4927 | +0.00 | 0/20 | 1.67 -> 1.74 | 0.894 -> 0.908 | not demonstrated |
| ab_ec_r70_x10 | 139 | 140 | -0.0 % [-3.2, +4.2] | 0.8906 | 0.0637 | +0.00 | 0/20 | 1.42 -> 1.56 | 0.829 -> 0.843 | not demonstrated |

## AB: fixedno4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 181 | 180 | -0.2 % [-1.3, +0.1] | 0.4781 | 0.0000 | +0.00 | 0/20 | 1.02 -> 1.07 | 0.816 -> 0.826 | equivalent |
| ab_ea_i100_x30 | 65 | 64 | -2.7 % [-3.4, -1.4] | 0.0157 | 0.0009 | +0.00 | 0/20 | 0.73 -> 0.81 | 0.659 -> 0.694 | equivalent |
| ab_eb_rand25hi_x5 | 261 | 258 | -4.4 % [-13.4, +10.6] | 1.0000 | 0.2979 | +0.00 | 0/20 | 1.67 -> 1.74 | 0.894 -> 0.912 | not demonstrated |
| ab_ec_r70_x10 | 139 | 137 | +0.0 % [-3.9, +7.0] | 1.0000 | 0.1536 | +0.00 | 0/20 | 1.42 -> 1.50 | 0.829 -> 0.840 | not demonstrated |

## AB: fixedno5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 181 | 180 | -0.3 % [-0.9, +0.0] | 0.1915 | 0.0000 | +0.00 | 0/20 | 1.02 -> 1.07 | 0.816 -> 0.826 | equivalent |
| ab_ea_i100_x30 | 65 | 64 | -3.1 % [-4.6, -1.6] | 0.0000 | 0.0055 | +0.00 | 0/20 | 0.73 -> 0.81 | 0.659 -> 0.691 | equivalent |
| ab_eb_rand25hi_x5 | 261 | 253 | -5.8 % [-13.0, +3.0] | 0.5547 | 0.4927 | +0.00 | 0/20 | 1.67 -> 1.74 | 0.894 -> 0.908 | not demonstrated |
| ab_ec_r70_x10 | 139 | 140 | -0.0 % [-3.2, +4.2] | 0.8906 | 0.0637 | +0.00 | 0/20 | 1.42 -> 1.56 | 0.829 -> 0.843 | not demonstrated |

## AB: fixedno6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 181 | 180 | -0.3 % [-0.9, +0.0] | 0.1915 | 0.0000 | +0.00 | 0/20 | 1.02 -> 1.07 | 0.816 -> 0.826 | equivalent |
| ab_ea_i100_x30 | 65 | 64 | -3.1 % [-4.6, -1.6] | 0.0000 | 0.0055 | +0.00 | 0/20 | 0.73 -> 0.81 | 0.659 -> 0.691 | equivalent |
| ab_eb_rand25hi_x5 | 261 | 253 | -5.8 % [-13.0, +3.0] | 0.5547 | 0.4927 | +0.00 | 0/20 | 1.67 -> 1.74 | 0.894 -> 0.908 | not demonstrated |
| ab_ec_r70_x10 | 139 | 140 | -0.0 % [-3.2, +4.2] | 0.8906 | 0.0637 | +0.00 | 0/20 | 1.42 -> 1.56 | 0.829 -> 0.843 | not demonstrated |

## AB: dnhp1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 181 | 180 | -0.2 % [-1.3, +0.1] | 0.4781 | 0.0000 | +0.00 | 0/20 | 1.02 -> 1.07 | 0.816 -> 0.826 | equivalent |
| ab_ea_i100_x30 | 65 | 64 | -2.7 % [-3.4, -1.4] | 0.0157 | 0.0009 | +0.00 | 0/20 | 0.73 -> 0.81 | 0.659 -> 0.694 | equivalent |
| ab_eb_rand25hi_x5 | 261 | 264 | -4.4 % [-13.4, +12.5] | 1.0000 | 0.2729 | +0.00 | 0/20 | 1.67 -> 1.74 | 0.894 -> 0.912 | not demonstrated |
| ab_ec_r70_x10 | 139 | 137 | +0.0 % [-6.9, +7.2] | 1.0000 | 0.1429 | +0.00 | 0/20 | 1.42 -> 1.51 | 0.829 -> 0.843 | not demonstrated |

## AB: dnhp2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 181 | 179 | -3.9 % [-6.0, -2.5] | 0.0000 | 0.9048 | +0.00 | 0/20 | 1.02 -> 1.16 | 0.816 -> 0.821 | not demonstrated |
| ab_ea_i100_x30 | 65 | 61 | -6.7 % [-8.8, -5.2] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.73 -> 0.92 | 0.659 -> 0.699 | not demonstrated |
| ab_eb_rand25hi_x5 | 261 | 213 | -17.4 % [-30.6, -9.7] | 0.0002 | 1.0000 | -0.06 | 0/20 | 1.67 -> 1.89 | 0.894 -> 0.860 | SDN loses |
| ab_ec_r70_x10 | 139 | 135 | +0.4 % [-7.9, +3.5] | 0.6477 | 0.9048 | -0.01 | 0/20 | 1.42 -> 1.56 | 0.829 -> 0.845 | not demonstrated |

## AB: dnhp3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 181 | 179 | -4.3 % [-6.0, -3.1] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.02 -> 1.16 | 0.816 -> 0.821 | not demonstrated |
| ab_ea_i100_x30 | 65 | 61 | -7.0 % [-10.0, -5.9] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.73 -> 0.92 | 0.659 -> 0.699 | not demonstrated |
| ab_eb_rand25hi_x5 | 261 | 195 | -24.7 % [-30.6, -13.5] | 0.0002 | 1.0000 | -0.07 | 0/20 | 1.67 -> 1.89 | 0.894 -> 0.861 | SDN loses |
| ab_ec_r70_x10 | 139 | 135 | -6.3 % [-11.8, -0.8] | 0.0172 | 1.0000 | +0.00 | 0/20 | 1.42 -> 1.65 | 0.829 -> 0.832 | not demonstrated |

## AB: dnhp4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 181 | 178 | -4.4 % [-5.6, -3.3] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.02 -> 1.16 | 0.816 -> 0.823 | not demonstrated |
| ab_ea_i100_x30 | 65 | 61 | -6.9 % [-8.2, -6.1] | 0.0010 | 1.0000 | -0.00 | 0/20 | 0.73 -> 0.93 | 0.659 -> 0.706 | not demonstrated |
| ab_eb_rand25hi_x5 | 261 | 197 | -27.8 % [-34.4, -10.0] | 0.0010 | 1.0000 | -0.07 | 0/20 | 1.67 -> 1.91 | 0.894 -> 0.860 | SDN loses |
| ab_ec_r70_x10 | 139 | 130 | -12.8 % [-15.7, -5.7] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.42 -> 1.68 | 0.829 -> 0.809 | SDN loses |

## AB: dnhp5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 181 | 179 | -4.3 % [-6.0, -3.1] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.02 -> 1.16 | 0.816 -> 0.821 | not demonstrated |
| ab_ea_i100_x30 | 65 | 61 | -7.0 % [-10.0, -5.9] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.73 -> 0.92 | 0.659 -> 0.699 | not demonstrated |
| ab_eb_rand25hi_x5 | 261 | 195 | -24.7 % [-30.6, -13.5] | 0.0002 | 1.0000 | -0.07 | 0/20 | 1.67 -> 1.89 | 0.894 -> 0.861 | SDN loses |
| ab_ec_r70_x10 | 139 | 135 | -6.3 % [-11.8, -0.8] | 0.0172 | 1.0000 | +0.00 | 0/20 | 1.42 -> 1.65 | 0.829 -> 0.832 | not demonstrated |

## AB: dnhp6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 181 | 179 | -4.3 % [-6.0, -3.1] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.02 -> 1.16 | 0.816 -> 0.821 | not demonstrated |
| ab_ea_i100_x30 | 65 | 61 | -7.0 % [-10.0, -5.9] | 0.0000 | 1.0000 | +0.00 | 0/20 | 0.73 -> 0.92 | 0.659 -> 0.699 | not demonstrated |
| ab_eb_rand25hi_x5 | 261 | 195 | -24.7 % [-30.6, -13.5] | 0.0002 | 1.0000 | -0.07 | 0/20 | 1.67 -> 1.89 | 0.894 -> 0.861 | SDN loses |
| ab_ec_r70_x10 | 139 | 135 | -6.3 % [-11.8, -0.8] | 0.0172 | 1.0000 | +0.00 | 0/20 | 1.42 -> 1.65 | 0.829 -> 0.832 | not demonstrated |

## AB: energyraw vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 181 | 257 | +39.8 % [+0.0, +43.2] | 0.0010 | 1.0000 | +0.00 | 0/20 | 1.02 -> 1.01 | 0.816 -> 0.873 | SDN wins |
| ab_ea_i100_x30 | 65 | 96 | +46.3 % [+0.0, +50.7] | 0.0010 | 1.0000 | +0.00 | 0/20 | 0.73 -> 0.73 | 0.659 -> 0.758 | SDN wins |
| ab_eb_rand25hi_x5 | 261 | 334 | +23.3 % [+10.8, +35.2] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.67 -> 1.70 | 0.894 -> 0.921 | SDN wins |
| ab_ec_r70_x10 | 139 | 184 | +30.3 % [+20.6, +36.3] | 0.0000 | 1.0000 | +0.00 | 0/20 | 1.42 -> 1.44 | 0.829 -> 0.873 | SDN wins |

