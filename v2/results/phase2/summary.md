| arm | EA | EB | EB2 | EC | ED | EE | EF | EX | total |
|---|---|---|---|---|---|---|---|---|---|
| jain | 0W 0L 2E 13N | 0W 6L 0E 6N | 0W 1L 0E 5N | 0W 0L 0E 4N | 0W 4L 0E 0N | 0W 1L 1E 2N | 0W 0L 0E 2N | 0W 1L 0E 3N | 0W 13L 3E 35N |
| dnh | 0W 0L 2E 13N | 0W 7L 0E 5N | 0W 1L 0E 5N | 0W 0L 0E 4N | 0W 3L 0E 1N | 0W 1L 1E 2N | 0W 0L 0E 2N | 0W 0L 0E 4N | 0W 12L 3E 36N |
| fixed | 0W 0L 13E 2N | 2W 0L 0E 10N | 0W 0L 0E 6N | 0W 0L 4E 0N | 0W 0L 4E 0N | 0W 0L 3E 1N | 0W 0L 2E 0N | 0W 0L 3E 1N | 2W 0L 29E 20N |
| energy | 12W 0L 0E 3N | 9W 0L 0E 3N | 6W 0L 0E 0N | 4W 0L 0E 0N | 2W 0L 0E 2N | 0W 0L 4E 0N | 1W 0L 0E 1N | 4W 0L 0E 0N | 38W 0L 4E 9N |

wins (default): 44; robust in every phase-locked set: 33
  fixed: 2 wins, 1 robust, gain range +10.3..+14.0 %
  energy: 38 wins, 29 robust, gain range +13.0..+48.3 %

| ablation arm | ab_ea_i100_x10 | ab_ea_i100_x30 | ab_eb_rand25hi_x5 | ab_ec_r70_x10 |
|---|---|---|---|---|
| dnhp1 | -0.1 % equi | -2.6 % equi | -4.0 % not  | +0.0 % not  |
| dnhp2 | -3.5 % not  | -6.5 % not  | -16.2 % SDN  | +0.4 % not  |
| dnhp3 | -4.0 % not  | -6.9 % not  | -22.9 % SDN  | -6.0 % not  |
| dnhp4 | -4.0 % not  | -6.7 % not  | -25.8 % SDN  | -12.3 % SDN  |
| dnhp5 | -4.0 % not  | -6.9 % not  | -22.9 % SDN  | -6.0 % not  |
| dnhp6 | -4.0 % not  | -6.9 % not  | -22.9 % SDN  | -6.0 % not  |
| energyraw | +36.3 % SDN  | +44.7 % SDN  | +20.9 % SDN  | +28.3 % SDN  |
| fixedno1 | -3.8 % not  | -6.4 % not  | -19.9 % SDN  | -2.3 % not  |
| fixedno2 | -0.3 % equi | -3.1 % equi | -5.4 % not  | +1.2 % equi |
| fixedno3 | -0.3 % equi | -3.1 % equi | -5.4 % not  | -0.0 % equi |
| fixedno4 | -0.1 % equi | -2.6 % equi | -4.0 % not  | +0.0 % not  |
| fixedno5 | -0.3 % equi | -3.1 % equi | -5.4 % not  | -0.0 % equi |
| fixedno6 | -0.3 % equi | -3.1 % equi | -5.4 % not  | -0.0 % equi |
