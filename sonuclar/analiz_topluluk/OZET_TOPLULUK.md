# Topluluk seçicisi analizi

**Protokol durumu:** Ek protokol 2026-12-14T20:40:10+00:00 (UTC) tarihinde donduruldu; dosyalar değişmedi. Ana protokol değişmedi: True.

Topluluk seçicisi: adaylar `uzlasma` göstergesine göre sıralanır, ilk 3 adayın test skorlarının sıra yüzdelikleri ortalanır (aile kısıtı: False).

Kayıp = en iyi tek adayın AP'si − yöntemin AP'si. Negatif kayıp, topluluğun o deneydeki en iyi tek modeli geçtiği anlamına gelir.

## Doğal koşul — gelistirme (4 veri seti, 80 deney)

Seçiciler (Wilcoxon: veri seti düzeyinde, sabit IForest'a karşı):

| secici                             |   ortalama_kayip |   medyan_kayip |   en_iyiyi_bulma |   deney |   wilcoxon_p_vs_iforest |   kazanc_veri |   kayip_veri |
|:-----------------------------------|-----------------:|---------------:|-----------------:|--------:|------------------------:|--------------:|-------------:|
| Sabit IForest                      |           0.0948 |         0.0739 |           0.2000 |      80 |                nan      |             0 |            0 |
| Rastgele                           |           0.2762 |         0.1906 |           0.0500 |      80 |                  0.2500 |             1 |            3 |
| Kararlılık (S)                     |           0.1378 |         0.0845 |           0.0375 |      80 |                  0.2500 |             1 |            3 |
| Perini vd. (2020)                  |           0.1155 |         0.0726 |           0.0750 |      80 |                  1.0000 |             2 |            2 |
| Üst sıra uyumu (T)                 |           0.1348 |         0.0798 |           0.0375 |      80 |                  0.6250 |             2 |            2 |
| Gürültü dayanıklılığı (B)          |           0.2643 |         0.1807 |           0.0000 |      80 |                  0.3750 |             1 |            3 |
| Uzlaşma                            |           0.1105 |         0.0744 |           0.0625 |      80 |                  0.6250 |             2 |            2 |
| ASOI                               |           0.1356 |         0.0972 |           0.0250 |      80 |                  0.1250 |             0 |            4 |
| Risk duyarlı min(S,T,B)            |           0.2346 |         0.1546 |           0.0250 |      80 |                  0.3750 |             1 |            3 |
| Risk duyarlı min(S,T,B,ASOI)       |           0.1541 |         0.1146 |           0.0125 |      80 |                  0.1250 |             0 |            4 |
| Topluluk seçicisi (uzlaşma, ilk 3) |           0.0999 |         0.0693 |           0.0000 |      80 |                  0.6250 |             2 |            2 |
| Tam topluluk (19 aday)             |           0.2782 |         0.3165 |           0.0000 |      80 |                  0.2500 |             1 |            3 |

Bütün topluluk biçimleri:

| secici                             | yontem              |   ortalama_kayip |   medyan_kayip |   p90_kayip |   en_iyiyi_bulma |   en_iyiyi_gecme_orani |   deney |
|:-----------------------------------|:--------------------|-----------------:|---------------:|------------:|-----------------:|-----------------------:|--------:|
| Sabit IForest                      | Tek model           |           0.0948 |         0.0739 |      0.2107 |           0.2000 |                 0.0000 |      80 |
| Sabit IForest                      | İlk 3 (sıra ort.)   |           0.0969 |         0.0744 |      0.2047 |           0.0000 |                 0.0125 |      80 |
| Rastgele                           | Tek model           |           0.2762 |         0.1906 |      0.7193 |           0.0500 |                 0.0000 |      80 |
| Rastgele                           | İlk 3 (sıra ort.)   |           0.2579 |         0.2224 |      0.4787 |           0.0000 |                 0.0125 |      80 |
| Rastgele                           | İlk 3, farklı aile  |           0.2619 |         0.2808 |      0.4787 |           0.0000 |                 0.0125 |      80 |
| Kararlılık (S)                     | Tek model           |           0.1378 |         0.0845 |      0.3291 |           0.0375 |                 0.0000 |      80 |
| Kararlılık (S)                     | İlk 3 (sıra ort.)   |           0.1991 |         0.1463 |      0.4440 |           0.0000 |                 0.0000 |      80 |
| Kararlılık (S)                     | İlk 3, farklı aile  |           0.1879 |         0.1503 |      0.4054 |           0.0000 |                 0.0000 |      80 |
| Perini vd. (2020)                  | Tek model           |           0.1155 |         0.0726 |      0.3112 |           0.0750 |                 0.0000 |      80 |
| Perini vd. (2020)                  | İlk 3 (sıra ort.)   |           0.2087 |         0.1738 |      0.5036 |           0.0000 |                 0.0250 |      80 |
| Perini vd. (2020)                  | İlk 3, farklı aile  |           0.1920 |         0.1567 |      0.3892 |           0.0000 |                 0.0125 |      80 |
| Üst sıra uyumu (T)                 | Tek model           |           0.1348 |         0.0798 |      0.3350 |           0.0375 |                 0.0000 |      80 |
| Üst sıra uyumu (T)                 | İlk 3 (sıra ort.)   |           0.2147 |         0.1687 |      0.4990 |           0.0000 |                 0.0125 |      80 |
| Üst sıra uyumu (T)                 | İlk 3, farklı aile  |           0.1713 |         0.1468 |      0.3454 |           0.0000 |                 0.0125 |      80 |
| Gürültü dayanıklılığı (B)          | Tek model           |           0.2643 |         0.1807 |      0.5999 |           0.0000 |                 0.0000 |      80 |
| Gürültü dayanıklılığı (B)          | İlk 3 (sıra ort.)   |           0.2885 |         0.1938 |      0.6358 |           0.0000 |                 0.0000 |      80 |
| Gürültü dayanıklılığı (B)          | İlk 3, farklı aile  |           0.2822 |         0.2602 |      0.5775 |           0.0000 |                 0.0000 |      80 |
| Uzlaşma                            | Tek model           |           0.1105 |         0.0744 |      0.2320 |           0.0625 |                 0.0000 |      80 |
| Uzlaşma                            | İlk 3 (sıra ort.)   |           0.0999 |         0.0693 |      0.2276 |           0.0000 |                 0.0125 |      80 |
| Uzlaşma                            | İlk 3, farklı aile  |           0.1091 |         0.0574 |      0.2614 |           0.0000 |                 0.0125 |      80 |
| ASOI                               | Tek model           |           0.1356 |         0.0972 |      0.3065 |           0.0250 |                 0.0000 |      80 |
| ASOI                               | İlk 3 (sıra ort.)   |           0.1228 |         0.0819 |      0.3129 |           0.0000 |                 0.0125 |      80 |
| ASOI                               | İlk 3, farklı aile  |           0.1186 |         0.0791 |      0.3203 |           0.0000 |                 0.0250 |      80 |
| Risk duyarlı min(S,T,B)            | Tek model           |           0.2346 |         0.1546 |      0.5166 |           0.0250 |                 0.0000 |      80 |
| Risk duyarlı min(S,T,B)            | İlk 3 (sıra ort.)   |           0.3173 |         0.3012 |      0.5949 |           0.0000 |                 0.0000 |      80 |
| Risk duyarlı min(S,T,B)            | İlk 3, farklı aile  |           0.2717 |         0.2530 |      0.5984 |           0.0000 |                 0.0000 |      80 |
| Risk duyarlı min(S,T,B,ASOI)       | Tek model           |           0.1541 |         0.1146 |      0.3607 |           0.0125 |                 0.0000 |      80 |
| Risk duyarlı min(S,T,B,ASOI)       | İlk 3 (sıra ort.)   |           0.2199 |         0.1541 |      0.5132 |           0.0000 |                 0.0000 |      80 |
| Risk duyarlı min(S,T,B,ASOI)       | İlk 3, farklı aile  |           0.1730 |         0.1307 |      0.3304 |           0.0000 |                 0.0000 |      80 |
| Topluluk seçicisi (uzlaşma, ilk 3) | Topluluk seçicisi   |           0.0999 |         0.0693 |      0.2276 |           0.0000 |                 0.0125 |      80 |
| Tam topluluk (19 aday)             | 19 adayın sıra ort. |           0.2782 |         0.3165 |      0.4391 |           0.0000 |                 0.0000 |      80 |

Veri seti düzeyinde eşleştirilmiş karşılaştırma (fark = yöntem − sabit IForest; negatif = yöntem daha iyi):

| secici                             | yontem              |   n_veri |   ort_fark |   medyan_fark |   kazanc |   kayip |   wilcoxon_p |
|:-----------------------------------|:--------------------|---------:|-----------:|--------------:|---------:|--------:|-------------:|
| Sabit IForest                      | İlk 3 (sıra ort.)   |        4 |     0.0021 |        0.0008 |        2 |       2 |       0.8750 |
| Topluluk seçicisi (uzlaşma, ilk 3) | Topluluk seçicisi   |        4 |     0.0052 |        0.0037 |        2 |       2 |       0.6250 |
| Uzlaşma                            | İlk 3 (sıra ort.)   |        4 |     0.0052 |        0.0037 |        2 |       2 |       0.6250 |
| Uzlaşma                            | İlk 3, farklı aile  |        4 |     0.0143 |        0.0070 |        1 |       3 |       0.6250 |
| Uzlaşma                            | Tek model           |        4 |     0.0157 |        0.0149 |        2 |       2 |       0.6250 |
| Perini vd. (2020)                  | Tek model           |        4 |     0.0207 |       -0.0014 |        2 |       2 |       1.0000 |
| ASOI                               | İlk 3, farklı aile  |        4 |     0.0239 |        0.0250 |        1 |       3 |       0.2500 |
| ASOI                               | İlk 3 (sıra ort.)   |        4 |     0.0280 |        0.0216 |        1 |       3 |       0.2500 |
| Üst sıra uyumu (T)                 | Tek model           |        4 |     0.0400 |        0.0398 |        2 |       2 |       0.6250 |
| ASOI                               | Tek model           |        4 |     0.0408 |        0.0432 |        0 |       4 |       0.1250 |
| Kararlılık (S)                     | Tek model           |        4 |     0.0431 |        0.0429 |        1 |       3 |       0.2500 |
| Risk duyarlı min(S,T,B,ASOI)       | Tek model           |        4 |     0.0593 |        0.0450 |        0 |       4 |       0.1250 |
| Üst sıra uyumu (T)                 | İlk 3, farklı aile  |        4 |     0.0765 |        0.0792 |        1 |       3 |       0.2500 |
| Risk duyarlı min(S,T,B,ASOI)       | İlk 3, farklı aile  |        4 |     0.0782 |        0.0646 |        1 |       3 |       0.2500 |
| Kararlılık (S)                     | İlk 3, farklı aile  |        4 |     0.0932 |        0.0632 |        1 |       3 |       0.2500 |
| Perini vd. (2020)                  | İlk 3, farklı aile  |        4 |     0.0972 |        0.0662 |        1 |       3 |       0.2500 |
| Kararlılık (S)                     | İlk 3 (sıra ort.)   |        4 |     0.1043 |        0.0547 |        1 |       3 |       0.2500 |
| Perini vd. (2020)                  | İlk 3 (sıra ort.)   |        4 |     0.1139 |        0.0606 |        1 |       3 |       0.2500 |
| Üst sıra uyumu (T)                 | İlk 3 (sıra ort.)   |        4 |     0.1199 |        0.0862 |        1 |       3 |       0.2500 |
| Risk duyarlı min(S,T,B,ASOI)       | İlk 3 (sıra ort.)   |        4 |     0.1251 |        0.0769 |        0 |       4 |       0.1250 |
| Risk duyarlı min(S,T,B)            | Tek model           |        4 |     0.1398 |        0.1118 |        1 |       3 |       0.3750 |
| Rastgele                           | İlk 3 (sıra ort.)   |        4 |     0.1631 |        0.1252 |        1 |       3 |       0.2500 |
| Rastgele                           | İlk 3, farklı aile  |        4 |     0.1671 |        0.1313 |        1 |       3 |       0.2500 |
| Gürültü dayanıklılığı (B)          | Tek model           |        4 |     0.1695 |        0.0829 |        1 |       3 |       0.3750 |
| Risk duyarlı min(S,T,B)            | İlk 3, farklı aile  |        4 |     0.1769 |        0.1397 |        1 |       3 |       0.2500 |
| Rastgele                           | Tek model           |        4 |     0.1814 |        0.1231 |        1 |       3 |       0.2500 |
| Tam topluluk (19 aday)             | 19 adayın sıra ort. |        4 |     0.1834 |        0.1502 |        1 |       3 |       0.2500 |
| Gürültü dayanıklılığı (B)          | İlk 3, farklı aile  |        4 |     0.1874 |        0.1644 |        1 |       3 |       0.2500 |
| Gürültü dayanıklılığı (B)          | İlk 3 (sıra ort.)   |        4 |     0.1938 |        0.0806 |        2 |       2 |       0.6250 |
| Risk duyarlı min(S,T,B)            | İlk 3 (sıra ort.)   |        4 |     0.2225 |        0.1464 |        0 |       4 |       0.1250 |

## Doğal koşul — dogrulama (12 veri seti, 240 deney)

Seçiciler (Wilcoxon: veri seti düzeyinde, sabit IForest'a karşı):

| secici                             |   ortalama_kayip |   medyan_kayip |   en_iyiyi_bulma |   deney |   wilcoxon_p_vs_iforest |   kazanc_veri |   kayip_veri |
|:-----------------------------------|-----------------:|---------------:|-----------------:|--------:|------------------------:|--------------:|-------------:|
| Sabit IForest                      |           0.1461 |         0.1052 |           0.0625 |     240 |                nan      |             0 |            0 |
| Rastgele                           |           0.2420 |         0.1890 |           0.0542 |     240 |                  0.0923 |             4 |            8 |
| Kararlılık (S)                     |           0.2358 |         0.1950 |           0.1083 |     240 |                  0.0425 |             3 |            9 |
| Perini vd. (2020)                  |           0.1966 |         0.1634 |           0.1042 |     240 |                  0.1514 |             5 |            7 |
| Üst sıra uyumu (T)                 |           0.2026 |         0.1695 |           0.0833 |     240 |                  0.5186 |             6 |            6 |
| Gürültü dayanıklılığı (B)          |           0.2401 |         0.1869 |           0.0458 |     240 |                  0.1514 |             3 |            9 |
| Uzlaşma                            |           0.1449 |         0.1085 |           0.1000 |     240 |                  0.6221 |             7 |            5 |
| ASOI                               |           0.2365 |         0.1764 |           0.0667 |     240 |                  0.0522 |             4 |            8 |
| Risk duyarlı min(S,T,B)            |           0.1866 |         0.1502 |           0.0750 |     240 |                  0.6221 |             4 |            8 |
| Risk duyarlı min(S,T,B,ASOI)       |           0.1802 |         0.1488 |           0.0833 |     240 |                  0.5693 |             4 |            8 |
| Topluluk seçicisi (uzlaşma, ilk 3) |           0.1471 |         0.1126 |           0.0958 |     240 |                  0.6221 |             6 |            6 |
| Tam topluluk (19 aday)             |           0.2335 |         0.1698 |           0.0000 |     240 |                  0.2661 |             5 |            7 |

Bütün topluluk biçimleri:

| secici                             | yontem              |   ortalama_kayip |   medyan_kayip |   p90_kayip |   en_iyiyi_bulma |   en_iyiyi_gecme_orani |   deney |
|:-----------------------------------|:--------------------|-----------------:|---------------:|------------:|-----------------:|-----------------------:|--------:|
| Sabit IForest                      | Tek model           |           0.1461 |         0.1052 |      0.3225 |           0.0625 |                 0.0000 |     240 |
| Sabit IForest                      | İlk 3 (sıra ort.)   |           0.1441 |         0.1100 |      0.3202 |           0.0875 |                 0.0000 |     240 |
| Rastgele                           | Tek model           |           0.2420 |         0.1890 |      0.5836 |           0.0542 |                 0.0000 |     240 |
| Rastgele                           | İlk 3 (sıra ort.)   |           0.2496 |         0.1965 |      0.5576 |           0.0167 |                 0.0042 |     240 |
| Rastgele                           | İlk 3, farklı aile  |           0.2487 |         0.1924 |      0.5582 |           0.0083 |                 0.0000 |     240 |
| Kararlılık (S)                     | Tek model           |           0.2358 |         0.1950 |      0.5538 |           0.1083 |                 0.0000 |     240 |
| Kararlılık (S)                     | İlk 3 (sıra ort.)   |           0.2157 |         0.1762 |      0.4468 |           0.0083 |                 0.0083 |     240 |
| Kararlılık (S)                     | İlk 3, farklı aile  |           0.2157 |         0.1828 |      0.4402 |           0.0083 |                 0.0083 |     240 |
| Perini vd. (2020)                  | Tek model           |           0.1966 |         0.1634 |      0.4856 |           0.1042 |                 0.0000 |     240 |
| Perini vd. (2020)                  | İlk 3 (sıra ort.)   |           0.1865 |         0.1460 |      0.4020 |           0.0208 |                 0.0125 |     240 |
| Perini vd. (2020)                  | İlk 3, farklı aile  |           0.1941 |         0.1500 |      0.4111 |           0.0042 |                 0.0083 |     240 |
| Üst sıra uyumu (T)                 | Tek model           |           0.2026 |         0.1695 |      0.4624 |           0.0833 |                 0.0000 |     240 |
| Üst sıra uyumu (T)                 | İlk 3 (sıra ort.)   |           0.2031 |         0.1606 |      0.4265 |           0.0167 |                 0.0042 |     240 |
| Üst sıra uyumu (T)                 | İlk 3, farklı aile  |           0.2036 |         0.1574 |      0.4351 |           0.0042 |                 0.0083 |     240 |
| Gürültü dayanıklılığı (B)          | Tek model           |           0.2401 |         0.1869 |      0.5441 |           0.0458 |                 0.0000 |     240 |
| Gürültü dayanıklılığı (B)          | İlk 3 (sıra ort.)   |           0.2431 |         0.1927 |      0.5273 |           0.0042 |                 0.0125 |     240 |
| Gürültü dayanıklılığı (B)          | İlk 3, farklı aile  |           0.2588 |         0.1935 |      0.6715 |           0.0000 |                 0.0042 |     240 |
| Uzlaşma                            | Tek model           |           0.1449 |         0.1085 |      0.3167 |           0.1000 |                 0.0000 |     240 |
| Uzlaşma                            | İlk 3 (sıra ort.)   |           0.1471 |         0.1126 |      0.3202 |           0.0958 |                 0.0000 |     240 |
| Uzlaşma                            | İlk 3, farklı aile  |           0.1864 |         0.1497 |      0.4080 |           0.0042 |                 0.0083 |     240 |
| ASOI                               | Tek model           |           0.2365 |         0.1764 |      0.5950 |           0.0667 |                 0.0000 |     240 |
| ASOI                               | İlk 3 (sıra ort.)   |           0.2220 |         0.1798 |      0.5281 |           0.0458 |                 0.0042 |     240 |
| ASOI                               | İlk 3, farklı aile  |           0.1843 |         0.1489 |      0.3512 |           0.0208 |                 0.0083 |     240 |
| Risk duyarlı min(S,T,B)            | Tek model           |           0.1866 |         0.1502 |      0.4209 |           0.0750 |                 0.0000 |     240 |
| Risk duyarlı min(S,T,B)            | İlk 3 (sıra ort.)   |           0.2131 |         0.1663 |      0.5626 |           0.0083 |                 0.0208 |     240 |
| Risk duyarlı min(S,T,B)            | İlk 3, farklı aile  |           0.2146 |         0.1658 |      0.5657 |           0.0042 |                 0.0125 |     240 |
| Risk duyarlı min(S,T,B,ASOI)       | Tek model           |           0.1802 |         0.1488 |      0.3815 |           0.0833 |                 0.0000 |     240 |
| Risk duyarlı min(S,T,B,ASOI)       | İlk 3 (sıra ort.)   |           0.1873 |         0.1524 |      0.3654 |           0.0125 |                 0.0125 |     240 |
| Risk duyarlı min(S,T,B,ASOI)       | İlk 3, farklı aile  |           0.1967 |         0.1641 |      0.3697 |           0.0083 |                 0.0125 |     240 |
| Topluluk seçicisi (uzlaşma, ilk 3) | Topluluk seçicisi   |           0.1471 |         0.1126 |      0.3202 |           0.0958 |                 0.0000 |     240 |
| Tam topluluk (19 aday)             | 19 adayın sıra ort. |           0.2335 |         0.1698 |      0.5654 |           0.0000 |                 0.0042 |     240 |

Veri seti düzeyinde eşleştirilmiş karşılaştırma (fark = yöntem − sabit IForest; negatif = yöntem daha iyi):

| secici                             | yontem              |   n_veri |   ort_fark |   medyan_fark |   kazanc |   kayip |   wilcoxon_p |
|:-----------------------------------|:--------------------|---------:|-----------:|--------------:|---------:|--------:|-------------:|
| Sabit IForest                      | İlk 3 (sıra ort.)   |       12 |    -0.0020 |       -0.0006 |        9 |       3 |       0.3804 |
| Uzlaşma                            | Tek model           |       12 |    -0.0012 |       -0.0007 |        7 |       5 |       0.6221 |
| Uzlaşma                            | İlk 3 (sıra ort.)   |       12 |     0.0009 |        0.0008 |        6 |       6 |       0.6221 |
| Topluluk seçicisi (uzlaşma, ilk 3) | Topluluk seçicisi   |       12 |     0.0009 |        0.0008 |        6 |       6 |       0.6221 |
| Risk duyarlı min(S,T,B,ASOI)       | Tek model           |       12 |     0.0341 |        0.0092 |        4 |       8 |       0.5693 |
| ASOI                               | İlk 3, farklı aile  |       12 |     0.0382 |        0.0211 |        3 |       9 |       0.0122 |
| Uzlaşma                            | İlk 3, farklı aile  |       12 |     0.0403 |        0.0113 |        3 |       9 |       0.0640 |
| Perini vd. (2020)                  | İlk 3 (sıra ort.)   |       12 |     0.0403 |        0.0174 |        3 |       9 |       0.0923 |
| Risk duyarlı min(S,T,B)            | Tek model           |       12 |     0.0404 |        0.0132 |        4 |       8 |       0.6221 |
| Risk duyarlı min(S,T,B,ASOI)       | İlk 3 (sıra ort.)   |       12 |     0.0412 |        0.0067 |        4 |       8 |       0.4697 |
| Perini vd. (2020)                  | İlk 3, farklı aile  |       12 |     0.0479 |        0.0171 |        3 |       9 |       0.0640 |
| Perini vd. (2020)                  | Tek model           |       12 |     0.0504 |        0.0162 |        5 |       7 |       0.1514 |
| Risk duyarlı min(S,T,B,ASOI)       | İlk 3, farklı aile  |       12 |     0.0506 |        0.0054 |        4 |       8 |       0.3394 |
| Üst sıra uyumu (T)                 | Tek model           |       12 |     0.0564 |        0.0023 |        6 |       6 |       0.5186 |
| Üst sıra uyumu (T)                 | İlk 3 (sıra ort.)   |       12 |     0.0570 |        0.0178 |        3 |       9 |       0.1099 |
| Üst sıra uyumu (T)                 | İlk 3, farklı aile  |       12 |     0.0575 |        0.0169 |        4 |       8 |       0.1514 |
| Risk duyarlı min(S,T,B)            | İlk 3 (sıra ort.)   |       12 |     0.0670 |        0.0317 |        3 |       9 |       0.2661 |
| Risk duyarlı min(S,T,B)            | İlk 3, farklı aile  |       12 |     0.0684 |        0.0287 |        3 |       9 |       0.2036 |
| Kararlılık (S)                     | İlk 3 (sıra ort.)   |       12 |     0.0695 |        0.0264 |        3 |       9 |       0.0161 |
| Kararlılık (S)                     | İlk 3, farklı aile  |       12 |     0.0695 |        0.0252 |        3 |       9 |       0.0161 |
| ASOI                               | İlk 3 (sıra ort.)   |       12 |     0.0759 |        0.0101 |        2 |      10 |       0.0122 |
| Tam topluluk (19 aday)             | 19 adayın sıra ort. |       12 |     0.0873 |        0.0156 |        5 |       7 |       0.2661 |
| Kararlılık (S)                     | Tek model           |       12 |     0.0897 |        0.0263 |        3 |       9 |       0.0425 |
| ASOI                               | Tek model           |       12 |     0.0904 |        0.0190 |        4 |       8 |       0.0522 |
| Gürültü dayanıklılığı (B)          | Tek model           |       12 |     0.0940 |        0.0289 |        3 |       9 |       0.1514 |
| Rastgele                           | Tek model           |       12 |     0.0958 |        0.0352 |        4 |       8 |       0.0923 |
| Gürültü dayanıklılığı (B)          | İlk 3 (sıra ort.)   |       12 |     0.0970 |        0.0262 |        3 |       9 |       0.1294 |
| Rastgele                           | İlk 3, farklı aile  |       12 |     0.1025 |        0.0301 |        3 |       9 |       0.0640 |
| Rastgele                           | İlk 3 (sıra ort.)   |       12 |     0.1034 |        0.0514 |        3 |       9 |       0.0425 |
| Gürültü dayanıklılığı (B)          | İlk 3, farklı aile  |       12 |     0.1126 |        0.0296 |        3 |       9 |       0.1763 |

## Doğal koşul — tumu (16 veri seti, 320 deney)

Seçiciler (Wilcoxon: veri seti düzeyinde, sabit IForest'a karşı):

| secici                             |   ortalama_kayip |   medyan_kayip |   en_iyiyi_bulma |   deney |   wilcoxon_p_vs_iforest |   kazanc_veri |   kayip_veri |
|:-----------------------------------|-----------------:|---------------:|-----------------:|--------:|------------------------:|--------------:|-------------:|
| Sabit IForest                      |           0.1333 |         0.0889 |           0.0969 |     320 |                nan      |             0 |            0 |
| Rastgele                           |           0.2505 |         0.1892 |           0.0531 |     320 |                  0.0250 |             5 |           11 |
| Kararlılık (S)                     |           0.2113 |         0.1780 |           0.0906 |     320 |                  0.0155 |             4 |           12 |
| Perini vd. (2020)                  |           0.1763 |         0.1267 |           0.0969 |     320 |                  0.1754 |             7 |            9 |
| Üst sıra uyumu (T)                 |           0.1856 |         0.1405 |           0.0719 |     320 |                  0.2744 |             8 |            8 |
| Gürültü dayanıklılığı (B)          |           0.2462 |         0.1864 |           0.0344 |     320 |                  0.0739 |             4 |           12 |
| Uzlaşma                            |           0.1363 |         0.0967 |           0.0906 |     320 |                  0.8603 |             9 |            7 |
| ASOI                               |           0.2113 |         0.1615 |           0.0563 |     320 |                  0.0063 |             4 |           12 |
| Risk duyarlı min(S,T,B)            |           0.1986 |         0.1526 |           0.0625 |     320 |                  0.2979 |             5 |           11 |
| Risk duyarlı min(S,T,B,ASOI)       |           0.1737 |         0.1413 |           0.0656 |     320 |                  0.1754 |             4 |           12 |
| Topluluk seçicisi (uzlaşma, ilk 3) |           0.1353 |         0.0950 |           0.0719 |     320 |                  0.4954 |             8 |            8 |
| Tam topluluk (19 aday)             |           0.2446 |         0.1817 |           0.0000 |     320 |                  0.0507 |             6 |           10 |

Bütün topluluk biçimleri:

| secici                             | yontem              |   ortalama_kayip |   medyan_kayip |   p90_kayip |   en_iyiyi_bulma |   en_iyiyi_gecme_orani |   deney |
|:-----------------------------------|:--------------------|-----------------:|---------------:|------------:|-----------------:|-----------------------:|--------:|
| Sabit IForest                      | Tek model           |           0.1333 |         0.0889 |      0.3040 |           0.0969 |                 0.0000 |     320 |
| Sabit IForest                      | İlk 3 (sıra ort.)   |           0.1323 |         0.0944 |      0.2970 |           0.0656 |                 0.0031 |     320 |
| Rastgele                           | Tek model           |           0.2505 |         0.1892 |      0.6133 |           0.0531 |                 0.0000 |     320 |
| Rastgele                           | İlk 3 (sıra ort.)   |           0.2517 |         0.1974 |      0.5541 |           0.0125 |                 0.0063 |     320 |
| Rastgele                           | İlk 3, farklı aile  |           0.2520 |         0.2005 |      0.5367 |           0.0063 |                 0.0031 |     320 |
| Kararlılık (S)                     | Tek model           |           0.2113 |         0.1780 |      0.5109 |           0.0906 |                 0.0000 |     320 |
| Kararlılık (S)                     | İlk 3 (sıra ort.)   |           0.2115 |         0.1703 |      0.4468 |           0.0063 |                 0.0063 |     320 |
| Kararlılık (S)                     | İlk 3, farklı aile  |           0.2087 |         0.1706 |      0.4290 |           0.0063 |                 0.0063 |     320 |
| Perini vd. (2020)                  | Tek model           |           0.1763 |         0.1267 |      0.3940 |           0.0969 |                 0.0000 |     320 |
| Perini vd. (2020)                  | İlk 3 (sıra ort.)   |           0.1920 |         0.1478 |      0.4575 |           0.0156 |                 0.0156 |     320 |
| Perini vd. (2020)                  | İlk 3, farklı aile  |           0.1935 |         0.1522 |      0.4050 |           0.0031 |                 0.0094 |     320 |
| Üst sıra uyumu (T)                 | Tek model           |           0.1856 |         0.1405 |      0.4277 |           0.0719 |                 0.0000 |     320 |
| Üst sıra uyumu (T)                 | İlk 3 (sıra ort.)   |           0.2060 |         0.1627 |      0.4664 |           0.0125 |                 0.0063 |     320 |
| Üst sıra uyumu (T)                 | İlk 3, farklı aile  |           0.1956 |         0.1522 |      0.4095 |           0.0031 |                 0.0094 |     320 |
| Gürültü dayanıklılığı (B)          | Tek model           |           0.2462 |         0.1864 |      0.5639 |           0.0344 |                 0.0000 |     320 |
| Gürültü dayanıklılığı (B)          | İlk 3 (sıra ort.)   |           0.2545 |         0.1927 |      0.6083 |           0.0031 |                 0.0094 |     320 |
| Gürültü dayanıklılığı (B)          | İlk 3, farklı aile  |           0.2646 |         0.2008 |      0.6374 |           0.0000 |                 0.0031 |     320 |
| Uzlaşma                            | Tek model           |           0.1363 |         0.0967 |      0.2994 |           0.0906 |                 0.0000 |     320 |
| Uzlaşma                            | İlk 3 (sıra ort.)   |           0.1353 |         0.0950 |      0.2973 |           0.0719 |                 0.0031 |     320 |
| Uzlaşma                            | İlk 3, farklı aile  |           0.1671 |         0.1221 |      0.3554 |           0.0031 |                 0.0094 |     320 |
| ASOI                               | Tek model           |           0.2113 |         0.1615 |      0.5297 |           0.0563 |                 0.0000 |     320 |
| ASOI                               | İlk 3 (sıra ort.)   |           0.1972 |         0.1535 |      0.4370 |           0.0344 |                 0.0063 |     320 |
| ASOI                               | İlk 3, farklı aile  |           0.1679 |         0.1289 |      0.3432 |           0.0156 |                 0.0125 |     320 |
| Risk duyarlı min(S,T,B)            | Tek model           |           0.1986 |         0.1526 |      0.4942 |           0.0625 |                 0.0000 |     320 |
| Risk duyarlı min(S,T,B)            | İlk 3 (sıra ort.)   |           0.2392 |         0.1803 |      0.5925 |           0.0063 |                 0.0156 |     320 |
| Risk duyarlı min(S,T,B)            | İlk 3, farklı aile  |           0.2288 |         0.1809 |      0.5811 |           0.0031 |                 0.0094 |     320 |
| Risk duyarlı min(S,T,B,ASOI)       | Tek model           |           0.1737 |         0.1413 |      0.3650 |           0.0656 |                 0.0000 |     320 |
| Risk duyarlı min(S,T,B,ASOI)       | İlk 3 (sıra ort.)   |           0.1955 |         0.1538 |      0.4110 |           0.0094 |                 0.0094 |     320 |
| Risk duyarlı min(S,T,B,ASOI)       | İlk 3, farklı aile  |           0.1908 |         0.1506 |      0.3634 |           0.0063 |                 0.0094 |     320 |
| Topluluk seçicisi (uzlaşma, ilk 3) | Topluluk seçicisi   |           0.1353 |         0.0950 |      0.2973 |           0.0719 |                 0.0031 |     320 |
| Tam topluluk (19 aday)             | 19 adayın sıra ort. |           0.2446 |         0.1817 |      0.4918 |           0.0000 |                 0.0031 |     320 |

Veri seti düzeyinde eşleştirilmiş karşılaştırma (fark = yöntem − sabit IForest; negatif = yöntem daha iyi):

| secici                             | yontem              |   n_veri |   ort_fark |   medyan_fark |   kazanc |   kayip |   wilcoxon_p |
|:-----------------------------------|:--------------------|---------:|-----------:|--------------:|---------:|--------:|-------------:|
| Sabit IForest                      | İlk 3 (sıra ort.)   |       16 |    -0.0010 |       -0.0006 |       11 |       5 |       0.5966 |
| Uzlaşma                            | İlk 3 (sıra ort.)   |       16 |     0.0020 |        0.0008 |        8 |       8 |       0.4954 |
| Topluluk seçicisi (uzlaşma, ilk 3) | Topluluk seçicisi   |       16 |     0.0020 |        0.0008 |        8 |       8 |       0.4954 |
| Uzlaşma                            | Tek model           |       16 |     0.0030 |       -0.0007 |        9 |       7 |       0.8603 |
| Uzlaşma                            | İlk 3, farklı aile  |       16 |     0.0338 |        0.0113 |        4 |      12 |       0.0443 |
| ASOI                               | İlk 3, farklı aile  |       16 |     0.0346 |        0.0224 |        4 |      12 |       0.0021 |
| Risk duyarlı min(S,T,B,ASOI)       | Tek model           |       16 |     0.0404 |        0.0117 |        4 |      12 |       0.1754 |
| Perini vd. (2020)                  | Tek model           |       16 |     0.0430 |        0.0159 |        7 |       9 |       0.1754 |
| Üst sıra uyumu (T)                 | Tek model           |       16 |     0.0523 |        0.0029 |        8 |       8 |       0.2744 |
| Risk duyarlı min(S,T,B,ASOI)       | İlk 3, farklı aile  |       16 |     0.0575 |        0.0145 |        5 |      11 |       0.1046 |
| Perini vd. (2020)                  | İlk 3 (sıra ort.)   |       16 |     0.0587 |        0.0272 |        4 |      12 |       0.0214 |
| Perini vd. (2020)                  | İlk 3, farklı aile  |       16 |     0.0602 |        0.0288 |        4 |      12 |       0.0131 |
| Risk duyarlı min(S,T,B,ASOI)       | İlk 3 (sıra ort.)   |       16 |     0.0622 |        0.0119 |        4 |      12 |       0.1046 |
| Üst sıra uyumu (T)                 | İlk 3, farklı aile  |       16 |     0.0623 |        0.0382 |        5 |      11 |       0.0386 |
| ASOI                               | İlk 3 (sıra ort.)   |       16 |     0.0639 |        0.0130 |        3 |      13 |       0.0017 |
| Risk duyarlı min(S,T,B)            | Tek model           |       16 |     0.0653 |        0.0132 |        5 |      11 |       0.2979 |
| Üst sıra uyumu (T)                 | İlk 3 (sıra ort.)   |       16 |     0.0727 |        0.0367 |        4 |      12 |       0.0250 |
| Kararlılık (S)                     | İlk 3, farklı aile  |       16 |     0.0754 |        0.0377 |        4 |      12 |       0.0042 |
| ASOI                               | Tek model           |       16 |     0.0780 |        0.0263 |        4 |      12 |       0.0063 |
| Kararlılık (S)                     | Tek model           |       16 |     0.0780 |        0.0311 |        4 |      12 |       0.0155 |
| Kararlılık (S)                     | İlk 3 (sıra ort.)   |       16 |     0.0782 |        0.0305 |        4 |      12 |       0.0042 |
| Risk duyarlı min(S,T,B)            | İlk 3, farklı aile  |       16 |     0.0955 |        0.0469 |        4 |      12 |       0.0443 |
| Risk duyarlı min(S,T,B)            | İlk 3 (sıra ort.)   |       16 |     0.1059 |        0.0519 |        3 |      13 |       0.0443 |
| Tam topluluk (19 aday)             | 19 adayın sıra ort. |       16 |     0.1113 |        0.0564 |        6 |      10 |       0.0507 |
| Gürültü dayanıklılığı (B)          | Tek model           |       16 |     0.1129 |        0.0289 |        4 |      12 |       0.0739 |
| Rastgele                           | Tek model           |       16 |     0.1172 |        0.0735 |        5 |      11 |       0.0250 |
| Rastgele                           | İlk 3 (sıra ort.)   |       16 |     0.1184 |        0.0833 |        4 |      12 |       0.0092 |
| Rastgele                           | İlk 3, farklı aile  |       16 |     0.1187 |        0.0687 |        4 |      12 |       0.0155 |
| Gürültü dayanıklılığı (B)          | İlk 3 (sıra ort.)   |       16 |     0.1212 |        0.0262 |        5 |      11 |       0.0654 |
| Gürültü dayanıklılığı (B)          | İlk 3, farklı aile  |       16 |     0.1313 |        0.0850 |        4 |      12 |       0.0386 |

## Koşul: kontaminasyon_dengeli (16 veri seti)

Seçim kaybı (önce veri seti içinde, sonra veri setleri üzerinden ortalama):

| secici                             |    0.0 |   0.01 |   0.03 |   0.05 |    0.1 |
|:-----------------------------------|-------:|-------:|-------:|-------:|-------:|
| Sabit IForest                      | 0.2147 | 0.1272 | 0.1288 | 0.1386 | 0.1497 |
| Rastgele                           | 0.1922 | 0.1755 | 0.2002 | 0.2141 | 0.2209 |
| Kararlılık (S)                     | 0.2401 | 0.2103 | 0.2255 | 0.2291 | 0.1970 |
| Perini vd. (2020)                  | 0.1934 | 0.1511 | 0.1662 | 0.1724 | 0.1639 |
| Üst sıra uyumu (T)                 | 0.1814 | 0.1467 | 0.1657 | 0.1659 | 0.1661 |
| Gürültü dayanıklılığı (B)          | 0.2032 | 0.1643 | 0.2059 | 0.2155 | 0.2002 |
| Uzlaşma                            | 0.1846 | 0.1301 | 0.1327 | 0.1451 | 0.1541 |
| ASOI                               | 0.2722 | 0.2256 | 0.2238 | 0.2233 | 0.2152 |
| Risk duyarlı min(S,T,B)            | 0.1856 | 0.1468 | 0.1806 | 0.1789 | 0.1882 |
| Risk duyarlı min(S,T,B,ASOI)       | 0.1698 | 0.1387 | 0.1561 | 0.1552 | 0.1580 |
| Topluluk seçicisi (uzlaşma, ilk 3) | 0.1964 | 0.1232 | 0.1269 | 0.1368 | 0.1501 |
| Tam topluluk (19 aday)             | 0.1534 | 0.1563 | 0.1956 | 0.2169 | 0.2133 |

Topluluk seçicisi − sabit IForest (veri seti düzeyinde Wilcoxon):

|   kosul_deger |   n_veri |   ort_fark |   kazanc |   kayip |   wilcoxon_p |
|--------------:|---------:|-----------:|---------:|--------:|-------------:|
|        0.0000 |  16.0000 |    -0.0183 |  12.0000 |  4.0000 |       0.0214 |
|        0.0100 |  16.0000 |    -0.0041 |  11.0000 |  5.0000 |       0.1754 |
|        0.0300 |  16.0000 |    -0.0019 |  10.0000 |  6.0000 |       0.6322 |
|        0.0500 |  16.0000 |    -0.0018 |   8.0000 |  8.0000 |       0.7820 |
|        0.1000 |  16.0000 |     0.0005 |   9.0000 |  7.0000 |       0.7436 |

## Koşul: ilgisiz (16 veri seti)

Seçim kaybı (önce veri seti içinde, sonra veri setleri üzerinden ortalama):

| secici                             |    0.0 |    0.5 |    1.0 |
|:-----------------------------------|-------:|-------:|-------:|
| Sabit IForest                      | 0.1344 | 0.1426 | 0.1491 |
| Rastgele                           | 0.2637 | 0.2551 | 0.2390 |
| Kararlılık (S)                     | 0.2191 | 0.2121 | 0.2090 |
| Perini vd. (2020)                  | 0.1808 | 0.1897 | 0.1598 |
| Üst sıra uyumu (T)                 | 0.1940 | 0.1922 | 0.1536 |
| Gürültü dayanıklılığı (B)          | 0.2493 | 0.2391 | 0.2301 |
| Uzlaşma                            | 0.1413 | 0.1435 | 0.1521 |
| ASOI                               | 0.2216 | 0.1785 | 0.1649 |
| Risk duyarlı min(S,T,B)            | 0.2070 | 0.1897 | 0.1935 |
| Risk duyarlı min(S,T,B,ASOI)       | 0.1746 | 0.1997 | 0.1893 |
| Topluluk seçicisi (uzlaşma, ilk 3) | 0.1386 | 0.1570 | 0.1621 |
| Tam topluluk (19 aday)             | 0.2515 | 0.2533 | 0.2367 |

Topluluk seçicisi − sabit IForest (veri seti düzeyinde Wilcoxon):

|   kosul_deger |   n_veri |   ort_fark |   kazanc |   kayip |   wilcoxon_p |
|--------------:|---------:|-----------:|---------:|--------:|-------------:|
|        0.0000 |  16.0000 |     0.0042 |   7.0000 |  9.0000 |       0.4037 |
|        0.5000 |  16.0000 |     0.0144 |   7.0000 |  9.0000 |       0.5619 |
|        1.0000 |  16.0000 |     0.0130 |   4.0000 | 12.0000 |       0.2522 |

## Koşul: boyut (5 veri seti)

Seçim kaybı (önce veri seti içinde, sonra veri setleri üzerinden ortalama):

| secici                             |   250.0 |   500.0 |   1000.0 |   2000.0 |   5000.0 |
|:-----------------------------------|--------:|--------:|---------:|---------:|---------:|
| Sabit IForest                      |  0.1073 |  0.1004 |   0.0968 |   0.0797 |   0.1001 |
| Rastgele                           |  0.2139 |  0.2267 |   0.2594 |   0.2603 |   0.2884 |
| Kararlılık (S)                     |  0.1764 |  0.1573 |   0.1568 |   0.1387 |   0.1587 |
| Perini vd. (2020)                  |  0.1533 |  0.1344 |   0.1201 |   0.1213 |   0.1278 |
| Üst sıra uyumu (T)                 |  0.1407 |  0.1121 |   0.1404 |   0.1153 |   0.1469 |
| Gürültü dayanıklılığı (B)          |  0.1752 |  0.2158 |   0.2505 |   0.2383 |   0.2619 |
| Uzlaşma                            |  0.1274 |  0.1163 |   0.1014 |   0.0962 |   0.1097 |
| ASOI                               |  0.1251 |  0.1092 |   0.1374 |   0.1158 |   0.1279 |
| Risk duyarlı min(S,T,B)            |  0.1611 |  0.1850 |   0.1894 |   0.2382 |   0.2679 |
| Risk duyarlı min(S,T,B,ASOI)       |  0.1246 |  0.1503 |   0.1723 |   0.1786 |   0.1767 |
| Topluluk seçicisi (uzlaşma, ilk 3) |  0.1225 |  0.1027 |   0.0955 |   0.0815 |   0.0975 |
| Tam topluluk (19 aday)             |  0.2333 |  0.2544 |   0.2704 |   0.2586 |   0.2725 |

Topluluk seçicisi − sabit IForest (veri seti düzeyinde Wilcoxon):

|   kosul_deger |   n_veri |   ort_fark |   kazanc |   kayip |   wilcoxon_p |
|--------------:|---------:|-----------:|---------:|--------:|-------------:|
|      250.0000 |   5.0000 |     0.0152 |   1.0000 |  4.0000 |       0.4375 |
|      500.0000 |   5.0000 |     0.0023 |   2.0000 |  3.0000 |       0.8125 |
|     1000.0000 |   5.0000 |    -0.0012 |   2.0000 |  3.0000 |       1.0000 |
|     2000.0000 |   5.0000 |     0.0018 |   2.0000 |  3.0000 |       0.8125 |
|     5000.0000 |   5.0000 |    -0.0026 |   3.0000 |  2.0000 |       1.0000 |

## Koşul: boyut_le1000 (14 veri seti)

Seçim kaybı (önce veri seti içinde, sonra veri setleri üzerinden ortalama):

| secici                             |   250.0 |   500.0 |   1000.0 |
|:-----------------------------------|--------:|--------:|---------:|
| Sabit IForest                      |  0.1417 |  0.1438 |   0.1440 |
| Rastgele                           |  0.2110 |  0.2135 |   0.2340 |
| Kararlılık (S)                     |  0.2430 |  0.2278 |   0.2394 |
| Perini vd. (2020)                  |  0.1909 |  0.1817 |   0.1883 |
| Üst sıra uyumu (T)                 |  0.1840 |  0.1615 |   0.1797 |
| Gürültü dayanıklılığı (B)          |  0.2004 |  0.2191 |   0.2415 |
| Uzlaşma                            |  0.1320 |  0.1362 |   0.1432 |
| ASOI                               |  0.2060 |  0.1878 |   0.1936 |
| Risk duyarlı min(S,T,B)            |  0.1849 |  0.1814 |   0.2041 |
| Risk duyarlı min(S,T,B,ASOI)       |  0.1770 |  0.1631 |   0.1818 |
| Topluluk seçicisi (uzlaşma, ilk 3) |  0.1387 |  0.1378 |   0.1428 |
| Tam topluluk (19 aday)             |  0.2144 |  0.2313 |   0.2564 |

Topluluk seçicisi − sabit IForest (veri seti düzeyinde Wilcoxon):

|   kosul_deger |   n_veri |   ort_fark |   kazanc |   kayip |   wilcoxon_p |
|--------------:|---------:|-----------:|---------:|--------:|-------------:|
|      250.0000 |  14.0000 |    -0.0030 |   7.0000 |  7.0000 |       0.6698 |
|      500.0000 |  14.0000 |    -0.0060 |   8.0000 |  6.0000 |       0.5016 |
|     1000.0000 |  14.0000 |    -0.0012 |   6.0000 |  8.0000 |       0.9515 |
