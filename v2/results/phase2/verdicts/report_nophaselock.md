# Phase 2 energy: arm vs base (parameters `nophaselock`)

Lifetime to the first client battery; seed-paired; Holm within group and arm. Rule: docs/PHASE2_PLAN.md.

## EA: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 187 | 179 | -4.8 % [-6.0, -2.3] | 0.0005 | 1.0000 | +0.00 | 0/20 | 12.14 -> 13.69 | 0.896 -> 0.873 | not demonstrated |
| ea_i100_x5 | 49 | 48 | -2.3 % [-2.6, -1.9] | 0.0001 | 0.0000 | +0.00 | 0/20 | 6.80 -> 7.83 | 0.733 -> 0.751 | equivalent |
| ea_i100_x10 | 25 | 25 | -2.7 % [-3.2, -1.9] | 0.0001 | 0.0536 | +0.00 | 20/20 | 6.24 -> 7.34 | 0.695 -> 0.740 | not demonstrated (saturated) |
| ea_i100_x20 | 12 | 12 | -4.0 % [-4.8, -2.9] | 0.0000 | 0.1087 | +0.00 | 20/20 | 6.21 -> 7.45 | 0.671 -> 0.724 | not demonstrated (saturated) |
| ea_i100_x30 | 8 | 7 | -7.2 % [-8.4, -6.7] | 0.0000 | 1.0000 | +0.00 | 20/20 | 6.47 -> 7.97 | 0.670 -> 0.726 | not demonstrated (saturated) |
| ea_i75_x1 | 187 | 181 | -3.7 % [-6.8, -2.6] | 0.0001 | 1.0000 | +0.00 | 0/20 | 12.13 -> 13.59 | 0.896 -> 0.875 | not demonstrated |
| ea_i75_x5 | 49 | 49 | -0.8 % [-1.7, -0.2] | 0.1074 | 0.0000 | +0.00 | 0/20 | 6.74 -> 7.71 | 0.728 -> 0.757 | equivalent |
| ea_i75_x10 | 25 | 25 | -1.5 % [-1.9, -0.8] | 0.0002 | 0.0042 | +0.00 | 20/20 | 6.13 -> 6.70 | 0.694 -> 0.741 | equivalent (saturated) |
| ea_i75_x20 | 13 | 12 | -2.4 % [-3.2, -2.0] | 0.0000 | 0.0483 | +0.00 | 20/20 | 5.98 -> 7.09 | 0.665 -> 0.724 | equivalent (saturated) |
| ea_i75_x30 | 8 | 8 | -2.7 % [-3.5, -2.5] | 0.0000 | 0.5222 | +0.00 | 20/20 | 6.13 -> 7.27 | 0.659 -> 0.719 | not demonstrated (saturated) |
| ea_i50_x1 | 188 | 181 | -2.8 % [-4.4, -1.6] | 0.0003 | 0.2433 | +0.00 | 0/20 | 12.10 -> 13.53 | 0.894 -> 0.876 | not demonstrated |
| ea_i50_x5 | 49 | 49 | -0.7 % [-1.3, +0.0] | 0.1183 | 0.0042 | +0.00 | 0/20 | 6.71 -> 7.69 | 0.728 -> 0.743 | equivalent |
| ea_i50_x10 | 25 | 25 | +0.2 % [-0.7, +0.6] | 1.0000 | 0.0042 | +0.00 | 20/20 | 6.07 -> 7.01 | 0.690 -> 0.739 | equivalent (saturated) |
| ea_i50_x20 | 13 | 13 | -0.0 % [-0.5, +0.4] | 1.0000 | 0.0014 | +0.00 | 20/20 | 5.88 -> 6.84 | 0.663 -> 0.729 | equivalent (saturated) |
| ea_i50_x30 | 8 | 8 | +0.1 % [-0.6, +0.7] | 1.0000 | 0.0122 | +0.00 | 20/20 | 5.94 -> 6.90 | 0.655 -> 0.713 | equivalent (saturated) |

## EA: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 187 | 179 | -4.8 % [-6.0, -2.3] | 0.0005 | 1.0000 | +0.00 | 0/20 | 12.14 -> 13.69 | 0.896 -> 0.873 | not demonstrated |
| ea_i100_x5 | 49 | 48 | -2.3 % [-2.6, -1.9] | 0.0001 | 0.0000 | +0.00 | 0/20 | 6.80 -> 7.83 | 0.733 -> 0.751 | equivalent |
| ea_i100_x10 | 25 | 25 | -2.7 % [-3.2, -1.9] | 0.0001 | 0.0536 | +0.00 | 20/20 | 6.24 -> 7.34 | 0.695 -> 0.740 | not demonstrated (saturated) |
| ea_i100_x20 | 12 | 12 | -4.0 % [-4.9, -2.9] | 0.0000 | 0.1211 | +0.00 | 20/20 | 6.21 -> 7.44 | 0.671 -> 0.724 | not demonstrated (saturated) |
| ea_i100_x30 | 8 | 7 | -7.2 % [-8.4, -6.7] | 0.0000 | 1.0000 | +0.00 | 20/20 | 6.47 -> 7.97 | 0.670 -> 0.726 | not demonstrated (saturated) |
| ea_i75_x1 | 187 | 181 | -3.7 % [-5.2, -2.6] | 0.0001 | 1.0000 | +0.00 | 0/20 | 12.13 -> 13.59 | 0.896 -> 0.875 | not demonstrated |
| ea_i75_x5 | 49 | 49 | -0.8 % [-1.7, -0.2] | 0.1074 | 0.0000 | +0.00 | 0/20 | 6.74 -> 7.71 | 0.728 -> 0.757 | equivalent |
| ea_i75_x10 | 25 | 25 | -1.5 % [-1.9, -0.8] | 0.0002 | 0.0042 | +0.00 | 20/20 | 6.13 -> 6.70 | 0.694 -> 0.741 | equivalent (saturated) |
| ea_i75_x20 | 13 | 12 | -2.4 % [-3.2, -2.0] | 0.0000 | 0.0483 | +0.00 | 20/20 | 5.98 -> 7.09 | 0.665 -> 0.724 | equivalent (saturated) |
| ea_i75_x30 | 8 | 8 | -2.7 % [-3.5, -2.5] | 0.0000 | 0.5222 | +0.00 | 20/20 | 6.13 -> 7.27 | 0.659 -> 0.719 | not demonstrated (saturated) |
| ea_i50_x1 | 188 | 181 | -2.8 % [-4.0, -1.6] | 0.0003 | 0.0983 | +0.00 | 0/20 | 12.10 -> 13.53 | 0.894 -> 0.876 | not demonstrated |
| ea_i50_x5 | 49 | 49 | -0.7 % [-1.4, +0.0] | 0.1074 | 0.0042 | +0.00 | 0/20 | 6.71 -> 7.70 | 0.728 -> 0.743 | equivalent |
| ea_i50_x10 | 25 | 25 | +0.2 % [-0.7, +0.6] | 1.0000 | 0.0042 | +0.00 | 20/20 | 6.07 -> 7.01 | 0.690 -> 0.739 | equivalent (saturated) |
| ea_i50_x20 | 13 | 13 | -0.0 % [-0.5, +0.4] | 1.0000 | 0.0014 | +0.00 | 20/20 | 5.88 -> 6.84 | 0.663 -> 0.729 | equivalent (saturated) |
| ea_i50_x30 | 8 | 8 | +0.1 % [-0.6, +0.7] | 1.0000 | 0.0122 | +0.00 | 20/20 | 5.94 -> 6.90 | 0.655 -> 0.713 | equivalent (saturated) |

## EA: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 187 | 185 | -3.1 % [-4.2, -0.8] | 0.0152 | 0.0027 | +0.00 | 0/20 | 12.14 -> 13.15 | 0.896 -> 0.892 | equivalent |
| ea_i100_x5 | 49 | 49 | -1.0 % [-1.3, -0.3] | 0.0053 | 0.0000 | +0.00 | 0/20 | 6.80 -> 7.32 | 0.733 -> 0.760 | equivalent |
| ea_i100_x10 | 25 | 25 | -1.1 % [-1.7, -0.2] | 0.0032 | 0.0000 | +0.00 | 20/20 | 6.24 -> 6.64 | 0.695 -> 0.727 | equivalent (saturated) |
| ea_i100_x20 | 12 | 12 | -1.6 % [-2.0, -0.7] | 0.0010 | 0.0000 | +0.00 | 20/20 | 6.21 -> 6.79 | 0.671 -> 0.705 | equivalent (saturated) |
| ea_i100_x30 | 8 | 8 | -4.0 % [-4.3, -3.2] | 0.0001 | 0.0027 | +0.00 | 20/20 | 6.47 -> 7.19 | 0.670 -> 0.706 | equivalent (saturated) |
| ea_i75_x1 | 187 | 185 | -0.9 % [-2.6, -0.4] | 0.0256 | 0.0001 | +0.00 | 0/20 | 12.13 -> 13.18 | 0.896 -> 0.894 | equivalent |
| ea_i75_x5 | 49 | 49 | -0.3 % [-0.7, +0.2] | 0.6915 | 0.0000 | +0.00 | 0/20 | 6.74 -> 7.31 | 0.728 -> 0.760 | equivalent |
| ea_i75_x10 | 25 | 25 | -0.5 % [-1.3, -0.2] | 0.0025 | 0.0000 | +0.00 | 20/20 | 6.13 -> 6.65 | 0.694 -> 0.731 | equivalent (saturated) |
| ea_i75_x20 | 13 | 12 | -0.8 % [-1.4, -0.4] | 0.0007 | 0.0000 | +0.00 | 20/20 | 5.98 -> 6.47 | 0.665 -> 0.704 | equivalent (saturated) |
| ea_i75_x30 | 8 | 8 | -1.9 % [-2.2, -1.1] | 0.0154 | 0.0010 | +0.00 | 20/20 | 6.13 -> 6.67 | 0.659 -> 0.699 | equivalent (saturated) |
| ea_i50_x1 | 188 | 186 | -0.3 % [-1.8, +0.3] | 0.4559 | 0.0000 | +0.00 | 0/20 | 12.10 -> 13.12 | 0.894 -> 0.895 | equivalent |
| ea_i50_x5 | 49 | 49 | -0.1 % [-0.4, +0.4] | 1.0000 | 0.0000 | +0.00 | 0/20 | 6.71 -> 7.23 | 0.728 -> 0.759 | equivalent |
| ea_i50_x10 | 25 | 25 | +0.5 % [+0.2, +0.6] | 0.0681 | 0.0000 | +0.00 | 20/20 | 6.07 -> 6.51 | 0.690 -> 0.726 | equivalent (saturated) |
| ea_i50_x20 | 13 | 13 | +0.0 % [-0.1, +0.2] | 1.0000 | 0.0000 | +0.00 | 20/20 | 5.88 -> 6.22 | 0.663 -> 0.697 | equivalent (saturated) |
| ea_i50_x30 | 8 | 8 | +0.4 % [+0.1, +0.8] | 0.0567 | 0.0000 | +0.00 | 20/20 | 5.94 -> 6.37 | 0.655 -> 0.698 | equivalent (saturated) |

## EA: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ea_i100_x1 | 187 | 210 | +10.9 % [+7.9, +11.6] | 0.0007 | 1.0000 | +0.00 | 0/20 | 12.14 -> 12.64 | 0.896 -> 0.903 | SDN wins |
| ea_i100_x5 | 49 | 67 | +36.1 % [+33.6, +37.8] | 0.0002 | 1.0000 | +0.00 | 0/20 | 6.80 -> 6.89 | 0.733 -> 0.791 | SDN wins |
| ea_i100_x10 | 25 | 36 | +38.6 % [+0.0, +41.1] | 0.0029 | 1.0000 | +0.00 | 20/20 | 6.24 -> 6.26 | 0.695 -> 0.760 | SDN wins (saturated) |
| ea_i100_x20 | 12 | 17 | +41.6 % [+39.4, +42.5] | 0.0007 | 1.0000 | +0.00 | 20/20 | 6.21 -> 6.24 | 0.671 -> 0.739 | SDN wins (saturated) |
| ea_i100_x30 | 8 | 11 | +36.7 % [+0.0, +38.0] | 0.0029 | 1.0000 | +0.00 | 20/20 | 6.47 -> 6.52 | 0.670 -> 0.731 | SDN wins (saturated) |
| ea_i75_x1 | 187 | 209 | +9.8 % [+7.8, +11.7] | 0.0007 | 1.0000 | +0.00 | 0/20 | 12.13 -> 12.50 | 0.896 -> 0.902 | not demonstrated |
| ea_i75_x5 | 49 | 67 | +36.1 % [+35.2, +38.1] | 0.0002 | 1.0000 | +0.00 | 0/20 | 6.74 -> 6.83 | 0.728 -> 0.788 | SDN wins |
| ea_i75_x10 | 25 | 36 | +38.5 % [+0.0, +40.8] | 0.0029 | 1.0000 | +0.00 | 20/20 | 6.13 -> 6.17 | 0.694 -> 0.756 | SDN wins (saturated) |
| ea_i75_x20 | 13 | 18 | +40.2 % [+39.0, +41.3] | 0.0007 | 1.0000 | +0.00 | 20/20 | 5.98 -> 6.04 | 0.665 -> 0.732 | SDN wins (saturated) |
| ea_i75_x30 | 8 | 11 | +38.2 % [+0.0, +39.5] | 0.0029 | 1.0000 | +0.00 | 20/20 | 6.13 -> 6.18 | 0.659 -> 0.723 | SDN wins (saturated) |
| ea_i50_x1 | 188 | 209 | +10.6 % [+9.5, +12.6] | 0.0007 | 1.0000 | +0.00 | 0/20 | 12.10 -> 12.50 | 0.894 -> 0.900 | SDN wins |
| ea_i50_x5 | 49 | 68 | +37.4 % [+35.3, +38.0] | 0.0002 | 1.0000 | +0.00 | 0/20 | 6.71 -> 6.80 | 0.728 -> 0.789 | SDN wins |
| ea_i50_x10 | 25 | 36 | +41.2 % [+0.0, +43.0] | 0.0029 | 1.0000 | +0.00 | 20/20 | 6.07 -> 6.10 | 0.690 -> 0.756 | SDN wins (saturated) |
| ea_i50_x20 | 13 | 18 | +43.1 % [+41.9, +44.7] | 0.0007 | 1.0000 | +0.00 | 20/20 | 5.88 -> 5.91 | 0.663 -> 0.734 | SDN wins (saturated) |
| ea_i50_x30 | 8 | 12 | +41.0 % [+0.0, +42.6] | 0.0029 | 1.0000 | +0.00 | 20/20 | 5.94 -> 5.97 | 0.655 -> 0.722 | SDN wins (saturated) |

## EB: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 66 | 71 | +0.9 % [-0.3, +15.0] | 0.3546 | 1.0000 | -0.04 | 0/20 | 12.52 -> 13.52 | 0.729 -> 0.764 | not demonstrated |
| eb_grid25_x5 | 27 | 32 | +4.1 % [+0.8, +12.6] | 0.0756 | 1.0000 | -0.03 | 20/20 | 10.75 -> 11.52 | 0.672 -> 0.717 | not demonstrated (saturated) |
| eb_grid25_x10 | 14 | 15 | +2.9 % [-6.7, +10.7] | 0.8846 | 1.0000 | -0.21 | 20/20 | 10.88 -> 11.80 | 0.672 -> 0.717 | not demonstrated (saturated) |
| eb_rand25lo_x2 | 132 | 92 | -21.9 % [-32.6, -14.1] | 0.0240 | 1.0000 | -0.11 | 0/20 | 8.75 -> 10.19 | 0.886 -> 0.828 | SDN loses |
| eb_rand25lo_x5 | 64 | 38 | -25.3 % [-41.6, -20.8] | 0.0112 | 1.0000 | -0.05 | 7/20 | 6.84 -> 8.11 | 0.826 -> 0.725 | SDN loses (saturated) |
| eb_rand25lo_x10 | 33 | 25 | -12.8 % [-25.0, +0.4] | 0.1504 | 1.0000 | -0.04 | 20/20 | 6.42 -> 7.39 | 0.796 -> 0.764 | not demonstrated (saturated) |
| eb_rand25hi_x2 | 102 | 88 | -4.2 % [-24.4, +4.0] | 0.4341 | 1.0000 | -0.08 | 0/20 | 9.66 -> 10.53 | 0.828 -> 0.825 | not demonstrated |
| eb_rand25hi_x5 | 43 | 34 | -16.2 % [-26.7, -9.7] | 0.0284 | 1.0000 | -0.07 | 17/20 | 7.80 -> 8.82 | 0.754 -> 0.742 | SDN loses (saturated) |
| eb_rand25hi_x10 | 24 | 17 | -21.6 % [-30.1, -18.0] | 0.0002 | 1.0000 | -0.05 | 20/20 | 7.59 -> 8.90 | 0.761 -> 0.693 | SDN loses (saturated) |
| eb_rand50hi_x2 | 45 | 44 | +0.2 % [-11.6, +5.2] | 0.8846 | 1.0000 | -0.14 | 4/20 | 12.77 -> 13.82 | 0.655 -> 0.671 | not demonstrated |
| eb_rand50hi_x5 | 18 | 17 | -9.9 % [-19.0, +0.0] | 0.1600 | 1.0000 | -0.10 | 20/20 | 11.61 -> 12.44 | 0.595 -> 0.591 | not demonstrated (saturated) |
| eb_rand50hi_x10 | 8 | 8 | -0.2 % [-6.5, +0.0] | 0.1764 | 1.0000 | -0.16 | 20/20 | 13.64 -> 14.49 | 0.616 -> 0.627 | not demonstrated (saturated) |

## EB: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 66 | 71 | +0.9 % [-0.3, +15.0] | 0.3546 | 1.0000 | -0.04 | 0/20 | 12.52 -> 13.52 | 0.729 -> 0.764 | not demonstrated |
| eb_grid25_x5 | 27 | 32 | +4.1 % [+0.8, +12.6] | 0.0756 | 1.0000 | -0.03 | 20/20 | 10.75 -> 11.52 | 0.672 -> 0.717 | not demonstrated (saturated) |
| eb_grid25_x10 | 14 | 15 | +2.9 % [-6.7, +10.7] | 0.8846 | 1.0000 | -0.21 | 20/20 | 10.88 -> 11.80 | 0.672 -> 0.717 | not demonstrated (saturated) |
| eb_rand25lo_x2 | 132 | 92 | -21.9 % [-32.6, -14.1] | 0.0240 | 1.0000 | -0.11 | 0/20 | 8.75 -> 10.19 | 0.886 -> 0.828 | SDN loses |
| eb_rand25lo_x5 | 64 | 38 | -25.3 % [-41.6, -20.8] | 0.0112 | 1.0000 | -0.05 | 7/20 | 6.84 -> 8.11 | 0.826 -> 0.725 | SDN loses (saturated) |
| eb_rand25lo_x10 | 33 | 25 | -12.8 % [-25.0, +0.4] | 0.1289 | 1.0000 | -0.04 | 20/20 | 6.42 -> 7.39 | 0.796 -> 0.764 | not demonstrated (saturated) |
| eb_rand25hi_x2 | 102 | 88 | -4.2 % [-24.4, +4.0] | 0.4341 | 1.0000 | -0.08 | 0/20 | 9.66 -> 10.53 | 0.828 -> 0.825 | not demonstrated |
| eb_rand25hi_x5 | 43 | 34 | -16.2 % [-26.7, -9.7] | 0.0284 | 1.0000 | -0.07 | 17/20 | 7.80 -> 8.82 | 0.754 -> 0.742 | SDN loses (saturated) |
| eb_rand25hi_x10 | 24 | 17 | -21.6 % [-30.1, -18.0] | 0.0002 | 1.0000 | -0.05 | 20/20 | 7.59 -> 8.90 | 0.761 -> 0.693 | SDN loses (saturated) |
| eb_rand50hi_x2 | 45 | 44 | +0.2 % [-11.6, +5.2] | 0.8846 | 1.0000 | -0.14 | 4/20 | 12.77 -> 13.82 | 0.655 -> 0.671 | not demonstrated |
| eb_rand50hi_x5 | 18 | 17 | -9.9 % [-19.0, +0.0] | 0.1334 | 1.0000 | -0.10 | 20/20 | 11.61 -> 12.44 | 0.595 -> 0.591 | not demonstrated (saturated) |
| eb_rand50hi_x10 | 8 | 7 | -0.8 % [-13.7, +0.0] | 0.0940 | 1.0000 | -0.13 | 20/20 | 13.64 -> 14.49 | 0.616 -> 0.623 | not demonstrated (saturated) |

## EB: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 66 | 78 | +17.5 % [+1.8, +23.0] | 0.0003 | 1.0000 | +0.00 | 0/20 | 12.52 -> 12.97 | 0.729 -> 0.782 | SDN wins |
| eb_grid25_x5 | 27 | 32 | +16.4 % [+5.0, +28.0] | 0.0002 | 1.0000 | +0.00 | 20/20 | 10.75 -> 10.89 | 0.672 -> 0.718 | SDN wins (saturated) |
| eb_grid25_x10 | 14 | 16 | +10.8 % [+4.1, +18.2] | 0.0011 | 1.0000 | +0.00 | 20/20 | 10.88 -> 10.95 | 0.672 -> 0.713 | SDN wins (saturated) |
| eb_rand25lo_x2 | 132 | 136 | +0.0 % [-0.1, +2.7] | 1.0000 | 0.0531 | +0.00 | 0/20 | 8.75 -> 8.82 | 0.886 -> 0.891 | not demonstrated |
| eb_rand25lo_x5 | 64 | 66 | +0.0 % [+0.0, +3.0] | 1.0000 | 1.0000 | +0.00 | 7/20 | 6.84 -> 6.84 | 0.826 -> 0.836 | not demonstrated (saturated) |
| eb_rand25lo_x10 | 33 | 31 | +0.0 % [-0.6, +0.7] | 1.0000 | 0.2847 | +0.00 | 20/20 | 6.42 -> 6.56 | 0.796 -> 0.800 | not demonstrated (saturated) |
| eb_rand25hi_x2 | 102 | 95 | +3.2 % [-3.7, +9.0] | 1.0000 | 1.0000 | -0.08 | 0/20 | 9.66 -> 10.27 | 0.828 -> 0.840 | not demonstrated |
| eb_rand25hi_x5 | 43 | 46 | -0.7 % [-11.7, +13.6] | 1.0000 | 1.0000 | +0.00 | 17/20 | 7.80 -> 8.02 | 0.754 -> 0.797 | not demonstrated (saturated) |
| eb_rand25hi_x10 | 24 | 22 | -0.1 % [-5.8, +5.2] | 1.0000 | 0.9728 | +0.00 | 20/20 | 7.59 -> 7.83 | 0.761 -> 0.777 | not demonstrated (saturated) |
| eb_rand50hi_x2 | 45 | 49 | +6.0 % [+0.2, +12.3] | 0.3612 | 1.0000 | -0.03 | 4/20 | 12.77 -> 13.05 | 0.655 -> 0.686 | not demonstrated |
| eb_rand50hi_x5 | 18 | 19 | +1.2 % [-0.8, +18.3] | 0.9081 | 1.0000 | -0.01 | 20/20 | 11.61 -> 11.63 | 0.595 -> 0.604 | not demonstrated (saturated) |
| eb_rand50hi_x10 | 8 | 8 | +0.0 % [+0.0, +1.4] | 0.6250 | 0.3991 | +0.00 | 20/20 | 13.64 -> 13.71 | 0.616 -> 0.622 | not demonstrated (saturated) |

## EB: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb_grid25_x2 | 66 | 82 | +26.7 % [+15.3, +40.6] | 0.0000 | 1.0000 | +0.00 | 0/20 | 12.52 -> 13.66 | 0.729 -> 0.795 | SDN wins |
| eb_grid25_x5 | 27 | 36 | +30.0 % [+21.1, +44.3] | 0.0000 | 1.0000 | -0.02 | 20/20 | 10.75 -> 11.54 | 0.672 -> 0.753 | SDN wins (saturated) |
| eb_grid25_x10 | 14 | 18 | +26.8 % [+17.6, +33.3] | 0.0000 | 1.0000 | -0.09 | 20/20 | 10.88 -> 11.86 | 0.672 -> 0.751 | SDN wins (saturated) |
| eb_rand25lo_x2 | 132 | 143 | +10.1 % [+0.0, +23.1] | 0.0007 | 1.0000 | +0.00 | 0/20 | 8.75 -> 8.83 | 0.886 -> 0.897 | SDN wins |
| eb_rand25lo_x5 | 64 | 66 | +10.8 % [+0.0, +24.6] | 0.0020 | 1.0000 | +0.00 | 7/20 | 6.84 -> 6.85 | 0.826 -> 0.828 | SDN wins (saturated) |
| eb_rand25lo_x10 | 33 | 34 | +1.4 % [+0.0, +35.2] | 0.0020 | 1.0000 | +0.00 | 20/20 | 6.42 -> 6.50 | 0.796 -> 0.796 | not demonstrated (saturated) |
| eb_rand25hi_x2 | 102 | 124 | +29.0 % [+19.5, +35.4] | 0.0000 | 1.0000 | +0.00 | 0/20 | 9.66 -> 10.11 | 0.828 -> 0.875 | SDN wins |
| eb_rand25hi_x5 | 43 | 60 | +35.3 % [+8.4, +46.1] | 0.0002 | 1.0000 | +0.00 | 17/20 | 7.80 -> 7.98 | 0.754 -> 0.813 | SDN wins (saturated) |
| eb_rand25hi_x10 | 24 | 29 | +24.7 % [+9.3, +36.9] | 0.0001 | 1.0000 | +0.00 | 20/20 | 7.59 -> 7.71 | 0.761 -> 0.801 | SDN wins (saturated) |
| eb_rand50hi_x2 | 45 | 61 | +32.0 % [+18.1, +39.2] | 0.0000 | 1.0000 | -0.00 | 4/20 | 12.77 -> 13.45 | 0.655 -> 0.718 | SDN wins |
| eb_rand50hi_x5 | 18 | 25 | +26.2 % [+16.2, +47.2] | 0.0000 | 1.0000 | -0.01 | 20/20 | 11.61 -> 12.11 | 0.595 -> 0.664 | SDN wins (saturated) |
| eb_rand50hi_x10 | 8 | 10 | +23.1 % [+12.9, +35.2] | 0.0001 | 1.0000 | -0.27 | 20/20 | 13.64 -> 15.08 | 0.616 -> 0.676 | SDN wins (saturated) |

## EB2: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 38 | 37 | +0.0 % [-11.6, +8.6] | 1.0000 | 1.0000 | -0.19 | 4/20 | 15.14 -> 16.40 | 0.615 -> 0.611 | not demonstrated |
| eb2_rand50sp_x5 | 15 | 14 | -1.9 % [-18.6, +0.0] | 0.3546 | 1.0000 | -0.06 | 20/20 | 14.23 -> 15.80 | 0.559 -> 0.550 | not demonstrated (saturated) |
| eb2_rand50sp_x10 | 6 | 6 | -0.2 % [-6.6, +0.0] | 0.2476 | 1.0000 | -0.25 | 20/20 | 17.71 -> 20.05 | 0.567 -> 0.556 | not demonstrated (saturated) |
| eb2_rand50dn_x2 | 66 | 63 | -3.8 % [-13.2, +4.5] | 0.6485 | 1.0000 | -0.10 | 0/20 | 10.98 -> 12.34 | 0.772 -> 0.770 | not demonstrated |
| eb2_rand50dn_x5 | 30 | 28 | -3.2 % [-14.3, +3.4] | 1.0000 | 1.0000 | -0.09 | 20/20 | 9.42 -> 10.61 | 0.697 -> 0.710 | not demonstrated (saturated) |
| eb2_rand50dn_x10 | 15 | 12 | -10.2 % [-17.0, +0.0] | 0.2844 | 1.0000 | -0.15 | 20/20 | 10.08 -> 11.67 | 0.726 -> 0.728 | not demonstrated (saturated) |

## EB2: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 38 | 37 | +0.0 % [-11.6, +8.6] | 1.0000 | 0.9752 | -0.19 | 4/20 | 15.14 -> 16.40 | 0.615 -> 0.611 | not demonstrated |
| eb2_rand50sp_x5 | 15 | 14 | -1.9 % [-18.6, +0.0] | 0.3546 | 1.0000 | -0.06 | 20/20 | 14.23 -> 15.80 | 0.559 -> 0.550 | not demonstrated (saturated) |
| eb2_rand50sp_x10 | 6 | 6 | -0.2 % [-6.6, +0.0] | 0.3413 | 0.9752 | -0.56 | 20/20 | 17.71 -> 20.05 | 0.567 -> 0.578 | not demonstrated (saturated) |
| eb2_rand50dn_x2 | 66 | 63 | -3.8 % [-13.2, +4.5] | 0.6485 | 1.0000 | -0.10 | 0/20 | 10.98 -> 12.34 | 0.772 -> 0.770 | not demonstrated |
| eb2_rand50dn_x5 | 30 | 28 | -3.2 % [-14.3, +3.4] | 1.0000 | 1.0000 | -0.09 | 20/20 | 9.42 -> 10.61 | 0.697 -> 0.710 | not demonstrated (saturated) |
| eb2_rand50dn_x10 | 15 | 12 | -10.2 % [-17.0, +0.0] | 0.3413 | 1.0000 | -0.15 | 20/20 | 10.08 -> 11.67 | 0.726 -> 0.728 | not demonstrated (saturated) |

## EB2: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 38 | 43 | +3.4 % [+0.0, +16.1] | 0.0073 | 1.0000 | +0.00 | 4/20 | 15.14 -> 15.23 | 0.615 -> 0.659 | not demonstrated |
| eb2_rand50sp_x5 | 15 | 16 | +0.0 % [-0.3, +3.3] | 0.5245 | 0.2227 | +0.00 | 20/20 | 14.23 -> 14.28 | 0.559 -> 0.595 | not demonstrated (saturated) |
| eb2_rand50sp_x10 | 6 | 6 | +0.0 % [+0.0, +1.5] | 0.1611 | 0.0297 | +0.00 | 20/20 | 17.71 -> 17.52 | 0.567 -> 0.562 | equivalent (saturated) |
| eb2_rand50dn_x2 | 66 | 76 | +9.6 % [+2.9, +16.5] | 0.0292 | 1.0000 | +0.00 | 0/20 | 10.98 -> 11.30 | 0.772 -> 0.807 | not demonstrated |
| eb2_rand50dn_x5 | 30 | 31 | +8.0 % [+0.3, +14.5] | 0.0167 | 1.0000 | -0.00 | 20/20 | 9.42 -> 9.46 | 0.697 -> 0.738 | not demonstrated (saturated) |
| eb2_rand50dn_x10 | 15 | 15 | +0.1 % [+0.0, +6.5] | 0.1611 | 1.0000 | +0.00 | 20/20 | 10.08 -> 10.13 | 0.726 -> 0.737 | not demonstrated (saturated) |

## EB2: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| eb2_rand50sp_x2 | 38 | 51 | +34.1 % [+20.2, +50.8] | 0.0000 | 1.0000 | -0.03 | 4/20 | 15.14 -> 15.99 | 0.615 -> 0.678 | SDN wins |
| eb2_rand50sp_x5 | 15 | 21 | +30.2 % [+10.1, +42.6] | 0.0000 | 1.0000 | -0.01 | 20/20 | 14.23 -> 14.62 | 0.559 -> 0.637 | SDN wins (saturated) |
| eb2_rand50sp_x10 | 6 | 7 | +8.7 % [+0.3, +14.3] | 0.0027 | 1.0000 | -0.16 | 20/20 | 17.71 -> 18.40 | 0.567 -> 0.616 | not demonstrated (saturated) |
| eb2_rand50dn_x2 | 66 | 89 | +27.4 % [+17.8, +38.6] | 0.0000 | 1.0000 | +0.00 | 0/20 | 10.98 -> 11.28 | 0.772 -> 0.821 | SDN wins |
| eb2_rand50dn_x5 | 30 | 37 | +29.9 % [+22.1, +55.3] | 0.0000 | 1.0000 | +0.00 | 20/20 | 9.42 -> 9.70 | 0.697 -> 0.750 | SDN wins (saturated) |
| eb2_rand50dn_x10 | 15 | 17 | +14.6 % [+5.9, +31.4] | 0.0000 | 1.0000 | -0.01 | 20/20 | 10.08 -> 10.61 | 0.726 -> 0.750 | SDN wins (saturated) |

## EC: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 45 | 44 | -3.1 % [-4.2, -2.1] | 0.0060 | 0.1946 | +0.00 | 0/20 | 7.48 -> 8.69 | 0.736 -> 0.767 | not demonstrated |
| ec_r90_x10 | 23 | 22 | -2.9 % [-3.5, -2.2] | 0.0001 | 0.3682 | +0.00 | 20/20 | 6.91 -> 7.94 | 0.697 -> 0.726 | not demonstrated (saturated) |
| ec_r70_x5 | 37 | 36 | -4.1 % [-5.3, -1.2] | 0.1274 | 0.4091 | +0.00 | 0/20 | 9.41 -> 11.12 | 0.755 -> 0.776 | not demonstrated |
| ec_r70_x10 | 19 | 19 | -3.6 % [-8.3, +3.4] | 0.2943 | 0.4091 | +0.00 | 20/20 | 8.94 -> 10.78 | 0.733 -> 0.765 | not demonstrated (saturated) |

## EC: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 45 | 44 | -2.8 % [-3.9, -1.5] | 0.0070 | 0.0385 | +0.00 | 0/20 | 7.48 -> 8.68 | 0.736 -> 0.767 | equivalent |
| ec_r90_x10 | 23 | 22 | -2.9 % [-3.5, -2.0] | 0.0001 | 0.3682 | +0.00 | 20/20 | 6.91 -> 7.94 | 0.697 -> 0.726 | not demonstrated (saturated) |
| ec_r70_x5 | 37 | 36 | -4.1 % [-5.3, -1.2] | 0.1274 | 0.4091 | +0.00 | 0/20 | 9.41 -> 11.12 | 0.755 -> 0.776 | not demonstrated |
| ec_r70_x10 | 19 | 19 | -3.6 % [-8.3, +3.4] | 0.2943 | 0.4091 | +0.00 | 20/20 | 8.94 -> 10.78 | 0.733 -> 0.765 | not demonstrated (saturated) |

## EC: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 45 | 44 | -0.9 % [-1.5, +0.2] | 0.3497 | 0.0013 | +0.00 | 0/20 | 7.48 -> 8.07 | 0.736 -> 0.765 | equivalent |
| ec_r90_x10 | 23 | 22 | -0.9 % [-2.1, -0.2] | 0.3497 | 0.0000 | +0.00 | 20/20 | 6.91 -> 7.50 | 0.697 -> 0.729 | equivalent (saturated) |
| ec_r70_x5 | 37 | 36 | +0.0 % [-2.4, +1.6] | 1.0000 | 0.0094 | +0.00 | 0/20 | 9.41 -> 10.26 | 0.755 -> 0.782 | equivalent |
| ec_r70_x10 | 19 | 19 | -0.4 % [-3.9, +4.8] | 1.0000 | 0.0181 | +0.00 | 20/20 | 8.94 -> 9.87 | 0.733 -> 0.775 | equivalent (saturated) |

## EC: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ec_r90_x5 | 45 | 61 | +30.6 % [+21.6, +35.6] | 0.0002 | 1.0000 | +0.00 | 0/20 | 7.48 -> 7.57 | 0.736 -> 0.788 | SDN wins |
| ec_r90_x10 | 23 | 32 | +35.4 % [+12.3, +41.7] | 0.0002 | 1.0000 | +0.00 | 20/20 | 6.91 -> 6.97 | 0.697 -> 0.756 | SDN wins (saturated) |
| ec_r70_x5 | 37 | 44 | +17.2 % [+1.5, +23.0] | 0.0002 | 1.0000 | +0.00 | 0/20 | 9.41 -> 9.64 | 0.755 -> 0.786 | SDN wins |
| ec_r70_x10 | 19 | 23 | +18.5 % [+9.8, +26.5] | 0.0000 | 1.0000 | +0.00 | 20/20 | 8.94 -> 9.16 | 0.733 -> 0.757 | SDN wins (saturated) |

## ED: jain vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 36 | 29 | -11.7 % [-20.4, -3.5] | 0.0000 | 1.0000 | -0.02 | 20/20 | 6.03 -> 7.43 | 0.757 -> 0.758 | SDN loses (saturated) |
| ed_rep_x10 | 40 | 33 | -22.4 % [-36.4, -11.4] | 0.0000 | 1.0000 | -0.22 | 0/20 | 6.08 -> 7.81 | 0.872 -> 0.843 | SDN loses |
| ed_once_x20 | 18 | 14 | -6.7 % [-21.3, -5.0] | 0.0003 | 1.0000 | -0.01 | 20/20 | 6.04 -> 7.67 | 0.737 -> 0.730 | not demonstrated (saturated) |
| ed_rep_x20 | 20 | 16 | -14.3 % [-24.7, -5.8] | 0.0000 | 1.0000 | -0.21 | 20/20 | 6.08 -> 7.88 | 0.860 -> 0.839 | SDN loses (saturated) |

## ED: dnh vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 36 | 29 | -11.7 % [-20.4, -3.5] | 0.0000 | 1.0000 | -0.02 | 20/20 | 6.03 -> 7.43 | 0.757 -> 0.758 | SDN loses (saturated) |
| ed_rep_x10 | 40 | 33 | -22.4 % [-36.4, -11.4] | 0.0000 | 1.0000 | -0.22 | 0/20 | 6.08 -> 7.81 | 0.872 -> 0.843 | SDN loses |
| ed_once_x20 | 18 | 14 | -6.4 % [-19.1, -4.7] | 0.0005 | 1.0000 | -0.01 | 20/20 | 6.04 -> 7.66 | 0.737 -> 0.733 | not demonstrated (saturated) |
| ed_rep_x20 | 20 | 16 | -14.3 % [-24.8, -5.8] | 0.0000 | 1.0000 | -0.22 | 20/20 | 6.08 -> 8.16 | 0.860 -> 0.839 | SDN loses (saturated) |

## ED: fixed vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 36 | 36 | -0.6 % [-1.6, +0.3] | 0.1140 | 0.0107 | -0.01 | 20/20 | 6.03 -> 6.61 | 0.757 -> 0.793 | equivalent (saturated) |
| ed_rep_x10 | 40 | 39 | -0.8 % [-1.7, -0.3] | 0.0579 | 0.0014 | -0.05 | 0/20 | 6.08 -> 6.76 | 0.872 -> 0.894 | equivalent |
| ed_once_x20 | 18 | 17 | -2.2 % [-2.9, -1.6] | 0.0028 | 0.0107 | -0.00 | 20/20 | 6.04 -> 6.67 | 0.737 -> 0.770 | equivalent (saturated) |
| ed_rep_x20 | 20 | 19 | -2.2 % [-3.9, -1.2] | 0.0058 | 0.0054 | -0.05 | 20/20 | 6.08 -> 6.81 | 0.860 -> 0.878 | equivalent (saturated) |

## ED: energy vs base (window `flips`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ed_once_x10 | 36 | 36 | +0.0 % [+0.0, +0.3] | 0.2661 | 0.1448 | +0.00 | 20/20 | 6.03 -> 6.06 | 0.757 -> 0.767 | not demonstrated (saturated) |
| ed_rep_x10 | 40 | 49 | +21.9 % [+0.0, +25.1] | 0.0015 | 1.0000 | +0.00 | 0/20 | 6.08 -> 6.12 | 0.872 -> 0.908 | SDN wins |
| ed_once_x20 | 18 | 18 | +0.0 % [-0.3, +18.6] | 0.1773 | 1.0000 | +0.00 | 20/20 | 6.04 -> 6.07 | 0.737 -> 0.747 | not demonstrated (saturated) |
| ed_rep_x20 | 20 | 24 | +24.3 % [+22.7, +32.8] | 0.0001 | 1.0000 | +0.00 | 20/20 | 6.08 -> 6.13 | 0.860 -> 0.903 | SDN wins (saturated) |

## EE: jain vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 87 | 87 | -0.6 % [-2.6, +1.3] | 0.6215 | 0.0000 | +0.05 | 0/20 | 22.40 -> 21.97 | 0.669 -> 0.669 | equivalent |
| ee_kill1_x10 | 10 | 10 | +0.6 % [-0.2, +1.6] | 0.1517 | 0.0001 | +0.11 | 20/20 | 14.03 -> 13.39 | 0.498 -> 0.483 | equivalent (saturated) |
| ee_kill2_x1 | 167 | 146 | -13.2 % [-23.5, -3.4] | 0.0010 | 1.0000 | -1.88 | 0/20 | 18.28 -> 19.89 | 0.891 -> 0.877 | SDN loses |
| ee_kill2_x10 | 24 | 22 | -7.7 % [-9.8, -6.1] | 0.0000 | 1.0000 | -5.03 | 20/20 | 8.31 -> 9.43 | 0.701 -> 0.726 | not demonstrated (saturated) |

## EE: dnh vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 87 | 87 | -0.6 % [-2.6, +1.3] | 0.6215 | 0.0000 | +0.05 | 0/20 | 22.40 -> 21.97 | 0.669 -> 0.669 | equivalent |
| ee_kill1_x10 | 10 | 10 | +0.6 % [-0.2, +1.6] | 0.1517 | 0.0001 | +0.11 | 20/20 | 14.03 -> 13.39 | 0.498 -> 0.483 | equivalent (saturated) |
| ee_kill2_x1 | 167 | 146 | -13.2 % [-23.5, -3.4] | 0.0010 | 1.0000 | -1.88 | 0/20 | 18.28 -> 19.89 | 0.891 -> 0.877 | SDN loses |
| ee_kill2_x10 | 24 | 22 | -7.7 % [-9.8, -6.1] | 0.0000 | 1.0000 | -5.03 | 20/20 | 8.31 -> 9.43 | 0.701 -> 0.726 | not demonstrated (saturated) |

## EE: fixed vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 87 | 87 | +0.0 % [-0.6, +0.8] | 1.0000 | 0.0000 | -0.00 | 0/20 | 22.40 -> 21.87 | 0.669 -> 0.672 | equivalent |
| ee_kill1_x10 | 10 | 10 | +0.0 % [-0.1, +0.0] | 1.0000 | 0.0000 | -0.00 | 20/20 | 14.03 -> 13.80 | 0.498 -> 0.498 | equivalent (saturated) |
| ee_kill2_x1 | 167 | 164 | -1.5 % [-6.1, +0.9] | 0.9372 | 0.1893 | -0.21 | 0/20 | 18.28 -> 18.48 | 0.891 -> 0.888 | not demonstrated |
| ee_kill2_x10 | 24 | 23 | -4.1 % [-6.2, +0.0] | 0.0010 | 0.3774 | -0.13 | 20/20 | 8.31 -> 8.47 | 0.701 -> 0.696 | not demonstrated (saturated) |

## EE: energy vs base (window `fail`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ee_kill1_x1 | 87 | 88 | +0.0 % [-0.8, +0.7] | 1.0000 | 0.0000 | -0.03 | 0/20 | 22.40 -> 22.18 | 0.669 -> 0.677 | equivalent |
| ee_kill1_x10 | 10 | 10 | +0.0 % [-0.3, +1.0] | 0.6879 | 0.0082 | +0.00 | 20/20 | 14.03 -> 13.53 | 0.498 -> 0.512 | equivalent (saturated) |
| ee_kill2_x1 | 167 | 164 | -0.3 % [-3.1, +4.3] | 1.0000 | 0.0192 | -0.06 | 0/20 | 18.28 -> 18.50 | 0.891 -> 0.900 | equivalent |
| ee_kill2_x10 | 24 | 24 | +0.0 % [+0.0, +5.1] | 0.0684 | 0.0653 | -0.04 | 20/20 | 8.31 -> 8.33 | 0.701 -> 0.733 | not demonstrated (saturated) |

## EF: jain vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 190 | 194 | -0.8 % [-2.8, +3.8] | 0.9498 | 0.0487 | +0.00 | 0/20 | 11.83 -> 12.12 | 0.894 -> 0.894 | equivalent |
| ef_ctrl_x10 | 25 | 25 | +0.2 % [-0.8, +1.3] | 0.9498 | 0.0000 | +0.00 | 20/20 | 6.22 -> 6.36 | 0.696 -> 0.713 | equivalent (saturated) |

## EF: dnh vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 190 | 194 | -0.8 % [-2.8, +3.8] | 0.9498 | 0.0487 | +0.00 | 0/20 | 11.83 -> 12.12 | 0.894 -> 0.894 | equivalent |
| ef_ctrl_x10 | 25 | 25 | +0.2 % [-0.8, +1.3] | 0.9498 | 0.0000 | +0.00 | 20/20 | 6.22 -> 6.36 | 0.696 -> 0.713 | equivalent (saturated) |

## EF: fixed vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 190 | 193 | +0.6 % [-1.0, +2.2] | 1.0000 | 0.0001 | +0.00 | 0/20 | 11.83 -> 12.05 | 0.894 -> 0.903 | equivalent |
| ef_ctrl_x10 | 25 | 25 | +0.0 % [-0.3, +0.0] | 1.0000 | 0.0000 | +0.00 | 20/20 | 6.22 -> 6.27 | 0.696 -> 0.704 | equivalent (saturated) |

## EF: energy vs base (window `late`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ef_ctrl_x1 | 190 | 252 | +29.3 % [+22.4, +34.9] | 0.0001 | 1.0000 | +0.00 | 0/20 | 11.83 -> 11.81 | 0.894 -> 0.924 | SDN wins |
| ef_ctrl_x10 | 25 | 36 | +42.6 % [+0.0, +44.3] | 0.0010 | 1.0000 | +0.00 | 20/20 | 6.22 -> 6.21 | 0.696 -> 0.760 | SDN wins (saturated) |

## EX: jain vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 14 | 14 | -3.4 % [-3.9, -2.5] | 0.0000 | 0.1517 | +0.00 | 20/20 | 8.37 -> 10.67 | 0.563 -> 0.605 | not demonstrated (saturated) |
| ex_i100_x30 | 5 | 5 | -0.9 % [-12.3, -0.4] | 0.0051 | 0.5958 | -0.28 | 20/20 | 9.58 -> 14.02 | 0.659 -> 0.721 | not demonstrated (saturated) |
| ex_i50_x10 | 15 | 15 | +0.6 % [-0.8, +1.0] | 1.0000 | 0.5958 | -0.00 | 20/20 | 7.98 -> 9.87 | 0.551 -> 0.628 | not demonstrated (saturated) |
| ex_i50_x30 | 5 | 5 | +0.2 % [-0.0, +0.3] | 1.0000 | 0.1517 | -0.04 | 20/20 | 8.10 -> 10.37 | 0.565 -> 0.635 | not demonstrated (saturated) |

## EX: dnh vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 14 | 14 | -3.4 % [-3.9, -2.5] | 0.0000 | 0.1460 | +0.00 | 20/20 | 8.37 -> 10.67 | 0.563 -> 0.605 | not demonstrated (saturated) |
| ex_i100_x30 | 5 | 6 | +6.0 % [+0.2, +13.3] | 0.6976 | 0.5958 | -0.04 | 20/20 | 9.58 -> 12.44 | 0.659 -> 0.727 | not demonstrated (saturated) |
| ex_i50_x10 | 15 | 15 | +0.6 % [-0.8, +1.0] | 0.9854 | 0.5958 | -0.00 | 20/20 | 7.98 -> 9.87 | 0.551 -> 0.628 | not demonstrated (saturated) |
| ex_i50_x30 | 5 | 6 | +0.2 % [+0.1, +0.3] | 0.1087 | 0.0272 | -0.02 | 20/20 | 8.10 -> 9.59 | 0.565 -> 0.671 | equivalent (saturated) |

## EX: fixed vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 14 | 14 | -1.1 % [-1.6, -0.4] | 0.0011 | 0.0000 | +0.00 | 20/20 | 8.37 -> 9.31 | 0.563 -> 0.609 | equivalent (saturated) |
| ex_i100_x30 | 5 | 6 | +4.4 % [-7.2, +11.4] | 0.6600 | 0.2608 | -0.04 | 20/20 | 9.58 -> 12.57 | 0.659 -> 0.729 | not demonstrated (saturated) |
| ex_i50_x10 | 15 | 15 | +0.3 % [-0.3, +0.7] | 0.6600 | 0.0000 | +0.00 | 20/20 | 7.98 -> 8.71 | 0.551 -> 0.601 | equivalent (saturated) |
| ex_i50_x30 | 5 | 5 | +0.2 % [+0.1, +0.3] | 0.0219 | 0.0000 | +0.00 | 20/20 | 8.10 -> 9.06 | 0.565 -> 0.618 | equivalent (saturated) |

## EX: energy vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ex_i100_x10 | 14 | 22 | +53.1 % [+0.0, +54.7] | 0.0010 | 1.0000 | +0.00 | 20/20 | 8.37 -> 8.41 | 0.563 -> 0.673 | SDN wins (saturated) |
| ex_i100_x30 | 5 | 6 | +18.1 % [+0.0, +21.8] | 0.0017 | 1.0000 | +0.01 | 20/20 | 9.58 -> 10.05 | 0.659 -> 0.686 | SDN wins (saturated) |
| ex_i50_x10 | 15 | 23 | +53.7 % [+0.0, +55.9] | 0.0017 | 1.0000 | +0.00 | 20/20 | 7.98 -> 8.02 | 0.551 -> 0.664 | SDN wins (saturated) |
| ex_i50_x30 | 5 | 7 | +33.6 % [+0.0, +40.3] | 0.0015 | 1.0000 | +0.00 | 20/20 | 8.10 -> 8.33 | 0.565 -> 0.636 | SDN wins (saturated) |

## AB: fixedno1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 25 | 25 | -2.2 % [-3.3, -1.3] | 0.0000 | 0.0242 | +0.00 | 20/20 | 6.24 -> 7.14 | 0.695 -> 0.741 | equivalent (saturated) |
| ab_ea_i100_x30 | 8 | 7 | -7.5 % [-8.8, -6.0] | 0.0008 | 1.0000 | -0.00 | 20/20 | 6.47 -> 8.01 | 0.670 -> 0.718 | not demonstrated (saturated) |
| ab_eb_rand25hi_x5 | 43 | 36 | -15.1 % [-30.5, -5.3] | 0.0189 | 1.0000 | -0.06 | 17/20 | 7.80 -> 8.84 | 0.754 -> 0.760 | SDN loses (saturated) |
| ab_ec_r70_x10 | 19 | 19 | -3.6 % [-10.0, -0.7] | 0.0189 | 1.0000 | +0.00 | 20/20 | 8.94 -> 9.89 | 0.733 -> 0.761 | not demonstrated (saturated) |

## AB: fixedno2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 25 | 25 | -1.1 % [-1.7, -0.2] | 0.0009 | 0.0000 | +0.00 | 20/20 | 6.24 -> 6.64 | 0.695 -> 0.727 | equivalent (saturated) |
| ab_ea_i100_x30 | 8 | 8 | -4.0 % [-4.3, -3.2] | 0.0000 | 0.0041 | +0.00 | 20/20 | 6.47 -> 7.19 | 0.670 -> 0.706 | equivalent (saturated) |
| ab_eb_rand25hi_x5 | 43 | 46 | -0.7 % [-11.7, +22.0] | 1.0000 | 0.2729 | +0.00 | 17/20 | 7.80 -> 8.01 | 0.754 -> 0.800 | not demonstrated (saturated) |
| ab_ec_r70_x10 | 19 | 19 | +0.3 % [-4.5, +4.8] | 1.0000 | 0.0484 | -0.01 | 20/20 | 8.94 -> 9.89 | 0.733 -> 0.778 | equivalent (saturated) |

## AB: fixedno3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 25 | 25 | -1.1 % [-1.7, -0.2] | 0.0009 | 0.0000 | +0.00 | 20/20 | 6.24 -> 6.64 | 0.695 -> 0.727 | equivalent (saturated) |
| ab_ea_i100_x30 | 8 | 8 | -4.0 % [-4.3, -3.2] | 0.0000 | 0.0041 | +0.00 | 20/20 | 6.47 -> 7.19 | 0.670 -> 0.706 | equivalent (saturated) |
| ab_eb_rand25hi_x5 | 43 | 46 | -0.7 % [-11.7, +13.6] | 1.0000 | 0.2045 | +0.00 | 17/20 | 7.80 -> 8.02 | 0.754 -> 0.797 | not demonstrated (saturated) |
| ab_ec_r70_x10 | 19 | 19 | -0.4 % [-3.9, +4.8] | 1.0000 | 0.0362 | +0.00 | 20/20 | 8.94 -> 9.87 | 0.733 -> 0.775 | equivalent (saturated) |

## AB: fixedno4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 25 | 25 | -0.8 % [-1.5, -0.3] | 0.0003 | 0.0000 | +0.00 | 20/20 | 6.24 -> 6.64 | 0.695 -> 0.727 | equivalent (saturated) |
| ab_ea_i100_x30 | 8 | 8 | -3.6 % [-4.2, -2.1] | 0.0035 | 0.0013 | +0.00 | 20/20 | 6.47 -> 7.20 | 0.670 -> 0.706 | equivalent (saturated) |
| ab_eb_rand25hi_x5 | 43 | 47 | +2.2 % [-9.3, +24.1] | 0.7768 | 0.4636 | +0.00 | 17/20 | 7.80 -> 7.90 | 0.754 -> 0.800 | not demonstrated (saturated) |
| ab_ec_r70_x10 | 19 | 18 | -0.1 % [-2.8, +3.3] | 1.0000 | 0.0637 | +0.00 | 20/20 | 8.94 -> 9.67 | 0.733 -> 0.756 | not demonstrated (saturated) |

## AB: fixedno5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 25 | 25 | -1.1 % [-1.7, -0.2] | 0.0009 | 0.0000 | +0.00 | 20/20 | 6.24 -> 6.64 | 0.695 -> 0.727 | equivalent (saturated) |
| ab_ea_i100_x30 | 8 | 8 | -4.0 % [-4.3, -3.2] | 0.0000 | 0.0041 | +0.00 | 20/20 | 6.47 -> 7.19 | 0.670 -> 0.706 | equivalent (saturated) |
| ab_eb_rand25hi_x5 | 43 | 46 | -0.7 % [-11.7, +13.6] | 1.0000 | 0.2045 | +0.00 | 17/20 | 7.80 -> 8.02 | 0.754 -> 0.797 | not demonstrated (saturated) |
| ab_ec_r70_x10 | 19 | 19 | -0.4 % [-3.9, +4.8] | 1.0000 | 0.0362 | +0.00 | 20/20 | 8.94 -> 9.87 | 0.733 -> 0.775 | equivalent (saturated) |

## AB: fixedno6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 25 | 25 | -1.1 % [-1.7, -0.2] | 0.0009 | 0.0000 | +0.00 | 20/20 | 6.24 -> 6.64 | 0.695 -> 0.727 | equivalent (saturated) |
| ab_ea_i100_x30 | 8 | 8 | -4.0 % [-4.3, -3.2] | 0.0000 | 0.0041 | +0.00 | 20/20 | 6.47 -> 7.19 | 0.670 -> 0.706 | equivalent (saturated) |
| ab_eb_rand25hi_x5 | 43 | 46 | -0.7 % [-11.7, +13.6] | 1.0000 | 0.2045 | +0.00 | 17/20 | 7.80 -> 8.02 | 0.754 -> 0.797 | not demonstrated (saturated) |
| ab_ec_r70_x10 | 19 | 19 | -0.4 % [-3.9, +4.8] | 1.0000 | 0.0362 | +0.00 | 20/20 | 8.94 -> 9.87 | 0.733 -> 0.775 | equivalent (saturated) |

## AB: dnhp1 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 25 | 25 | -0.8 % [-1.5, -0.3] | 0.0003 | 0.0000 | +0.00 | 20/20 | 6.24 -> 6.64 | 0.695 -> 0.727 | equivalent (saturated) |
| ab_ea_i100_x30 | 8 | 8 | -3.6 % [-4.2, -2.1] | 0.0035 | 0.0013 | +0.00 | 20/20 | 6.47 -> 7.20 | 0.670 -> 0.706 | equivalent (saturated) |
| ab_eb_rand25hi_x5 | 43 | 47 | +2.2 % [-9.3, +27.0] | 0.7366 | 0.5218 | +0.00 | 17/20 | 7.80 -> 7.97 | 0.754 -> 0.802 | not demonstrated (saturated) |
| ab_ec_r70_x10 | 19 | 18 | -0.1 % [-6.2, +3.3] | 0.7381 | 0.1536 | +0.00 | 20/20 | 8.94 -> 9.74 | 0.733 -> 0.759 | not demonstrated (saturated) |

## AB: dnhp2 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 25 | 25 | -2.5 % [-3.1, -1.6] | 0.0000 | 0.0272 | +0.00 | 20/20 | 6.24 -> 7.34 | 0.695 -> 0.740 | equivalent (saturated) |
| ab_ea_i100_x30 | 8 | 7 | -7.1 % [-8.0, -5.6] | 0.0000 | 1.0000 | +0.00 | 20/20 | 6.47 -> 7.96 | 0.670 -> 0.726 | not demonstrated (saturated) |
| ab_eb_rand25hi_x5 | 43 | 35 | -11.8 % [-26.7, -4.9] | 0.0073 | 1.0000 | -0.06 | 17/20 | 7.80 -> 8.82 | 0.754 -> 0.742 | SDN loses (saturated) |
| ab_ec_r70_x10 | 19 | 18 | -1.2 % [-8.3, +3.8] | 0.5217 | 0.6786 | -0.01 | 20/20 | 8.94 -> 9.89 | 0.733 -> 0.761 | not demonstrated (saturated) |

## AB: dnhp3 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 25 | 25 | -2.7 % [-3.2, -1.9] | 0.0000 | 0.0306 | +0.00 | 20/20 | 6.24 -> 7.34 | 0.695 -> 0.740 | equivalent (saturated) |
| ab_ea_i100_x30 | 8 | 7 | -7.2 % [-8.4, -6.7] | 0.0000 | 1.0000 | +0.00 | 20/20 | 6.47 -> 7.97 | 0.670 -> 0.726 | not demonstrated (saturated) |
| ab_eb_rand25hi_x5 | 43 | 34 | -16.2 % [-26.7, -9.7] | 0.0063 | 1.0000 | -0.07 | 17/20 | 7.80 -> 8.82 | 0.754 -> 0.742 | SDN loses (saturated) |
| ab_ec_r70_x10 | 19 | 19 | -3.6 % [-8.3, +3.4] | 0.2943 | 0.6136 | +0.00 | 20/20 | 8.94 -> 10.78 | 0.733 -> 0.765 | not demonstrated (saturated) |

## AB: dnhp4 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 25 | 25 | -2.8 % [-3.3, -1.6] | 0.0000 | 0.0242 | +0.00 | 20/20 | 6.24 -> 7.38 | 0.695 -> 0.741 | equivalent (saturated) |
| ab_ea_i100_x30 | 8 | 7 | -7.5 % [-8.8, -6.8] | 0.0008 | 1.0000 | -0.00 | 20/20 | 6.47 -> 8.02 | 0.670 -> 0.730 | not demonstrated (saturated) |
| ab_eb_rand25hi_x5 | 43 | 35 | -18.1 % [-30.5, -9.0] | 0.0073 | 1.0000 | -0.07 | 17/20 | 7.80 -> 8.86 | 0.754 -> 0.755 | SDN loses (saturated) |
| ab_ec_r70_x10 | 19 | 18 | -7.1 % [-12.6, -3.2] | 0.0047 | 1.0000 | +0.00 | 20/20 | 8.94 -> 10.91 | 0.733 -> 0.737 | not demonstrated (saturated) |

## AB: dnhp5 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 25 | 25 | -2.7 % [-3.2, -1.9] | 0.0000 | 0.0306 | +0.00 | 20/20 | 6.24 -> 7.34 | 0.695 -> 0.740 | equivalent (saturated) |
| ab_ea_i100_x30 | 8 | 7 | -7.2 % [-8.4, -6.7] | 0.0000 | 1.0000 | +0.00 | 20/20 | 6.47 -> 7.97 | 0.670 -> 0.726 | not demonstrated (saturated) |
| ab_eb_rand25hi_x5 | 43 | 34 | -16.2 % [-26.7, -9.7] | 0.0063 | 1.0000 | -0.07 | 17/20 | 7.80 -> 8.82 | 0.754 -> 0.742 | SDN loses (saturated) |
| ab_ec_r70_x10 | 19 | 19 | -3.6 % [-8.3, +3.4] | 0.2943 | 0.6136 | +0.00 | 20/20 | 8.94 -> 10.78 | 0.733 -> 0.765 | not demonstrated (saturated) |

## AB: dnhp6 vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 25 | 25 | -2.7 % [-3.2, -1.9] | 0.0000 | 0.0306 | +0.00 | 20/20 | 6.24 -> 7.34 | 0.695 -> 0.740 | equivalent (saturated) |
| ab_ea_i100_x30 | 8 | 7 | -7.2 % [-8.4, -6.7] | 0.0000 | 1.0000 | +0.00 | 20/20 | 6.47 -> 7.97 | 0.670 -> 0.726 | not demonstrated (saturated) |
| ab_eb_rand25hi_x5 | 43 | 34 | -16.2 % [-26.7, -9.7] | 0.0063 | 1.0000 | -0.07 | 17/20 | 7.80 -> 8.82 | 0.754 -> 0.742 | SDN loses (saturated) |
| ab_ec_r70_x10 | 19 | 19 | -3.6 % [-8.3, +3.4] | 0.2943 | 0.6136 | +0.00 | 20/20 | 8.94 -> 10.78 | 0.733 -> 0.765 | not demonstrated (saturated) |

## AB: energyraw vs base (window `all`)

| cell | base life (d) | arm life (d) | median change [95 % CI] | Holm p | TOST Holm p | PDR guard (lower CI) | saturated base seeds | energy/pkt mJ base -> arm | Jain of currents | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| ab_ea_i100_x10 | 25 | 36 | +40.9 % [+0.0, +41.9] | 0.0010 | 1.0000 | +0.00 | 20/20 | 6.24 -> 6.25 | 0.695 -> 0.759 | SDN wins (saturated) |
| ab_ea_i100_x30 | 8 | 11 | +37.0 % [+0.0, +40.2] | 0.0010 | 1.0000 | +0.00 | 20/20 | 6.47 -> 6.51 | 0.670 -> 0.732 | SDN wins (saturated) |
| ab_eb_rand25hi_x5 | 43 | 61 | +33.7 % [+10.0, +50.8] | 0.0000 | 1.0000 | +0.00 | 17/20 | 7.80 -> 7.83 | 0.754 -> 0.816 | SDN wins (saturated) |
| ab_ec_r70_x10 | 19 | 25 | +28.7 % [+17.6, +39.4] | 0.0000 | 1.0000 | +0.00 | 20/20 | 8.94 -> 9.16 | 0.733 -> 0.779 | SDN wins (saturated) |

