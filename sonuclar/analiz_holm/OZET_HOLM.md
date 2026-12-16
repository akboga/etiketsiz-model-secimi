# Holm düzeltmesi

Fark = seçici kaybı − sabit IForest kaybı (negatif = seçici daha iyi). p: düzeltilmemiş iki yönlü Wilcoxon; p_holm: Holm (1979) düzeltmesi.

## Doğal koşul (aile: gruptaki 10 karşılaştırma)

| grup      | etiket                       |   n_veri |   ort_fark |   kazanc |   kayip |      p |   p_holm |
|:----------|:-----------------------------|---------:|-----------:|---------:|--------:|-------:|---------:|
| dogrulama | Rastgele                     |       12 |     0.0958 |        4 |       8 | 0.0923 |   0.7383 |
| dogrulama | Kararlılık (S)               |       12 |     0.0897 |        3 |       9 | 0.0425 |   0.4248 |
| dogrulama | Perini vd. (2020)            |       12 |     0.0504 |        5 |       7 | 0.1514 |   1.0000 |
| dogrulama | Üst sıra uyumu (T)           |       12 |     0.0564 |        6 |       6 | 0.5186 |   1.0000 |
| dogrulama | Gürültü dayanıklılığı (B)    |       12 |     0.0940 |        3 |       9 | 0.1514 |   1.0000 |
| dogrulama | Uzlaşma                      |       12 |    -0.0012 |        7 |       5 | 0.6221 |   1.0000 |
| dogrulama | ASOI                         |       12 |     0.0904 |        4 |       8 | 0.0522 |   0.4702 |
| dogrulama | Risk duyarlı min(S,T,B)      |       12 |     0.0404 |        4 |       8 | 0.6221 |   1.0000 |
| dogrulama | Risk duyarlı min(S,T,B,ASOI) |       12 |     0.0341 |        4 |       8 | 0.5693 |   1.0000 |
| dogrulama | Topluluk seçicisi            |       12 |     0.0009 |        6 |       6 | 0.6221 |   1.0000 |
| tumu      | Rastgele                     |       16 |     0.1172 |        5 |      11 | 0.0250 |   0.1997 |
| tumu      | Kararlılık (S)               |       16 |     0.0780 |        4 |      12 | 0.0155 |   0.1395 |
| tumu      | Perini vd. (2020)            |       16 |     0.0430 |        7 |       9 | 0.1754 |   1.0000 |
| tumu      | Üst sıra uyumu (T)           |       16 |     0.0523 |        8 |       8 | 0.2744 |   1.0000 |
| tumu      | Gürültü dayanıklılığı (B)    |       16 |     0.1129 |        4 |      12 | 0.0739 |   0.5174 |
| tumu      | Uzlaşma                      |       16 |     0.0030 |        9 |       7 | 0.8603 |   1.0000 |
| tumu      | ASOI                         |       16 |     0.0780 |        4 |      12 | 0.0063 |   0.0629 |
| tumu      | Risk duyarlı min(S,T,B)      |       16 |     0.0653 |        5 |      11 | 0.2979 |   1.0000 |
| tumu      | Risk duyarlı min(S,T,B,ASOI) |       16 |     0.0404 |        4 |      12 | 0.1754 |   1.0000 |
| tumu      | Topluluk seçicisi            |       16 |     0.0020 |        8 |       8 | 0.4954 |   1.0000 |

## Kontrollü koşullar — düzeltilmemiş p < 0,05 olan karşılaştırmalar

| kosul                 |   kosul_deger | etiket            |   n_veri |   ort_fark |   kazanc |   kayip |      p |   p_holm |
|:----------------------|--------------:|:------------------|---------:|-----------:|---------:|--------:|-------:|---------:|
| kontaminasyon_dengeli |        0.1000 | Rastgele          |       16 |     0.0713 |        4 |      12 | 0.0443 |   0.2216 |
| kontaminasyon_dengeli |        0.0100 | Kararlılık (S)    |       16 |     0.0830 |        3 |      13 | 0.0063 |   0.0251 |
| kontaminasyon_dengeli |        0.0300 | Kararlılık (S)    |       16 |     0.0967 |        3 |      13 | 0.0027 |   0.0134 |
| kontaminasyon_dengeli |        0.0500 | Kararlılık (S)    |       16 |     0.0906 |        4 |      12 | 0.0335 |   0.1006 |
| kontaminasyon_dengeli |        0.0000 | Uzlaşma           |       16 |    -0.0301 |       12 |       4 | 0.0443 |   0.2216 |
| kontaminasyon_dengeli |        0.0000 | ASOI              |       16 |     0.0574 |        3 |      13 | 0.0250 |   0.0999 |
| kontaminasyon_dengeli |        0.0100 | ASOI              |       16 |     0.0983 |        4 |      12 | 0.0042 |   0.0209 |
| kontaminasyon_dengeli |        0.0300 | ASOI              |       16 |     0.0950 |        5 |      11 | 0.0290 |   0.0999 |
| kontaminasyon_dengeli |        0.0000 | Topluluk seçicisi |       16 |    -0.0183 |       12 |       4 | 0.0214 |   0.1070 |
| ilgisiz               |        0.0000 | Rastgele          |       16 |     0.1293 |        5 |      11 | 0.0214 |   0.0642 |
| ilgisiz               |        0.5000 | Rastgele          |       16 |     0.1125 |        5 |      11 | 0.0335 |   0.0671 |
| ilgisiz               |        0.0000 | Kararlılık (S)    |       16 |     0.0847 |        4 |      12 | 0.0155 |   0.0465 |
| ilgisiz               |        0.0000 | ASOI              |       16 |     0.0872 |        3 |      13 | 0.0131 |   0.0393 |
| ilgisiz               |        0.5000 | ASOI              |       16 |     0.0359 |        5 |      11 | 0.0443 |   0.0886 |
| boyut_le1000          |      250.0000 | Kararlılık (S)    |       14 |     0.1012 |        3 |      11 | 0.0295 |   0.0736 |
| boyut_le1000          |     1000.0000 | Kararlılık (S)    |       14 |     0.0954 |        3 |      11 | 0.0245 |   0.0736 |
| boyut_le1000          |      250.0000 | Perini vd. (2020) |       14 |     0.0492 |        5 |       9 | 0.0494 |   0.1483 |
| boyut_le1000          |     1000.0000 | ASOI              |       14 |     0.0496 |        4 |      10 | 0.0067 |   0.0201 |

## Kontrollü koşullar — bütün karşılaştırmalar (aile: bir seçicinin koşul düzeyleri)

| kosul                 |   kosul_deger | etiket                       |   n_veri |   ort_fark |   kazanc |   kayip |      p |   p_holm |
|:----------------------|--------------:|:-----------------------------|---------:|-----------:|---------:|--------:|-------:|---------:|
| kontaminasyon_dengeli |        0.0000 | Rastgele                     |       16 |    -0.0225 |        9 |       7 | 0.9799 |   0.9799 |
| kontaminasyon_dengeli |        0.0100 | Rastgele                     |       16 |     0.0483 |        6 |      10 | 0.1928 |   0.3892 |
| kontaminasyon_dengeli |        0.0300 | Rastgele                     |       16 |     0.0714 |        6 |      10 | 0.1297 |   0.3892 |
| kontaminasyon_dengeli |        0.0500 | Rastgele                     |       16 |     0.0756 |        5 |      11 | 0.0654 |   0.2616 |
| kontaminasyon_dengeli |        0.1000 | Rastgele                     |       16 |     0.0713 |        4 |      12 | 0.0443 |   0.2216 |
| kontaminasyon_dengeli |        0.0000 | Kararlılık (S)               |       16 |     0.0254 |        4 |      12 | 0.0833 |   0.1308 |
| kontaminasyon_dengeli |        0.0100 | Kararlılık (S)               |       16 |     0.0830 |        3 |      13 | 0.0063 |   0.0251 |
| kontaminasyon_dengeli |        0.0300 | Kararlılık (S)               |       16 |     0.0967 |        3 |      13 | 0.0027 |   0.0134 |
| kontaminasyon_dengeli |        0.0500 | Kararlılık (S)               |       16 |     0.0906 |        4 |      12 | 0.0335 |   0.1006 |
| kontaminasyon_dengeli |        0.1000 | Kararlılık (S)               |       16 |     0.0473 |        5 |      11 | 0.0654 |   0.1308 |
| kontaminasyon_dengeli |        0.0000 | Perini vd. (2020)            |       16 |    -0.0214 |        7 |       9 | 0.3755 |   1.0000 |
| kontaminasyon_dengeli |        0.0100 | Perini vd. (2020)            |       16 |     0.0238 |        7 |       9 | 0.2744 |   1.0000 |
| kontaminasyon_dengeli |        0.0300 | Perini vd. (2020)            |       16 |     0.0374 |        7 |       9 | 0.1439 |   0.7193 |
| kontaminasyon_dengeli |        0.0500 | Perini vd. (2020)            |       16 |     0.0339 |        6 |      10 | 0.2522 |   1.0000 |
| kontaminasyon_dengeli |        0.1000 | Perini vd. (2020)            |       16 |     0.0142 |        6 |      10 | 0.4332 |   1.0000 |
| kontaminasyon_dengeli |        0.0000 | Üst sıra uyumu (T)           |       16 |    -0.0333 |        9 |       7 | 1.0000 |   1.0000 |
| kontaminasyon_dengeli |        0.0100 | Üst sıra uyumu (T)           |       16 |     0.0194 |        7 |       9 | 0.4332 |   1.0000 |
| kontaminasyon_dengeli |        0.0300 | Üst sıra uyumu (T)           |       16 |     0.0370 |        7 |       9 | 0.4332 |   1.0000 |
| kontaminasyon_dengeli |        0.0500 | Üst sıra uyumu (T)           |       16 |     0.0274 |        9 |       7 | 0.8603 |   1.0000 |
| kontaminasyon_dengeli |        0.1000 | Üst sıra uyumu (T)           |       16 |     0.0165 |        9 |       7 | 0.5966 |   1.0000 |
| kontaminasyon_dengeli |        0.0000 | Gürültü dayanıklılığı (B)    |       16 |    -0.0115 |        7 |       9 | 0.8209 |   1.0000 |
| kontaminasyon_dengeli |        0.0100 | Gürültü dayanıklılığı (B)    |       16 |     0.0370 |        6 |      10 | 0.5966 |   1.0000 |
| kontaminasyon_dengeli |        0.0300 | Gürültü dayanıklılığı (B)    |       16 |     0.0772 |        6 |      10 | 0.4332 |   1.0000 |
| kontaminasyon_dengeli |        0.0500 | Gürültü dayanıklılığı (B)    |       16 |     0.0770 |        5 |      11 | 0.3484 |   1.0000 |
| kontaminasyon_dengeli |        0.1000 | Gürültü dayanıklılığı (B)    |       16 |     0.0506 |        5 |      11 | 0.2522 |   1.0000 |
| kontaminasyon_dengeli |        0.0000 | Uzlaşma                      |       16 |    -0.0301 |       12 |       4 | 0.0443 |   0.2216 |
| kontaminasyon_dengeli |        0.0100 | Uzlaşma                      |       16 |     0.0029 |       11 |       5 | 0.3755 |   1.0000 |
| kontaminasyon_dengeli |        0.0300 | Uzlaşma                      |       16 |     0.0039 |        9 |       7 | 0.8209 |   1.0000 |
| kontaminasyon_dengeli |        0.0500 | Uzlaşma                      |       16 |     0.0066 |        8 |       8 | 0.9399 |   1.0000 |
| kontaminasyon_dengeli |        0.1000 | Uzlaşma                      |       16 |     0.0045 |        8 |       8 | 1.0000 |   1.0000 |
| kontaminasyon_dengeli |        0.0000 | ASOI                         |       16 |     0.0574 |        3 |      13 | 0.0250 |   0.0999 |
| kontaminasyon_dengeli |        0.0100 | ASOI                         |       16 |     0.0983 |        4 |      12 | 0.0042 |   0.0209 |
| kontaminasyon_dengeli |        0.0300 | ASOI                         |       16 |     0.0950 |        5 |      11 | 0.0290 |   0.0999 |
| kontaminasyon_dengeli |        0.0500 | ASOI                         |       16 |     0.0848 |        6 |      10 | 0.1439 |   0.1869 |
| kontaminasyon_dengeli |        0.1000 | ASOI                         |       16 |     0.0655 |        5 |      11 | 0.0934 |   0.1869 |
| kontaminasyon_dengeli |        0.0000 | Risk duyarlı min(S,T,B)      |       16 |    -0.0291 |        6 |      10 | 0.8999 |   1.0000 |
| kontaminasyon_dengeli |        0.0100 | Risk duyarlı min(S,T,B)      |       16 |     0.0195 |        6 |      10 | 0.6685 |   1.0000 |
| kontaminasyon_dengeli |        0.0300 | Risk duyarlı min(S,T,B)      |       16 |     0.0518 |        6 |      10 | 0.3755 |   1.0000 |
| kontaminasyon_dengeli |        0.0500 | Risk duyarlı min(S,T,B)      |       16 |     0.0403 |        6 |      10 | 0.4037 |   1.0000 |
| kontaminasyon_dengeli |        0.1000 | Risk duyarlı min(S,T,B)      |       16 |     0.0385 |        6 |      10 | 0.3755 |   1.0000 |
| kontaminasyon_dengeli |        0.0000 | Risk duyarlı min(S,T,B,ASOI) |       16 |    -0.0450 |        9 |       7 | 0.3484 |   1.0000 |
| kontaminasyon_dengeli |        0.0100 | Risk duyarlı min(S,T,B,ASOI) |       16 |     0.0115 |        7 |       9 | 0.8209 |   1.0000 |
| kontaminasyon_dengeli |        0.0300 | Risk duyarlı min(S,T,B,ASOI) |       16 |     0.0274 |        6 |      10 | 0.6322 |   1.0000 |
| kontaminasyon_dengeli |        0.0500 | Risk duyarlı min(S,T,B,ASOI) |       16 |     0.0167 |        6 |      10 | 0.5619 |   1.0000 |
| kontaminasyon_dengeli |        0.1000 | Risk duyarlı min(S,T,B,ASOI) |       16 |     0.0083 |        5 |      11 | 0.4954 |   1.0000 |
| kontaminasyon_dengeli |        0.0000 | Topluluk seçicisi            |       16 |    -0.0183 |       12 |       4 | 0.0214 |   0.1070 |
| kontaminasyon_dengeli |        0.0100 | Topluluk seçicisi            |       16 |    -0.0041 |       11 |       5 | 0.1754 |   0.7014 |
| kontaminasyon_dengeli |        0.0300 | Topluluk seçicisi            |       16 |    -0.0019 |       10 |       6 | 0.6322 |   1.0000 |
| kontaminasyon_dengeli |        0.0500 | Topluluk seçicisi            |       16 |    -0.0018 |        8 |       8 | 0.7820 |   1.0000 |
| kontaminasyon_dengeli |        0.1000 | Topluluk seçicisi            |       16 |     0.0005 |        9 |       7 | 0.7436 |   1.0000 |
| ilgisiz               |        0.0000 | Rastgele                     |       16 |     0.1293 |        5 |      11 | 0.0214 |   0.0642 |
| ilgisiz               |        0.5000 | Rastgele                     |       16 |     0.1125 |        5 |      11 | 0.0335 |   0.0671 |
| ilgisiz               |        1.0000 | Rastgele                     |       16 |     0.0899 |        6 |      10 | 0.0654 |   0.0671 |
| ilgisiz               |        0.0000 | Kararlılık (S)               |       16 |     0.0847 |        4 |      12 | 0.0155 |   0.0465 |
| ilgisiz               |        0.5000 | Kararlılık (S)               |       16 |     0.0695 |        6 |      10 | 0.0654 |   0.1308 |
| ilgisiz               |        1.0000 | Kararlılık (S)               |       16 |     0.0599 |        6 |      10 | 0.0654 |   0.1308 |
| ilgisiz               |        0.0000 | Perini vd. (2020)            |       16 |     0.0464 |        7 |       9 | 0.1439 |   0.4316 |
| ilgisiz               |        0.5000 | Perini vd. (2020)            |       16 |     0.0471 |        7 |       9 | 0.4332 |   0.8664 |
| ilgisiz               |        1.0000 | Perini vd. (2020)            |       16 |     0.0107 |        9 |       7 | 0.9799 |   0.9799 |
| ilgisiz               |        0.0000 | Üst sıra uyumu (T)           |       16 |     0.0596 |        6 |      10 | 0.1439 |   0.4316 |
| ilgisiz               |        0.5000 | Üst sıra uyumu (T)           |       16 |     0.0496 |        8 |       8 | 0.5282 |   1.0000 |
| ilgisiz               |        1.0000 | Üst sıra uyumu (T)           |       16 |     0.0045 |       10 |       6 | 0.8603 |   1.0000 |
| ilgisiz               |        0.0000 | Gürültü dayanıklılığı (B)    |       16 |     0.1149 |        4 |      12 | 0.0739 |   0.2217 |
| ilgisiz               |        0.5000 | Gürültü dayanıklılığı (B)    |       16 |     0.0965 |        4 |      12 | 0.0833 |   0.2217 |
| ilgisiz               |        1.0000 | Gürültü dayanıklılığı (B)    |       16 |     0.0810 |        5 |      11 | 0.0739 |   0.2217 |
| ilgisiz               |        0.0000 | Uzlaşma                      |       16 |     0.0069 |        9 |       7 | 0.8999 |   1.0000 |
| ilgisiz               |        0.5000 | Uzlaşma                      |       16 |     0.0009 |       11 |       5 | 0.3484 |   1.0000 |
| ilgisiz               |        1.0000 | Uzlaşma                      |       16 |     0.0030 |        7 |       9 | 0.7820 |   1.0000 |
| ilgisiz               |        0.0000 | ASOI                         |       16 |     0.0872 |        3 |      13 | 0.0131 |   0.0393 |
| ilgisiz               |        0.5000 | ASOI                         |       16 |     0.0359 |        5 |      11 | 0.0443 |   0.0886 |
| ilgisiz               |        1.0000 | ASOI                         |       16 |     0.0158 |        7 |       9 | 0.4637 |   0.4637 |
| ilgisiz               |        0.0000 | Risk duyarlı min(S,T,B)      |       16 |     0.0726 |        5 |      11 | 0.2312 |   0.6936 |
| ilgisiz               |        0.5000 | Risk duyarlı min(S,T,B)      |       16 |     0.0471 |        6 |      10 | 0.5282 |   1.0000 |
| ilgisiz               |        1.0000 | Risk duyarlı min(S,T,B)      |       16 |     0.0444 |        6 |      10 | 0.5282 |   1.0000 |
| ilgisiz               |        0.0000 | Risk duyarlı min(S,T,B,ASOI) |       16 |     0.0401 |        4 |      12 | 0.1928 |   0.5784 |
| ilgisiz               |        0.5000 | Risk duyarlı min(S,T,B,ASOI) |       16 |     0.0571 |        7 |       9 | 0.5282 |   1.0000 |
| ilgisiz               |        1.0000 | Risk duyarlı min(S,T,B,ASOI) |       16 |     0.0401 |        8 |       8 | 0.7057 |   1.0000 |
| ilgisiz               |        0.0000 | Topluluk seçicisi            |       16 |     0.0042 |        7 |       9 | 0.4037 |   0.8075 |
| ilgisiz               |        0.5000 | Topluluk seçicisi            |       16 |     0.0144 |        7 |       9 | 0.5619 |   0.8075 |
| ilgisiz               |        1.0000 | Topluluk seçicisi            |       16 |     0.0130 |        4 |      12 | 0.2522 |   0.7567 |
| boyut                 |      250.0000 | Rastgele                     |        5 |     0.1066 |        2 |       3 | 0.3125 |   0.6250 |
| boyut                 |      500.0000 | Rastgele                     |        5 |     0.1264 |        2 |       3 | 0.3125 |   0.6250 |
| boyut                 |     1000.0000 | Rastgele                     |        5 |     0.1627 |        1 |       4 | 0.1250 |   0.6250 |
| boyut                 |     2000.0000 | Rastgele                     |        5 |     0.1806 |        1 |       4 | 0.1250 |   0.6250 |
| boyut                 |     5000.0000 | Rastgele                     |        5 |     0.1883 |        1 |       4 | 0.1250 |   0.6250 |
| boyut                 |      250.0000 | Kararlılık (S)               |        5 |     0.0691 |        1 |       4 | 0.1875 |   0.6250 |
| boyut                 |      500.0000 | Kararlılık (S)               |        5 |     0.0569 |        1 |       4 | 0.3125 |   0.6250 |
| boyut                 |     1000.0000 | Kararlılık (S)               |        5 |     0.0601 |        1 |       4 | 0.1875 |   0.6250 |
| boyut                 |     2000.0000 | Kararlılık (S)               |        5 |     0.0589 |        1 |       4 | 0.1250 |   0.6250 |
| boyut                 |     5000.0000 | Kararlılık (S)               |        5 |     0.0586 |        1 |       4 | 0.1250 |   0.6250 |
| boyut                 |      250.0000 | Perini vd. (2020)            |        5 |     0.0460 |        1 |       4 | 0.1875 |   0.9375 |
| boyut                 |      500.0000 | Perini vd. (2020)            |        5 |     0.0340 |        2 |       3 | 0.3125 |   0.9375 |
| boyut                 |     1000.0000 | Perini vd. (2020)            |        5 |     0.0234 |        2 |       3 | 0.6250 |   0.9375 |
| boyut                 |     2000.0000 | Perini vd. (2020)            |        5 |     0.0416 |        1 |       4 | 0.1875 |   0.9375 |
| boyut                 |     5000.0000 | Perini vd. (2020)            |        5 |     0.0277 |        2 |       3 | 0.3125 |   0.9375 |
| boyut                 |      250.0000 | Üst sıra uyumu (T)           |        5 |     0.0334 |        1 |       4 | 0.3125 |   0.7500 |
| boyut                 |      500.0000 | Üst sıra uyumu (T)           |        5 |     0.0117 |        3 |       2 | 1.0000 |   1.0000 |
| boyut                 |     1000.0000 | Üst sıra uyumu (T)           |        5 |     0.0437 |        1 |       4 | 0.1875 |   0.7500 |
| boyut                 |     2000.0000 | Üst sıra uyumu (T)           |        5 |     0.0356 |        1 |       4 | 0.1875 |   0.7500 |
| boyut                 |     5000.0000 | Üst sıra uyumu (T)           |        5 |     0.0468 |        1 |       4 | 0.1250 |   0.6250 |
| boyut                 |      250.0000 | Gürültü dayanıklılığı (B)    |        5 |     0.0679 |        1 |       4 | 0.4375 |   0.9375 |
| boyut                 |      500.0000 | Gürültü dayanıklılığı (B)    |        5 |     0.1155 |        2 |       3 | 0.6250 |   0.9375 |
| boyut                 |     1000.0000 | Gürültü dayanıklılığı (B)    |        5 |     0.1538 |        1 |       4 | 0.3125 |   0.9375 |
| boyut                 |     2000.0000 | Gürültü dayanıklılığı (B)    |        5 |     0.1586 |        1 |       4 | 0.1875 |   0.9375 |
| boyut                 |     5000.0000 | Gürültü dayanıklılığı (B)    |        5 |     0.1618 |        1 |       4 | 0.1875 |   0.9375 |
| boyut                 |      250.0000 | Uzlaşma                      |        5 |     0.0201 |        2 |       3 | 0.6250 |   1.0000 |
| boyut                 |      500.0000 | Uzlaşma                      |        5 |     0.0159 |        0 |       5 | 0.0625 |   0.3125 |
| boyut                 |     1000.0000 | Uzlaşma                      |        5 |     0.0046 |        2 |       3 | 0.8125 |   1.0000 |
| boyut                 |     2000.0000 | Uzlaşma                      |        5 |     0.0165 |        1 |       4 | 0.1875 |   0.7500 |
| boyut                 |     5000.0000 | Uzlaşma                      |        5 |     0.0096 |        3 |       2 | 0.8125 |   1.0000 |
| boyut                 |      250.0000 | ASOI                         |        5 |     0.0178 |        2 |       3 | 0.3125 |   0.6250 |
| boyut                 |      500.0000 | ASOI                         |        5 |     0.0089 |        1 |       4 | 0.4375 |   0.6250 |
| boyut                 |     1000.0000 | ASOI                         |        5 |     0.0407 |        0 |       5 | 0.0625 |   0.3125 |
| boyut                 |     2000.0000 | ASOI                         |        5 |     0.0361 |        0 |       5 | 0.0625 |   0.3125 |
| boyut                 |     5000.0000 | ASOI                         |        5 |     0.0278 |        0 |       5 | 0.0625 |   0.3125 |
| boyut                 |      250.0000 | Risk duyarlı min(S,T,B)      |        5 |     0.0538 |        1 |       4 | 0.6250 |   1.0000 |
| boyut                 |      500.0000 | Risk duyarlı min(S,T,B)      |        5 |     0.0846 |        1 |       4 | 0.4375 |   1.0000 |
| boyut                 |     1000.0000 | Risk duyarlı min(S,T,B)      |        5 |     0.0927 |        1 |       4 | 0.4375 |   1.0000 |
| boyut                 |     2000.0000 | Risk duyarlı min(S,T,B)      |        5 |     0.1585 |        0 |       5 | 0.0625 |   0.3125 |
| boyut                 |     5000.0000 | Risk duyarlı min(S,T,B)      |        5 |     0.1678 |        0 |       5 | 0.0625 |   0.3125 |
| boyut                 |      250.0000 | Risk duyarlı min(S,T,B,ASOI) |        5 |     0.0173 |        1 |       4 | 0.4375 |   1.0000 |
| boyut                 |      500.0000 | Risk duyarlı min(S,T,B,ASOI) |        5 |     0.0499 |        2 |       3 | 0.8125 |   1.0000 |
| boyut                 |     1000.0000 | Risk duyarlı min(S,T,B,ASOI) |        5 |     0.0755 |        2 |       3 | 0.6250 |   1.0000 |
| boyut                 |     2000.0000 | Risk duyarlı min(S,T,B,ASOI) |        5 |     0.0989 |        1 |       4 | 0.1875 |   0.9375 |
| boyut                 |     5000.0000 | Risk duyarlı min(S,T,B,ASOI) |        5 |     0.0766 |        1 |       4 | 0.1875 |   0.9375 |
| boyut                 |      250.0000 | Topluluk seçicisi            |        5 |     0.0152 |        1 |       4 | 0.4375 |   1.0000 |
| boyut                 |      500.0000 | Topluluk seçicisi            |        5 |     0.0023 |        2 |       3 | 0.8125 |   1.0000 |
| boyut                 |     1000.0000 | Topluluk seçicisi            |        5 |    -0.0012 |        2 |       3 | 1.0000 |   1.0000 |
| boyut                 |     2000.0000 | Topluluk seçicisi            |        5 |     0.0018 |        2 |       3 | 0.8125 |   1.0000 |
| boyut                 |     5000.0000 | Topluluk seçicisi            |        5 |    -0.0026 |        3 |       2 | 1.0000 |   1.0000 |
| boyut_le1000          |      250.0000 | Rastgele                     |       14 |     0.0693 |        7 |       7 | 0.4263 |   0.5352 |
| boyut_le1000          |      500.0000 | Rastgele                     |       14 |     0.0697 |        6 |       8 | 0.2676 |   0.5352 |
| boyut_le1000          |     1000.0000 | Rastgele                     |       14 |     0.0900 |        5 |       9 | 0.0906 |   0.2717 |
| boyut_le1000          |      250.0000 | Kararlılık (S)               |       14 |     0.1012 |        3 |      11 | 0.0295 |   0.0736 |
| boyut_le1000          |      500.0000 | Kararlılık (S)               |       14 |     0.0841 |        4 |      10 | 0.0785 |   0.0785 |
| boyut_le1000          |     1000.0000 | Kararlılık (S)               |       14 |     0.0954 |        3 |      11 | 0.0245 |   0.0736 |
| boyut_le1000          |      250.0000 | Perini vd. (2020)            |       14 |     0.0492 |        5 |       9 | 0.0494 |   0.1483 |
| boyut_le1000          |      500.0000 | Perini vd. (2020)            |       14 |     0.0379 |        6 |       8 | 0.2412 |   0.4824 |
| boyut_le1000          |     1000.0000 | Perini vd. (2020)            |       14 |     0.0443 |        6 |       8 | 0.3258 |   0.4824 |
| boyut_le1000          |      250.0000 | Üst sıra uyumu (T)           |       14 |     0.0423 |        4 |      10 | 0.2166 |   0.6497 |
| boyut_le1000          |      500.0000 | Üst sıra uyumu (T)           |       14 |     0.0177 |        8 |       6 | 1.0000 |   1.0000 |
| boyut_le1000          |     1000.0000 | Üst sıra uyumu (T)           |       14 |     0.0357 |        5 |       9 | 0.3258 |   0.6516 |
| boyut_le1000          |      250.0000 | Gürültü dayanıklılığı (B)    |       14 |     0.0587 |        4 |      10 | 0.3575 |   0.7151 |
| boyut_le1000          |      500.0000 | Gürültü dayanıklılığı (B)    |       14 |     0.0754 |        7 |       7 | 0.5830 |   0.7151 |
| boyut_le1000          |     1000.0000 | Gürültü dayanıklılığı (B)    |       14 |     0.0975 |        4 |      10 | 0.1726 |   0.5178 |
| boyut_le1000          |      250.0000 | Uzlaşma                      |       14 |    -0.0097 |        7 |       7 | 0.5416 |   1.0000 |
| boyut_le1000          |      500.0000 | Uzlaşma                      |       14 |    -0.0076 |        8 |       6 | 0.6257 |   1.0000 |
| boyut_le1000          |     1000.0000 | Uzlaşma                      |       14 |    -0.0008 |        8 |       6 | 1.0000 |   1.0000 |
| boyut_le1000          |      250.0000 | ASOI                         |       14 |     0.0643 |        5 |       9 | 0.0580 |   0.1160 |
| boyut_le1000          |      500.0000 | ASOI                         |       14 |     0.0440 |        4 |      10 | 0.0676 |   0.1160 |
| boyut_le1000          |     1000.0000 | ASOI                         |       14 |     0.0496 |        4 |      10 | 0.0067 |   0.0201 |
| boyut_le1000          |      250.0000 | Risk duyarlı min(S,T,B)      |       14 |     0.0432 |        4 |      10 | 0.4631 |   1.0000 |
| boyut_le1000          |      500.0000 | Risk duyarlı min(S,T,B)      |       14 |     0.0376 |        4 |      10 | 0.4631 |   1.0000 |
| boyut_le1000          |     1000.0000 | Risk duyarlı min(S,T,B)      |       14 |     0.0601 |        6 |       8 | 0.3910 |   1.0000 |
| boyut_le1000          |      250.0000 | Risk duyarlı min(S,T,B,ASOI) |       14 |     0.0353 |        5 |       9 | 0.6257 |   1.0000 |
| boyut_le1000          |      500.0000 | Risk duyarlı min(S,T,B,ASOI) |       14 |     0.0194 |        6 |       8 | 1.0000 |   1.0000 |
| boyut_le1000          |     1000.0000 | Risk duyarlı min(S,T,B,ASOI) |       14 |     0.0378 |        5 |       9 | 0.5416 |   1.0000 |
| boyut_le1000          |      250.0000 | Topluluk seçicisi            |       14 |    -0.0030 |        7 |       7 | 0.6698 |   1.0000 |
| boyut_le1000          |      500.0000 | Topluluk seçicisi            |       14 |    -0.0060 |        8 |       6 | 0.5016 |   1.0000 |
| boyut_le1000          |     1000.0000 | Topluluk seçicisi            |       14 |    -0.0012 |        6 |       8 | 0.9515 |   1.0000 |
