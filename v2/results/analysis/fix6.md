# Fix6 Ek Analiz Raporu

## (A) S4 Ayni Dugum Kumesi Kiyaslamasi (s4_base_kill vs s4_sdn_kill)

### Tablo A1: Kill Oncesi Son 60 s D2 Dugum Kumeleri
| seed | \|B\| | \|S\| | \|ORTAK\| | yalniz S (S\B) | yalniz B (B\S) |
|---|---|---|---|---|---|
| 1 | 7 | 8 | 7 | 13 | - |
| 2 | 7 | 9 | 7 | 10,14 | - |
| 3 | 7 | 8 | 7 | 13 | - |

### Tablo A2a: ORTAK Kume Uzerinde Gecis Ozeti (Base vs SDN)
| seed | \|ORTAK\| | base gecen | base med (s) | base maks (s) | sdn gecen | sdn med (s) | sdn maks (s) |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 6/7 (85.7%) | 42.29 | 47.80 | 6/7 (85.7%) | 55.91 | 127.55 |
| 2 | 7 | 6/7 (85.7%) | 37.58 | 45.80 | 6/7 (85.7%) | 28.10 | 38.20 |
| 3 | 7 | 6/7 (85.7%) | 56.12 | 70.25 | 6/7 (85.7%) | 30.77 | 44.68 |
| ort ± std | - | 85.7 ± 0.0% | 45.33 ± 9.63 | 54.61 ± 13.57 | 85.7 ± 0.0% | 38.26 ± 15.34 | 70.14 ± 49.82 |

### Tablo A2b: ORTAK Kume Dugum Bazinda Gecis Sureleri m_i (s)
| seed | dugum | base m_i (s) | sdn m_i (s) | fark sdn-base (s) |
|---|---|---|---|---|
| 1 | 4 | 47.77 | 116.80 | +69.02 |
| 1 | 5 | 19.03 | 4.91 | -14.12 |
| 1 | 6 | 46.08 | 33.20 | -12.88 |
| 1 | 9 | gecemedi | gecemedi | - |
| 1 | 12 | 38.50 | 78.61 | +40.11 |
| 1 | 15 | 47.80 | 127.55 | +79.76 |
| 1 | 16 | 30.04 | 18.93 | -11.10 |
| 2 | 4 | 40.43 | 28.54 | -11.88 |
| 2 | 5 | 45.80 | 21.42 | -24.38 |
| 2 | 6 | 38.22 | 38.20 | -0.02 |
| 2 | 9 | gecemedi | gecemedi | - |
| 2 | 12 | 36.94 | 36.93 | -0.00 |
| 2 | 15 | 27.63 | 27.66 | +0.02 |
| 2 | 16 | 35.29 | 18.73 | -16.57 |
| 3 | 4 | 70.25 | 31.98 | -38.26 |
| 3 | 5 | 22.01 | 23.62 | +1.61 |
| 3 | 6 | 58.15 | 14.54 | -43.60 |
| 3 | 9 | gecemedi | gecemedi | - |
| 3 | 12 | 29.59 | 29.56 | -0.03 |
| 3 | 15 | 55.85 | 35.78 | -20.07 |
| 3 | 16 | 56.38 | 44.68 | -11.70 |

### ORTAK Kume Havuzlanmis Esli Fark (sdn - base) ve Wilcoxon Testi
- Gecerli esli cift sayisi: **n = 18/21** (her iki kosuda da gecen ortak dugum-seed ciftleri)
- Ortalama fark (sdn - base): **-0.78 ± 32.66 s** (medyan: **-11.40 s**)
- Wilcoxon isaretli sira testi (cift yonlu): **W = 57.0, p = 0.2288**

### Tablo A3: Tum Kume Degerleri ve analyze.py Tutarlilik Kontrolu
| senaryo | seed | fix6 gecen | fix6 med (s) | fix6 maks (s) | analyze gecen | analyze med (s) | analyze maks (s) | durum |
|---|---|---|---|---|---|---|---|---|
| s4_base_kill | 1 | 6/7 (85.7%) | 42.29 | 47.80 | 6/7 (85.7%) | 42.29 | 47.80 | esit |
| s4_sdn_kill | 1 | 7/8 (87.5%) | 33.20 | 127.55 | 7/8 (87.5%) | 33.20 | 127.55 | esit |
| s4_base_kill | 2 | 6/7 (85.7%) | 37.58 | 45.80 | 6/7 (85.7%) | 37.58 | 45.80 | esit |
| s4_sdn_kill | 2 | 8/9 (88.9%) | 24.54 | 38.20 | 8/9 (88.9%) | 24.54 | 38.20 | esit |
| s4_base_kill | 3 | 6/7 (85.7%) | 56.12 | 70.25 | 6/7 (85.7%) | 56.12 | 70.25 | esit |
| s4_sdn_kill | 3 | 7/8 (87.5%) | 29.56 | 44.68 | 7/8 (87.5%) | 29.56 | 44.68 | esit |
| s4_base_kill | ort ± std | 85.7 ± 0.0% | 45.33 ± 9.63 | 54.61 ± 13.57 | 85.7 ± 0.0% | 45.33 ± 9.63 | 54.61 ± 13.57 | - |
| s4_sdn_kill | ort ± std | 88.0 ± 0.8% | 29.10 ± 4.35 | 70.14 ± 49.82 | 88.0 ± 0.8% | 29.10 ± 4.35 | 70.14 ± 49.82 | - |

**Tutarlilik notu:** Tum seed'lerde `fix6` tum-kume (`[tk-60, tk)` icinde `dag=2` gorulen dugumler; `tk` sonrasi ilk `root=1, dag=1` TEL) degerleri, `analyze.py` `run_metrics` (`t < tk` son TEL'i `root=2` olan dugumler; `tk` sonrasi ilk `root=1` TEL) `mig_frac`/`mig_med`/`mig_max` degerleriyle birebir eslesmektedir. SDN'de tum-kume gecis oraninin base'den yuksek gorunmesi (orn. 7/8 veya 8/9 vs 6/7), kill oncesi SDN'in R2'ye tasidigi ek dugumlerin (`S\B`) kill sonrasi R1'e geri donmesinden kaynaklanir; ORTAK kume uzerinde gecen orani esittir.

## (B) Ince Yakinsama Suresi (W=30 s, adim=5 s, ardisik 6 adim J>=0.90)

### Tablo B1: Seed Bazinda Ince (30 s / 5 s) ve analyze.py (60 s) Yakinsama Sureleri
| senaryo | faz | seed | t_s (s) | ince t_s (s) | ince bastan t_s=150 (s) | analyze 60s (s) |
|---|---|---|---|---|---|---|
| s2_sdn | init | 1 | DEC (150.0) | 80.0 | 80.0 | 60.0 |
| s2_sdn | init | 2 | DEC (150.0) | 70.0 | 70.0 | 120.0 |
| s2_sdn | init | 3 | DEC (150.0) | 60.0 | 60.0 | 60.0 |
| s3_sdn_flip | post | 1 | flip (600.0) | 170.0 | - | 240.0 |
| s3_sdn_flip | post | 2 | flip (600.0) | 105.0 | - | 180.0 |
| s3_sdn_flip | post | 3 | flip (600.0) | 185.0 | - | 240.0 |
| s2_sdn_dnh3 | init | 1 | DEC (150.0) | 80.0 | 80.0 | 60.0 |
| s2_sdn_dnh3 | init | 2 | DEC (150.0) | 70.0 | 70.0 | 120.0 |
| s2_sdn_dnh3 | init | 3 | DEC (150.0) | 60.0 | 60.0 | 60.0 |
| s3_sdn_flip_dnh3 | post | 1 | flip (600.0) | 170.0 | - | 240.0 |
| s3_sdn_flip_dnh3 | post | 2 | flip (600.0) | 105.0 | - | 180.0 |
| s3_sdn_flip_dnh3 | post | 3 | flip (600.0) | 185.0 | - | 240.0 |

### Tablo B2: Senaryo Bazinda Yakinsama Ozeti (ortalama ± std)
| senaryo | faz | ince t_s (s) | ince bastan t_s=150 (s) | analyze 60s (s) |
|---|---|---|---|---|
| s2_sdn | init | 70.0 ± 10.0 | 70.0 ± 10.0 | 80.0 ± 34.6 |
| s3_sdn_flip | post | 153.3 ± 42.5 | - | 220.0 ± 34.6 |
| s2_sdn_dnh3 | init | 70.0 ± 10.0 | 70.0 ± 10.0 | 80.0 ± 34.6 |
| s3_sdn_flip_dnh3 | post | 153.3 ± 42.5 | - | 220.0 ± 34.6 |

Not: `ince` pencereler `[t0, t0+30)` biciminde `t0 >= t_s` ve 5 s adimla ilerler; ardisik 6 adim (30 s) `J >= 0.90` saglayan ilk pencerenin sonu `t_c` alinir (`conv = t_c - t_s`). `s3` (`post`) icin `analyze.py` `conv_flip` tanimiyla tutarli olarak `EVENT flip` sonrasi once `J < 0.90` dususu beklenir. Pencere sayisi yetersizse veya denge saglanmadiysa `'-'` yazilir.
