# Deney özeti

Kaynak: `sonuclar`  |  aday havuzu: 19 aday, PyOD: True

## Veri setleri

|                                   |   tohum |   egitim_n |   test_n |   test_anomali |
|:----------------------------------|--------:|-----------:|---------:|---------------:|
| ('dogrulama', 'Cardiotocography') |      20 |     1690   |    211   |           47.5 |
| ('dogrulama', 'Ionosphere')       |      20 |      281   |     35   |           12   |
| ('dogrulama', 'PageBlocks')       |      20 |     4313   |    540   |           48   |
| ('dogrulama', 'Waveform')         |      20 |     2753   |    345   |           11   |
| ('dogrulama', 'Wilt')             |      20 |     3855   |    482   |           24   |
| ('dogrulama', 'breastw')          |      20 |      536   |     74   |           24.5 |
| ('dogrulama', 'letter')           |      20 |     1280   |    160   |           11   |
| ('dogrulama', 'musk')             |      20 |     2448   |    307   |           10.5 |
| ('dogrulama', 'optdigits')        |      20 |     4172   |    522   |           16   |
| ('dogrulama', 'satellite')        |      20 |     5147   |    644   |          205   |
| ('dogrulama', 'thyroid')          |      20 |     3015   |    376.5 |            8   |
| ('dogrulama', 'yeast')            |      20 |     1186   |    149   |           51.5 |
| ('gelistirme', 'annthyroid')      |      20 |     5759.5 |    720   |           52   |
| ('gelistirme', 'creditcard')      |      20 |    10000   |  28481   |           22   |
| ('gelistirme', 'pendigits')       |      20 |     5496   |    687   |           16   |
| ('gelistirme', 'shuttle')         |      20 |    10000   |   4910   |          347   |

## Seçim kaybı — gelistirme

|                              |   ortalama_kayip |   medyan_kayip |   p90_kayip |   yuksek_kayip_orani(>0.10) |   en_iyiyi_bulma |   kaçınma_orani |   deney_sayisi |
|:-----------------------------|-----------------:|---------------:|------------:|----------------------------:|-----------------:|----------------:|---------------:|
| Sabit IForest                |           0.0948 |         0.0739 |      0.2107 |                      0.3875 |           0.2    |          0      |             80 |
| Rastgele                     |           0.2762 |         0.1906 |      0.7193 |                      0.6125 |           0.05   |          0      |             80 |
| Kararlılık (S)               |           0.1378 |         0.0845 |      0.3291 |                      0.4125 |           0.0375 |          0      |             80 |
| Perini vd. (2020)            |           0.1155 |         0.0726 |      0.3112 |                      0.2875 |           0.075  |          0      |             80 |
| Üst sıra uyumu (T)           |           0.1348 |         0.0798 |      0.335  |                      0.3625 |           0.0375 |          0      |             80 |
| Gürültü dayanıklılığı (B)    |           0.2643 |         0.1807 |      0.5999 |                      0.725  |           0      |          0      |             80 |
| Uzlaşma                      |           0.1105 |         0.0744 |      0.232  |                      0.3625 |           0.0625 |          0      |             80 |
| ASOI                         |           0.1356 |         0.0972 |      0.3065 |                      0.5    |           0.025  |          0      |             80 |
| Risk duyarlı min(S,T,B)      |           0.2346 |         0.1546 |      0.5166 |                      0.625  |           0.025  |          0.2125 |             80 |
| Risk duyarlı min(S,T,B,ASOI) |           0.1541 |         0.1146 |      0.3607 |                      0.5625 |           0.0125 |          0.1    |             80 |

## Seçim kaybı — dogrulama

|                              |   ortalama_kayip |   medyan_kayip |   p90_kayip |   yuksek_kayip_orani(>0.10) |   en_iyiyi_bulma |   kaçınma_orani |   deney_sayisi |
|:-----------------------------|-----------------:|---------------:|------------:|----------------------------:|-----------------:|----------------:|---------------:|
| Sabit IForest                |           0.1461 |         0.1052 |      0.3225 |                      0.5042 |           0.0625 |          0      |            240 |
| Rastgele                     |           0.242  |         0.189  |      0.5836 |                      0.6833 |           0.0542 |          0      |            240 |
| Kararlılık (S)               |           0.2358 |         0.195  |      0.5538 |                      0.6833 |           0.1083 |          0      |            240 |
| Perini vd. (2020)            |           0.1966 |         0.1634 |      0.4856 |                      0.6292 |           0.1042 |          0      |            240 |
| Üst sıra uyumu (T)           |           0.2026 |         0.1695 |      0.4624 |                      0.6292 |           0.0833 |          0      |            240 |
| Gürültü dayanıklılığı (B)    |           0.2401 |         0.1869 |      0.5441 |                      0.7375 |           0.0458 |          0      |            240 |
| Uzlaşma                      |           0.1449 |         0.1085 |      0.3167 |                      0.5292 |           0.1    |          0      |            240 |
| ASOI                         |           0.2365 |         0.1764 |      0.595  |                      0.6625 |           0.0667 |          0      |            240 |
| Risk duyarlı min(S,T,B)      |           0.1866 |         0.1502 |      0.4209 |                      0.5917 |           0.075  |          0.2042 |            240 |
| Risk duyarlı min(S,T,B,ASOI) |           0.1802 |         0.1488 |      0.3815 |                      0.6125 |           0.0833 |          0.2292 |            240 |

Veri seti düzeyinde eşleştirilmiş karşılaştırma (fark = seçici − sabit IForest; negatif = seçici daha iyi):

| secici                       |   n_veri |   ort_fark |   medyan_fark |   kazanc |   kayip |   esit |   wilcoxon_p |   rank_biserial |   ga95_alt |   ga95_ust |
|:-----------------------------|---------:|-----------:|--------------:|---------:|--------:|-------:|-------------:|----------------:|-----------:|-----------:|
| Rastgele                     |       12 |     0.0958 |        0.0352 |        4 |       8 |      0 |       0.0923 |          0.5641 |     0.0151 |     0.1899 |
| Kararlılık (S)               |       12 |     0.0897 |        0.0263 |        3 |       9 |      0 |       0.0425 |          0.6667 |     0.0118 |     0.194  |
| Perini vd. (2020)            |       12 |     0.0504 |        0.0162 |        5 |       7 |      0 |       0.1514 |          0.4872 |     0.0024 |     0.1205 |
| Üst sıra uyumu (T)           |       12 |     0.0564 |        0.0023 |        6 |       6 |      0 |       0.5186 |          0.2308 |    -0.0025 |     0.1311 |
| Gürültü dayanıklılığı (B)    |       12 |     0.094  |        0.0289 |        3 |       9 |      0 |       0.1514 |          0.4872 |    -0.0151 |     0.2273 |
| Uzlaşma                      |       12 |    -0.0012 |       -0.0007 |        7 |       5 |      0 |       0.6221 |         -0.1795 |    -0.0094 |     0.0073 |
| ASOI                         |       12 |     0.0904 |        0.019  |        4 |       8 |      0 |       0.0522 |          0.641  |     0.0144 |     0.2051 |
| Risk duyarlı min(S,T,B)      |       12 |     0.0404 |        0.0132 |        4 |       8 |      0 |       0.6221 |          0.1795 |    -0.0442 |     0.1545 |
| Risk duyarlı min(S,T,B,ASOI) |       12 |     0.0341 |        0.0092 |        4 |       8 |      0 |       0.5693 |          0.2051 |    -0.0376 |     0.131  |

Friedman χ²=11.52, p=0.242, k=10, N=12, Nemenyi CD=3.91

| secici        |   ortalama_sira | etiket                       |
|:--------------|----------------:|:-----------------------------|
| uzlasma       |           3.917 | Uzlaşma                      |
| sabit_iforest |           4.333 | Sabit IForest                |
| ust_uyum      |           4.583 | Üst sıra uyumu (T)           |
| perini        |           5.083 | Perini vd. (2020)            |
| rastgele      |           5.75  | Rastgele                     |
| risk_min_asoi |           5.75  | Risk duyarlı min(S,T,B,ASOI) |
| asoi          |           6     | ASOI                         |
| risk_min      |           6.042 | Risk duyarlı min(S,T,B)      |
| kararlilik    |           6.708 | Kararlılık (S)               |
| dayaniklilik  |           6.833 | Gürültü dayanıklılığı (B)    |

## Seçim kaybı — tumu

|                              |   ortalama_kayip |   medyan_kayip |   p90_kayip |   yuksek_kayip_orani(>0.10) |   en_iyiyi_bulma |   kaçınma_orani |   deney_sayisi |
|:-----------------------------|-----------------:|---------------:|------------:|----------------------------:|-----------------:|----------------:|---------------:|
| Sabit IForest                |           0.1333 |         0.0889 |      0.304  |                      0.475  |           0.0969 |          0      |            320 |
| Rastgele                     |           0.2505 |         0.1892 |      0.6133 |                      0.6656 |           0.0531 |          0      |            320 |
| Kararlılık (S)               |           0.2113 |         0.178  |      0.5109 |                      0.6156 |           0.0906 |          0      |            320 |
| Perini vd. (2020)            |           0.1763 |         0.1267 |      0.394  |                      0.5438 |           0.0969 |          0      |            320 |
| Üst sıra uyumu (T)           |           0.1856 |         0.1405 |      0.4277 |                      0.5625 |           0.0719 |          0      |            320 |
| Gürültü dayanıklılığı (B)    |           0.2462 |         0.1864 |      0.5639 |                      0.7344 |           0.0344 |          0      |            320 |
| Uzlaşma                      |           0.1363 |         0.0967 |      0.2994 |                      0.4875 |           0.0906 |          0      |            320 |
| ASOI                         |           0.2113 |         0.1615 |      0.5297 |                      0.6219 |           0.0562 |          0      |            320 |
| Risk duyarlı min(S,T,B)      |           0.1986 |         0.1526 |      0.4942 |                      0.6    |           0.0625 |          0.2062 |            320 |
| Risk duyarlı min(S,T,B,ASOI) |           0.1737 |         0.1413 |      0.365  |                      0.6    |           0.0656 |          0.1969 |            320 |

Veri seti düzeyinde eşleştirilmiş karşılaştırma (fark = seçici − sabit IForest; negatif = seçici daha iyi):

| secici                       |   n_veri |   ort_fark |   medyan_fark |   kazanc |   kayip |   esit |   wilcoxon_p |   rank_biserial |   ga95_alt |   ga95_ust |
|:-----------------------------|---------:|-----------:|--------------:|---------:|--------:|-------:|-------------:|----------------:|-----------:|-----------:|
| Rastgele                     |       16 |     0.1172 |        0.0735 |        5 |      11 |      0 |       0.025  |          0.6324 |     0.0363 |     0.2076 |
| Kararlılık (S)               |       16 |     0.078  |        0.0311 |        4 |      12 |      0 |       0.0155 |          0.6765 |     0.0179 |     0.1572 |
| Perini vd. (2020)            |       16 |     0.043  |        0.0159 |        7 |       9 |      0 |       0.1754 |          0.3971 |     0.0031 |     0.0994 |
| Üst sıra uyumu (T)           |       16 |     0.0523 |        0.0029 |        8 |       8 |      0 |       0.2744 |          0.3235 |     0.0049 |     0.1093 |
| Gürültü dayanıklılığı (B)    |       16 |     0.1129 |        0.0289 |        4 |      12 |      0 |       0.0739 |          0.5147 |     0.0106 |     0.2327 |
| Uzlaşma                      |       16 |     0.003  |       -0.0007 |        9 |       7 |      0 |       0.8603 |          0.0588 |    -0.0053 |     0.012  |
| ASOI                         |       16 |     0.078  |        0.0263 |        4 |      12 |      0 |       0.0063 |          0.75   |     0.0206 |     0.1653 |
| Risk duyarlı min(S,T,B)      |       16 |     0.0653 |        0.0132 |        5 |      11 |      0 |       0.2979 |          0.3088 |    -0.0165 |     0.164  |
| Risk duyarlı min(S,T,B,ASOI) |       16 |     0.0404 |        0.0117 |        4 |      12 |      0 |       0.1754 |          0.3971 |    -0.0166 |     0.1128 |

Friedman χ²=16.22, p=0.06238, k=10, N=16, Nemenyi CD=3.39

| secici        |   ortalama_sira | etiket                       |
|:--------------|----------------:|:-----------------------------|
| uzlasma       |           3.938 | Uzlaşma                      |
| sabit_iforest |           4.125 | Sabit IForest                |
| ust_uyum      |           4.688 | Üst sıra uyumu (T)           |
| perini        |           4.812 | Perini vd. (2020)            |
| rastgele      |           5.938 | Rastgele                     |
| risk_min_asoi |           6.062 | Risk duyarlı min(S,T,B,ASOI) |
| asoi          |           6.125 | ASOI                         |
| kararlilik    |           6.219 | Kararlılık (S)               |
| risk_min      |           6.219 | Risk duyarlı min(S,T,B)      |
| dayaniklilik  |           6.875 | Gürültü dayanıklılığı (B)    |

## Gösterge ~ AP ilişkisi (Spearman, adaylar arası)

| veri             |   Kararlılık S |   Perini |   Üst uyum T |   Dayanıklılık B |   Uzlaşma |   ASOI |
|:-----------------|---------------:|---------:|-------------:|-----------------:|----------:|-------:|
| annthyroid       |          0.427 |    0.543 |        0.472 |            0.516 |     0.527 |  0.679 |
| pendigits        |          0.242 |    0.176 |        0.09  |           -0.138 |     0.786 |  0.806 |
| shuttle          |          0.181 |    0.393 |        0.316 |            0.066 |     0.736 |  0.845 |
| creditcard       |          0.109 |    0.089 |        0.099 |           -0.121 |     0.134 | -0.07  |
| Ionosphere       |         -0.494 |   -0.149 |       -0.112 |            0.308 |     0.126 |  0.059 |
| musk             |          0.172 |    0.276 |        0.21  |           -0.565 |     0.719 |  0.705 |
| Cardiotocography |          0.294 |    0.263 |        0.226 |           -0.291 |     0.585 |  0.239 |
| satellite        |          0.113 |    0.442 |        0.408 |            0.262 |     0.675 |  0.84  |
| optdigits        |         -0     |   -0.124 |       -0.168 |           -0.577 |     0.274 | -0.102 |
| thyroid          |          0.423 |    0.601 |        0.513 |            0.57  |     0.421 |  0.721 |
| Wilt             |         -0.351 |   -0.268 |       -0.242 |           -0.645 |    -0.646 | -0.441 |
| PageBlocks       |          0.425 |    0.581 |        0.541 |            0.362 |     0.614 |  0.443 |
| breastw          |          0.771 |    0.591 |        0.477 |           -0.073 |     0.822 |  0.174 |
| Waveform         |         -0.055 |    0.058 |        0.035 |           -0.067 |     0.123 |  0.01  |
| letter           |         -0.432 |   -0.347 |       -0.26  |            0.564 |    -0.558 | -0.688 |
| yeast            |          0.032 |    0.117 |        0.071 |           -0.285 |    -0.072 | -0.101 |

## Keşifsel: yerel aile avantajı ~ gösterge bilgisi

Negatif ρ = yerel anomali baskınlaştıkça göstergenin doğru modeli gösterme gücü düşüyor.

| gosterge       | kapsam    |   n_veri |   spearman |      p |
|:---------------|:----------|---------:|-----------:|-------:|
| Kararlılık S   | tumu      |       16 |    -0.1882 | 0.4851 |
| Kararlılık S   | dogrulama |       12 |    -0.3007 | 0.3423 |
| Perini         | tumu      |       16 |    -0.1382 | 0.6097 |
| Perini         | dogrulama |       12 |    -0.2587 | 0.4168 |
| Üst uyum T     | tumu      |       16 |    -0.0647 | 0.8118 |
| Üst uyum T     | dogrulama |       12 |    -0.1748 | 0.5868 |
| Dayanıklılık B | tumu      |       16 |     0.5647 | 0.0227 |
| Dayanıklılık B | dogrulama |       12 |     0.5315 | 0.0754 |
| Uzlaşma        | tumu      |       16 |    -0.5824 | 0.0179 |
| Uzlaşma        | dogrulama |       12 |    -0.5455 | 0.0666 |
| ASOI           | tumu      |       16 |    -0.3382 | 0.2001 |
| ASOI           | dogrulama |       12 |    -0.3147 | 0.3191 |

## Üst oran duyarlılığı (dondurulmuş değer: 0.05)

|                                                |   0.01 |   0.03 |   0.05 |    0.1 |
|:-----------------------------------------------|-------:|-------:|-------:|-------:|
| ('dogrulama', 'ASOI')                          | 0.2212 | 0.2429 | 0.2365 | 0.2386 |
| ('dogrulama', 'Risk duyarlı min(S,T,B)')       | 0.1772 | 0.1865 | 0.1866 | 0.1884 |
| ('dogrulama', 'Risk duyarlı min(S,T,B,ASOI)')  | 0.157  | 0.1674 | 0.1802 | 0.1894 |
| ('dogrulama', 'Üst sıra uyumu (T)')            | 0.247  | 0.1921 | 0.2026 | 0.2351 |
| ('gelistirme', 'ASOI')                         | 0.1941 | 0.1523 | 0.1356 | 0.1224 |
| ('gelistirme', 'Risk duyarlı min(S,T,B)')      | 0.2439 | 0.2408 | 0.2346 | 0.2593 |
| ('gelistirme', 'Risk duyarlı min(S,T,B,ASOI)') | 0.1906 | 0.156  | 0.1541 | 0.1276 |
| ('gelistirme', 'Üst sıra uyumu (T)')           | 0.2831 | 0.1757 | 0.1348 | 0.1413 |

*kontaminasyon_dengeli: 16 veri seti bütün düzeylerde var*

## Koşul: kontaminasyon_dengeli

Seçim kaybı (veri setleri üzerinden ortalama):

|   kosul_deger |   asoi |   dayaniklilik |   kararlilik |   perini |   rastgele |   risk_min |   risk_min_asoi |   sabit_iforest |   ust_uyum |   uzlasma |
|--------------:|-------:|---------------:|-------------:|---------:|-----------:|-----------:|----------------:|----------------:|-----------:|----------:|
|          0    | 0.2722 |         0.2032 |       0.2401 |   0.1934 |     0.1922 |     0.1856 |          0.1698 |          0.2147 |     0.1814 |    0.1846 |
|          0.01 | 0.2256 |         0.1643 |       0.2103 |   0.1511 |     0.1755 |     0.1468 |          0.1387 |          0.1272 |     0.1467 |    0.1301 |
|          0.03 | 0.2238 |         0.2059 |       0.2255 |   0.1662 |     0.2002 |     0.1806 |          0.1561 |          0.1288 |     0.1657 |    0.1327 |
|          0.05 | 0.2233 |         0.2155 |       0.2291 |   0.1724 |     0.2141 |     0.1789 |          0.1552 |          0.1386 |     0.1659 |    0.1451 |
|          0.1  | 0.2152 |         0.2002 |       0.197  |   0.1639 |     0.2209 |     0.1882 |          0.158  |          0.1497 |     0.1661 |    0.1541 |

Aile ortalama AP:

|   kosul_deger |   COPOD |   ECOD |   HBOS |   IForest |    KNN |    LOF |   OCSVM |    PCA |
|--------------:|--------:|-------:|-------:|----------:|-------:|-------:|--------:|-------:|
|          0    |  0.3862 | 0.4845 | 0.4474 |    0.484  | 0.5427 | 0.5389 |  0.5204 | 0.4242 |
|          0.01 |  0.3803 | 0.466  | 0.432  |    0.5064 | 0.5077 | 0.433  |  0.4448 | 0.3854 |
|          0.03 |  0.3726 | 0.4252 | 0.4178 |    0.4824 | 0.4613 | 0.3423 |  0.4001 | 0.345  |
|          0.05 |  0.3637 | 0.3989 | 0.4061 |    0.4565 | 0.4278 | 0.3051 |  0.3748 | 0.3195 |
|          0.1  |  0.3412 | 0.3688 | 0.3601 |    0.3922 | 0.3851 | 0.2529 |  0.3232 | 0.2858 |

*ilgisiz: 16 veri seti bütün düzeylerde var*

## Koşul: ilgisiz

Seçim kaybı (veri setleri üzerinden ortalama):

|   kosul_deger |   asoi |   dayaniklilik |   kararlilik |   perini |   rastgele |   risk_min |   risk_min_asoi |   sabit_iforest |   ust_uyum |   uzlasma |
|--------------:|-------:|---------------:|-------------:|---------:|-----------:|-----------:|----------------:|----------------:|-----------:|----------:|
|           0   | 0.2216 |         0.2493 |       0.2191 |   0.1808 |     0.2637 |     0.207  |          0.1746 |          0.1344 |     0.194  |    0.1413 |
|           0.5 | 0.1785 |         0.2391 |       0.2121 |   0.1897 |     0.2551 |     0.1897 |          0.1997 |          0.1426 |     0.1922 |    0.1435 |
|           1   | 0.1649 |         0.2301 |       0.209  |   0.1598 |     0.239  |     0.1935 |          0.1893 |          0.1491 |     0.1536 |    0.1521 |

Aile ortalama AP:

|   kosul_deger |   COPOD |   ECOD |   HBOS |   IForest |    KNN |    LOF |   OCSVM |    PCA |
|--------------:|--------:|-------:|-------:|----------:|-------:|-------:|--------:|-------:|
|           0   |  0.3563 | 0.406  | 0.3936 |    0.4584 | 0.3859 | 0.2369 |  0.3225 | 0.3332 |
|           0.5 |  0.3433 | 0.3774 | 0.3926 |    0.4464 | 0.3934 | 0.2596 |  0.3204 | 0.2976 |
|           1   |  0.3325 | 0.3598 | 0.393  |    0.4267 | 0.393  | 0.2634 |  0.3171 | 0.2747 |

*boyut: 5 veri seti bütün düzeylerde var; dışarıda: Cardiotocography, Ionosphere, PageBlocks, Waveform, Wilt, breastw, letter, musk, optdigits, thyroid, yeast*

## Koşul: boyut

Seçim kaybı (veri setleri üzerinden ortalama):

|   kosul_deger |   asoi |   dayaniklilik |   kararlilik |   perini |   rastgele |   risk_min |   risk_min_asoi |   sabit_iforest |   ust_uyum |   uzlasma |
|--------------:|-------:|---------------:|-------------:|---------:|-----------:|-----------:|----------------:|----------------:|-----------:|----------:|
|           250 | 0.1251 |         0.1752 |       0.1764 |   0.1533 |     0.2139 |     0.1611 |          0.1246 |          0.1073 |     0.1407 |    0.1274 |
|           500 | 0.1092 |         0.2158 |       0.1573 |   0.1344 |     0.2267 |     0.185  |          0.1503 |          0.1004 |     0.1121 |    0.1163 |
|          1000 | 0.1374 |         0.2505 |       0.1568 |   0.1201 |     0.2594 |     0.1894 |          0.1723 |          0.0968 |     0.1404 |    0.1014 |
|          2000 | 0.1158 |         0.2383 |       0.1387 |   0.1213 |     0.2603 |     0.2382 |          0.1786 |          0.0797 |     0.1153 |    0.0962 |
|          5000 | 0.1279 |         0.2619 |       0.1587 |   0.1278 |     0.2884 |     0.2679 |          0.1767 |          0.1001 |     0.1469 |    0.1097 |

Aile ortalama AP:

|   kosul_deger |   COPOD |   ECOD |   HBOS |   IForest |    KNN |    LOF |   OCSVM |    PCA |
|--------------:|--------:|-------:|-------:|----------:|-------:|-------:|--------:|-------:|
|           250 |  0.4048 | 0.4311 | 0.4396 |    0.4713 | 0.462  | 0.307  |  0.2996 | 0.1782 |
|           500 |  0.4037 | 0.4299 | 0.4463 |    0.4573 | 0.43   | 0.256  |  0.2689 | 0.1852 |
|          1000 |  0.4028 | 0.4306 | 0.448  |    0.4672 | 0.4033 | 0.2095 |  0.267  | 0.1985 |
|          2000 |  0.4091 | 0.4329 | 0.448  |    0.4687 | 0.369  | 0.1799 |  0.2723 | 0.2009 |
|          5000 |  0.4116 | 0.4315 | 0.4437 |    0.4689 | 0.3312 | 0.1589 |  0.2723 | 0.2205 |

*boyut: 14 veri seti bütün düzeylerde var; dışarıda: Ionosphere, breastw*

## Koşul: boyut_le1000

Seçim kaybı (veri setleri üzerinden ortalama):

|   kosul_deger |   asoi |   dayaniklilik |   kararlilik |   perini |   rastgele |   risk_min |   risk_min_asoi |   sabit_iforest |   ust_uyum |   uzlasma |
|--------------:|-------:|---------------:|-------------:|---------:|-----------:|-----------:|----------------:|----------------:|-----------:|----------:|
|           250 | 0.206  |         0.2004 |       0.243  |   0.1909 |     0.211  |     0.1849 |          0.177  |          0.1417 |     0.184  |    0.132  |
|           500 | 0.1878 |         0.2191 |       0.2278 |   0.1817 |     0.2135 |     0.1814 |          0.1631 |          0.1438 |     0.1615 |    0.1362 |
|          1000 | 0.1936 |         0.2415 |       0.2394 |   0.1883 |     0.234  |     0.2041 |          0.1818 |          0.144  |     0.1797 |    0.1432 |

Aile ortalama AP:

|   kosul_deger |   COPOD |   ECOD |   HBOS |   IForest |    KNN |    LOF |   OCSVM |    PCA |
|--------------:|--------:|-------:|-------:|----------:|-------:|-------:|--------:|-------:|
|           250 |  0.2831 | 0.3402 | 0.355  |    0.3977 | 0.3736 | 0.3199 |  0.2896 | 0.2404 |
|           500 |  0.2839 | 0.3389 | 0.3553 |    0.3874 | 0.3622 | 0.2856 |  0.2723 | 0.2385 |
|          1000 |  0.2813 | 0.3415 | 0.3544 |    0.3943 | 0.3498 | 0.2477 |  0.2731 | 0.2438 |

## Uygulanamayan koşullar

| veri             | grup      | kosul   |   kosul_deger | bolunme   | kok              |   tohum | neden                     |
|:-----------------|:----------|:--------|--------------:|:----------|:-----------------|--------:|:--------------------------|
| Ionosphere       | dogrulama | boyut   |           500 | gruplu    | Ionosphere       |       1 | egitim havuzu 281 < 500   |
| Ionosphere       | dogrulama | boyut   |           500 | gruplu    | Ionosphere       |       2 | egitim havuzu 281 < 500   |
| Ionosphere       | dogrulama | boyut   |           500 | gruplu    | Ionosphere       |       3 | egitim havuzu 281 < 500   |
| Ionosphere       | dogrulama | boyut   |           500 | gruplu    | Ionosphere       |       4 | egitim havuzu 281 < 500   |
| Ionosphere       | dogrulama | boyut   |           500 | gruplu    | Ionosphere       |       5 | egitim havuzu 281 < 500   |
| Ionosphere       | dogrulama | boyut   |           500 | gruplu    | Ionosphere       |       6 | egitim havuzu 280 < 500   |
| Ionosphere       | dogrulama | boyut   |           500 | gruplu    | Ionosphere       |       7 | egitim havuzu 280 < 500   |
| Ionosphere       | dogrulama | boyut   |           500 | gruplu    | Ionosphere       |       8 | egitim havuzu 281 < 500   |
| Ionosphere       | dogrulama | boyut   |           500 | gruplu    | Ionosphere       |       9 | egitim havuzu 281 < 500   |
| Ionosphere       | dogrulama | boyut   |           500 | gruplu    | Ionosphere       |      10 | egitim havuzu 281 < 500   |
| Ionosphere       | dogrulama | boyut   |          1000 | gruplu    | Ionosphere       |       1 | egitim havuzu 281 < 1000  |
| Ionosphere       | dogrulama | boyut   |          1000 | gruplu    | Ionosphere       |       2 | egitim havuzu 281 < 1000  |
| Ionosphere       | dogrulama | boyut   |          1000 | gruplu    | Ionosphere       |       3 | egitim havuzu 281 < 1000  |
| Ionosphere       | dogrulama | boyut   |          1000 | gruplu    | Ionosphere       |       4 | egitim havuzu 281 < 1000  |
| Ionosphere       | dogrulama | boyut   |          1000 | gruplu    | Ionosphere       |       5 | egitim havuzu 281 < 1000  |
| Ionosphere       | dogrulama | boyut   |          1000 | gruplu    | Ionosphere       |       6 | egitim havuzu 280 < 1000  |
| Ionosphere       | dogrulama | boyut   |          1000 | gruplu    | Ionosphere       |       7 | egitim havuzu 280 < 1000  |
| Ionosphere       | dogrulama | boyut   |          1000 | gruplu    | Ionosphere       |       8 | egitim havuzu 281 < 1000  |
| Ionosphere       | dogrulama | boyut   |          1000 | gruplu    | Ionosphere       |       9 | egitim havuzu 281 < 1000  |
| Ionosphere       | dogrulama | boyut   |          1000 | gruplu    | Ionosphere       |      10 | egitim havuzu 281 < 1000  |
| Ionosphere       | dogrulama | boyut   |          2000 | gruplu    | Ionosphere       |       1 | egitim havuzu 281 < 2000  |
| Ionosphere       | dogrulama | boyut   |          2000 | gruplu    | Ionosphere       |       2 | egitim havuzu 281 < 2000  |
| Ionosphere       | dogrulama | boyut   |          2000 | gruplu    | Ionosphere       |       3 | egitim havuzu 281 < 2000  |
| Ionosphere       | dogrulama | boyut   |          2000 | gruplu    | Ionosphere       |       4 | egitim havuzu 281 < 2000  |
| Ionosphere       | dogrulama | boyut   |          2000 | gruplu    | Ionosphere       |       5 | egitim havuzu 281 < 2000  |
| Ionosphere       | dogrulama | boyut   |          2000 | gruplu    | Ionosphere       |       6 | egitim havuzu 280 < 2000  |
| Ionosphere       | dogrulama | boyut   |          2000 | gruplu    | Ionosphere       |       7 | egitim havuzu 280 < 2000  |
| Ionosphere       | dogrulama | boyut   |          2000 | gruplu    | Ionosphere       |       8 | egitim havuzu 281 < 2000  |
| Ionosphere       | dogrulama | boyut   |          2000 | gruplu    | Ionosphere       |       9 | egitim havuzu 281 < 2000  |
| Ionosphere       | dogrulama | boyut   |          2000 | gruplu    | Ionosphere       |      10 | egitim havuzu 281 < 2000  |
| Ionosphere       | dogrulama | boyut   |          5000 | gruplu    | Ionosphere       |       1 | egitim havuzu 281 < 5000  |
| Ionosphere       | dogrulama | boyut   |          5000 | gruplu    | Ionosphere       |       2 | egitim havuzu 281 < 5000  |
| Ionosphere       | dogrulama | boyut   |          5000 | gruplu    | Ionosphere       |       3 | egitim havuzu 281 < 5000  |
| Ionosphere       | dogrulama | boyut   |          5000 | gruplu    | Ionosphere       |       4 | egitim havuzu 281 < 5000  |
| Ionosphere       | dogrulama | boyut   |          5000 | gruplu    | Ionosphere       |       5 | egitim havuzu 281 < 5000  |
| Ionosphere       | dogrulama | boyut   |          5000 | gruplu    | Ionosphere       |       6 | egitim havuzu 280 < 5000  |
| Ionosphere       | dogrulama | boyut   |          5000 | gruplu    | Ionosphere       |       7 | egitim havuzu 280 < 5000  |
| Ionosphere       | dogrulama | boyut   |          5000 | gruplu    | Ionosphere       |       8 | egitim havuzu 281 < 5000  |
| Ionosphere       | dogrulama | boyut   |          5000 | gruplu    | Ionosphere       |       9 | egitim havuzu 281 < 5000  |
| Ionosphere       | dogrulama | boyut   |          5000 | gruplu    | Ionosphere       |      10 | egitim havuzu 281 < 5000  |
| musk             | dogrulama | boyut   |          5000 | gruplu    | musk             |       1 | egitim havuzu 2448 < 5000 |
| musk             | dogrulama | boyut   |          5000 | gruplu    | musk             |       2 | egitim havuzu 2448 < 5000 |
| musk             | dogrulama | boyut   |          5000 | gruplu    | musk             |       3 | egitim havuzu 2448 < 5000 |
| musk             | dogrulama | boyut   |          5000 | gruplu    | musk             |       4 | egitim havuzu 2448 < 5000 |
| musk             | dogrulama | boyut   |          5000 | gruplu    | musk             |       5 | egitim havuzu 2448 < 5000 |
| musk             | dogrulama | boyut   |          5000 | gruplu    | musk             |       6 | egitim havuzu 2448 < 5000 |
| musk             | dogrulama | boyut   |          5000 | gruplu    | musk             |       7 | egitim havuzu 2448 < 5000 |
| musk             | dogrulama | boyut   |          5000 | gruplu    | musk             |       8 | egitim havuzu 2448 < 5000 |
| musk             | dogrulama | boyut   |          5000 | gruplu    | musk             |       9 | egitim havuzu 2448 < 5000 |
| musk             | dogrulama | boyut   |          5000 | gruplu    | musk             |      10 | egitim havuzu 2448 < 5000 |
| Cardiotocography | dogrulama | boyut   |          2000 | gruplu    | Cardiotocography |       1 | egitim havuzu 1689 < 2000 |
| Cardiotocography | dogrulama | boyut   |          2000 | gruplu    | Cardiotocography |       2 | egitim havuzu 1690 < 2000 |
| Cardiotocography | dogrulama | boyut   |          2000 | gruplu    | Cardiotocography |       3 | egitim havuzu 1690 < 2000 |
| Cardiotocography | dogrulama | boyut   |          2000 | gruplu    | Cardiotocography |       4 | egitim havuzu 1688 < 2000 |
| Cardiotocography | dogrulama | boyut   |          2000 | gruplu    | Cardiotocography |       5 | egitim havuzu 1689 < 2000 |
| Cardiotocography | dogrulama | boyut   |          2000 | gruplu    | Cardiotocography |       6 | egitim havuzu 1691 < 2000 |
| Cardiotocography | dogrulama | boyut   |          2000 | gruplu    | Cardiotocography |       7 | egitim havuzu 1691 < 2000 |
| Cardiotocography | dogrulama | boyut   |          2000 | gruplu    | Cardiotocography |       8 | egitim havuzu 1690 < 2000 |
| Cardiotocography | dogrulama | boyut   |          2000 | gruplu    | Cardiotocography |       9 | egitim havuzu 1691 < 2000 |
| Cardiotocography | dogrulama | boyut   |          2000 | gruplu    | Cardiotocography |      10 | egitim havuzu 1691 < 2000 |
| Cardiotocography | dogrulama | boyut   |          5000 | gruplu    | Cardiotocography |       1 | egitim havuzu 1689 < 5000 |
| Cardiotocography | dogrulama | boyut   |          5000 | gruplu    | Cardiotocography |       2 | egitim havuzu 1690 < 5000 |
| Cardiotocography | dogrulama | boyut   |          5000 | gruplu    | Cardiotocography |       3 | egitim havuzu 1690 < 5000 |
| Cardiotocography | dogrulama | boyut   |          5000 | gruplu    | Cardiotocography |       4 | egitim havuzu 1688 < 5000 |
| Cardiotocography | dogrulama | boyut   |          5000 | gruplu    | Cardiotocography |       5 | egitim havuzu 1689 < 5000 |
| Cardiotocography | dogrulama | boyut   |          5000 | gruplu    | Cardiotocography |       6 | egitim havuzu 1691 < 5000 |
| Cardiotocography | dogrulama | boyut   |          5000 | gruplu    | Cardiotocography |       7 | egitim havuzu 1691 < 5000 |
| Cardiotocography | dogrulama | boyut   |          5000 | gruplu    | Cardiotocography |       8 | egitim havuzu 1690 < 5000 |
| Cardiotocography | dogrulama | boyut   |          5000 | gruplu    | Cardiotocography |       9 | egitim havuzu 1691 < 5000 |
| Cardiotocography | dogrulama | boyut   |          5000 | gruplu    | Cardiotocography |      10 | egitim havuzu 1691 < 5000 |
| optdigits        | dogrulama | boyut   |          5000 | gruplu    | optdigits        |       1 | egitim havuzu 4172 < 5000 |
| optdigits        | dogrulama | boyut   |          5000 | gruplu    | optdigits        |       2 | egitim havuzu 4173 < 5000 |
| optdigits        | dogrulama | boyut   |          5000 | gruplu    | optdigits        |       3 | egitim havuzu 4173 < 5000 |
| optdigits        | dogrulama | boyut   |          5000 | gruplu    | optdigits        |       4 | egitim havuzu 4172 < 5000 |
| optdigits        | dogrulama | boyut   |          5000 | gruplu    | optdigits        |       5 | egitim havuzu 4172 < 5000 |
| optdigits        | dogrulama | boyut   |          5000 | gruplu    | optdigits        |       6 | egitim havuzu 4170 < 5000 |
| optdigits        | dogrulama | boyut   |          5000 | gruplu    | optdigits        |       7 | egitim havuzu 4172 < 5000 |
| optdigits        | dogrulama | boyut   |          5000 | gruplu    | optdigits        |       8 | egitim havuzu 4168 < 5000 |
| optdigits        | dogrulama | boyut   |          5000 | gruplu    | optdigits        |       9 | egitim havuzu 4172 < 5000 |
| optdigits        | dogrulama | boyut   |          5000 | gruplu    | optdigits        |      10 | egitim havuzu 4174 < 5000 |
| thyroid          | dogrulama | boyut   |          5000 | gruplu    | uci_thyroid      |       1 | egitim havuzu 3010 < 5000 |
| thyroid          | dogrulama | boyut   |          5000 | gruplu    | uci_thyroid      |       2 | egitim havuzu 3025 < 5000 |
| thyroid          | dogrulama | boyut   |          5000 | gruplu    | uci_thyroid      |       3 | egitim havuzu 3017 < 5000 |
| thyroid          | dogrulama | boyut   |          5000 | gruplu    | uci_thyroid      |       4 | egitim havuzu 2991 < 5000 |
| thyroid          | dogrulama | boyut   |          5000 | gruplu    | uci_thyroid      |       5 | egitim havuzu 3015 < 5000 |
| thyroid          | dogrulama | boyut   |          5000 | gruplu    | uci_thyroid      |       6 | egitim havuzu 3015 < 5000 |
| thyroid          | dogrulama | boyut   |          5000 | gruplu    | uci_thyroid      |       7 | egitim havuzu 3004 < 5000 |
| thyroid          | dogrulama | boyut   |          5000 | gruplu    | uci_thyroid      |       8 | egitim havuzu 3020 < 5000 |
| thyroid          | dogrulama | boyut   |          5000 | gruplu    | uci_thyroid      |       9 | egitim havuzu 3021 < 5000 |
| thyroid          | dogrulama | boyut   |          5000 | gruplu    | uci_thyroid      |      10 | egitim havuzu 3012 < 5000 |
| Wilt             | dogrulama | boyut   |          5000 | gruplu    | Wilt             |       1 | egitim havuzu 3855 < 5000 |
| Wilt             | dogrulama | boyut   |          5000 | gruplu    | Wilt             |       2 | egitim havuzu 3855 < 5000 |
| Wilt             | dogrulama | boyut   |          5000 | gruplu    | Wilt             |       3 | egitim havuzu 3855 < 5000 |
| Wilt             | dogrulama | boyut   |          5000 | gruplu    | Wilt             |       4 | egitim havuzu 3855 < 5000 |
| Wilt             | dogrulama | boyut   |          5000 | gruplu    | Wilt             |       5 | egitim havuzu 3855 < 5000 |
| Wilt             | dogrulama | boyut   |          5000 | gruplu    | Wilt             |       6 | egitim havuzu 3855 < 5000 |
| Wilt             | dogrulama | boyut   |          5000 | gruplu    | Wilt             |       7 | egitim havuzu 3855 < 5000 |
| Wilt             | dogrulama | boyut   |          5000 | gruplu    | Wilt             |       8 | egitim havuzu 3855 < 5000 |
| Wilt             | dogrulama | boyut   |          5000 | gruplu    | Wilt             |       9 | egitim havuzu 3855 < 5000 |
| Wilt             | dogrulama | boyut   |          5000 | gruplu    | Wilt             |      10 | egitim havuzu 3855 < 5000 |
| PageBlocks       | dogrulama | boyut   |          5000 | gruplu    | PageBlocks       |       1 | egitim havuzu 4313 < 5000 |
| PageBlocks       | dogrulama | boyut   |          5000 | gruplu    | PageBlocks       |       2 | egitim havuzu 4313 < 5000 |
| PageBlocks       | dogrulama | boyut   |          5000 | gruplu    | PageBlocks       |       3 | egitim havuzu 4313 < 5000 |
| PageBlocks       | dogrulama | boyut   |          5000 | gruplu    | PageBlocks       |       4 | egitim havuzu 4313 < 5000 |
| PageBlocks       | dogrulama | boyut   |          5000 | gruplu    | PageBlocks       |       5 | egitim havuzu 4313 < 5000 |
| PageBlocks       | dogrulama | boyut   |          5000 | gruplu    | PageBlocks       |       6 | egitim havuzu 4313 < 5000 |
| PageBlocks       | dogrulama | boyut   |          5000 | gruplu    | PageBlocks       |       7 | egitim havuzu 4313 < 5000 |
| PageBlocks       | dogrulama | boyut   |          5000 | gruplu    | PageBlocks       |       8 | egitim havuzu 4313 < 5000 |
| PageBlocks       | dogrulama | boyut   |          5000 | gruplu    | PageBlocks       |       9 | egitim havuzu 4313 < 5000 |
| PageBlocks       | dogrulama | boyut   |          5000 | gruplu    | PageBlocks       |      10 | egitim havuzu 4313 < 5000 |
| breastw          | dogrulama | boyut   |           500 | gruplu    | breastw          |       4 | egitim havuzu 494 < 500   |
| breastw          | dogrulama | boyut   |          1000 | gruplu    | breastw          |       1 | egitim havuzu 560 < 1000  |
| breastw          | dogrulama | boyut   |          1000 | gruplu    | breastw          |       2 | egitim havuzu 519 < 1000  |
| breastw          | dogrulama | boyut   |          1000 | gruplu    | breastw          |       3 | egitim havuzu 514 < 1000  |
| breastw          | dogrulama | boyut   |          1000 | gruplu    | breastw          |       4 | egitim havuzu 494 < 1000  |
| breastw          | dogrulama | boyut   |          1000 | gruplu    | breastw          |       5 | egitim havuzu 500 < 1000  |
| breastw          | dogrulama | boyut   |          1000 | gruplu    | breastw          |       6 | egitim havuzu 548 < 1000  |
| breastw          | dogrulama | boyut   |          1000 | gruplu    | breastw          |       7 | egitim havuzu 567 < 1000  |
| breastw          | dogrulama | boyut   |          1000 | gruplu    | breastw          |       8 | egitim havuzu 534 < 1000  |
| breastw          | dogrulama | boyut   |          1000 | gruplu    | breastw          |       9 | egitim havuzu 544 < 1000  |
| breastw          | dogrulama | boyut   |          1000 | gruplu    | breastw          |      10 | egitim havuzu 545 < 1000  |
| breastw          | dogrulama | boyut   |          2000 | gruplu    | breastw          |       1 | egitim havuzu 560 < 2000  |
| breastw          | dogrulama | boyut   |          2000 | gruplu    | breastw          |       2 | egitim havuzu 519 < 2000  |
| breastw          | dogrulama | boyut   |          2000 | gruplu    | breastw          |       3 | egitim havuzu 514 < 2000  |
| breastw          | dogrulama | boyut   |          2000 | gruplu    | breastw          |       4 | egitim havuzu 494 < 2000  |
| breastw          | dogrulama | boyut   |          2000 | gruplu    | breastw          |       5 | egitim havuzu 500 < 2000  |
| breastw          | dogrulama | boyut   |          2000 | gruplu    | breastw          |       6 | egitim havuzu 548 < 2000  |
| breastw          | dogrulama | boyut   |          2000 | gruplu    | breastw          |       7 | egitim havuzu 567 < 2000  |
| breastw          | dogrulama | boyut   |          2000 | gruplu    | breastw          |       8 | egitim havuzu 534 < 2000  |
| breastw          | dogrulama | boyut   |          2000 | gruplu    | breastw          |       9 | egitim havuzu 544 < 2000  |
| breastw          | dogrulama | boyut   |          2000 | gruplu    | breastw          |      10 | egitim havuzu 545 < 2000  |
| breastw          | dogrulama | boyut   |          5000 | gruplu    | breastw          |       1 | egitim havuzu 560 < 5000  |
| breastw          | dogrulama | boyut   |          5000 | gruplu    | breastw          |       2 | egitim havuzu 519 < 5000  |
| breastw          | dogrulama | boyut   |          5000 | gruplu    | breastw          |       3 | egitim havuzu 514 < 5000  |
| breastw          | dogrulama | boyut   |          5000 | gruplu    | breastw          |       4 | egitim havuzu 494 < 5000  |
| breastw          | dogrulama | boyut   |          5000 | gruplu    | breastw          |       5 | egitim havuzu 500 < 5000  |
| breastw          | dogrulama | boyut   |          5000 | gruplu    | breastw          |       6 | egitim havuzu 548 < 5000  |
| breastw          | dogrulama | boyut   |          5000 | gruplu    | breastw          |       7 | egitim havuzu 567 < 5000  |
| breastw          | dogrulama | boyut   |          5000 | gruplu    | breastw          |       8 | egitim havuzu 534 < 5000  |
| breastw          | dogrulama | boyut   |          5000 | gruplu    | breastw          |       9 | egitim havuzu 544 < 5000  |
| breastw          | dogrulama | boyut   |          5000 | gruplu    | breastw          |      10 | egitim havuzu 545 < 5000  |
| Waveform         | dogrulama | boyut   |          5000 | gruplu    | Waveform         |       1 | egitim havuzu 2753 < 5000 |
| Waveform         | dogrulama | boyut   |          5000 | gruplu    | Waveform         |       2 | egitim havuzu 2753 < 5000 |
| Waveform         | dogrulama | boyut   |          5000 | gruplu    | Waveform         |       3 | egitim havuzu 2753 < 5000 |
| Waveform         | dogrulama | boyut   |          5000 | gruplu    | Waveform         |       4 | egitim havuzu 2753 < 5000 |
| Waveform         | dogrulama | boyut   |          5000 | gruplu    | Waveform         |       5 | egitim havuzu 2753 < 5000 |
| Waveform         | dogrulama | boyut   |          5000 | gruplu    | Waveform         |       6 | egitim havuzu 2753 < 5000 |
| Waveform         | dogrulama | boyut   |          5000 | gruplu    | Waveform         |       7 | egitim havuzu 2753 < 5000 |
| Waveform         | dogrulama | boyut   |          5000 | gruplu    | Waveform         |       8 | egitim havuzu 2753 < 5000 |
| Waveform         | dogrulama | boyut   |          5000 | gruplu    | Waveform         |       9 | egitim havuzu 2753 < 5000 |
| Waveform         | dogrulama | boyut   |          5000 | gruplu    | Waveform         |      10 | egitim havuzu 2753 < 5000 |
| letter           | dogrulama | boyut   |          2000 | gruplu    | letter           |       1 | egitim havuzu 1279 < 2000 |
| letter           | dogrulama | boyut   |          2000 | gruplu    | letter           |       2 | egitim havuzu 1280 < 2000 |
| letter           | dogrulama | boyut   |          2000 | gruplu    | letter           |       3 | egitim havuzu 1280 < 2000 |
| letter           | dogrulama | boyut   |          2000 | gruplu    | letter           |       4 | egitim havuzu 1278 < 2000 |
| letter           | dogrulama | boyut   |          2000 | gruplu    | letter           |       5 | egitim havuzu 1279 < 2000 |
| letter           | dogrulama | boyut   |          2000 | gruplu    | letter           |       6 | egitim havuzu 1279 < 2000 |
| letter           | dogrulama | boyut   |          2000 | gruplu    | letter           |       7 | egitim havuzu 1279 < 2000 |
| letter           | dogrulama | boyut   |          2000 | gruplu    | letter           |       8 | egitim havuzu 1280 < 2000 |
| letter           | dogrulama | boyut   |          2000 | gruplu    | letter           |       9 | egitim havuzu 1280 < 2000 |
| letter           | dogrulama | boyut   |          2000 | gruplu    | letter           |      10 | egitim havuzu 1280 < 2000 |
| letter           | dogrulama | boyut   |          5000 | gruplu    | letter           |       1 | egitim havuzu 1279 < 5000 |
| letter           | dogrulama | boyut   |          5000 | gruplu    | letter           |       2 | egitim havuzu 1280 < 5000 |
| letter           | dogrulama | boyut   |          5000 | gruplu    | letter           |       3 | egitim havuzu 1280 < 5000 |
| letter           | dogrulama | boyut   |          5000 | gruplu    | letter           |       4 | egitim havuzu 1278 < 5000 |
| letter           | dogrulama | boyut   |          5000 | gruplu    | letter           |       5 | egitim havuzu 1279 < 5000 |
| letter           | dogrulama | boyut   |          5000 | gruplu    | letter           |       6 | egitim havuzu 1279 < 5000 |
| letter           | dogrulama | boyut   |          5000 | gruplu    | letter           |       7 | egitim havuzu 1279 < 5000 |
| letter           | dogrulama | boyut   |          5000 | gruplu    | letter           |       8 | egitim havuzu 1280 < 5000 |
| letter           | dogrulama | boyut   |          5000 | gruplu    | letter           |       9 | egitim havuzu 1280 < 5000 |
| letter           | dogrulama | boyut   |          5000 | gruplu    | letter           |      10 | egitim havuzu 1280 < 5000 |
| yeast            | dogrulama | boyut   |          2000 | gruplu    | yeast            |       1 | egitim havuzu 1186 < 2000 |
| yeast            | dogrulama | boyut   |          2000 | gruplu    | yeast            |       2 | egitim havuzu 1184 < 2000 |
| yeast            | dogrulama | boyut   |          2000 | gruplu    | yeast            |       3 | egitim havuzu 1188 < 2000 |
| yeast            | dogrulama | boyut   |          2000 | gruplu    | yeast            |       4 | egitim havuzu 1187 < 2000 |
| yeast            | dogrulama | boyut   |          2000 | gruplu    | yeast            |       5 | egitim havuzu 1184 < 2000 |
| yeast            | dogrulama | boyut   |          2000 | gruplu    | yeast            |       6 | egitim havuzu 1184 < 2000 |
| yeast            | dogrulama | boyut   |          2000 | gruplu    | yeast            |       7 | egitim havuzu 1187 < 2000 |
| yeast            | dogrulama | boyut   |          2000 | gruplu    | yeast            |       8 | egitim havuzu 1186 < 2000 |
| yeast            | dogrulama | boyut   |          2000 | gruplu    | yeast            |       9 | egitim havuzu 1185 < 2000 |
| yeast            | dogrulama | boyut   |          2000 | gruplu    | yeast            |      10 | egitim havuzu 1182 < 2000 |
| yeast            | dogrulama | boyut   |          5000 | gruplu    | yeast            |       1 | egitim havuzu 1186 < 5000 |
| yeast            | dogrulama | boyut   |          5000 | gruplu    | yeast            |       2 | egitim havuzu 1184 < 5000 |
| yeast            | dogrulama | boyut   |          5000 | gruplu    | yeast            |       3 | egitim havuzu 1188 < 5000 |
| yeast            | dogrulama | boyut   |          5000 | gruplu    | yeast            |       4 | egitim havuzu 1187 < 5000 |
| yeast            | dogrulama | boyut   |          5000 | gruplu    | yeast            |       5 | egitim havuzu 1184 < 5000 |
| yeast            | dogrulama | boyut   |          5000 | gruplu    | yeast            |       6 | egitim havuzu 1184 < 5000 |
| yeast            | dogrulama | boyut   |          5000 | gruplu    | yeast            |       7 | egitim havuzu 1187 < 5000 |
| yeast            | dogrulama | boyut   |          5000 | gruplu    | yeast            |       8 | egitim havuzu 1186 < 5000 |
| yeast            | dogrulama | boyut   |          5000 | gruplu    | yeast            |       9 | egitim havuzu 1185 < 5000 |
| yeast            | dogrulama | boyut   |          5000 | gruplu    | yeast            |      10 | egitim havuzu 1182 < 5000 |