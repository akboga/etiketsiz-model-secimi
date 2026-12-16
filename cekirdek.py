"""Tek bir (veri seti, tohum, koşul) deneyi.

Akış: (1) adaylar yalnızca X_egitim ile uyarlanır, (2) bütün göstergeler etiketsiz
kalibrasyon kümesinde hesaplanır, (3) EN SON test etiketleriyle AP/ROC-AUC yazılır.
Seçiciler bu satırlardan secim.py içinde hesaplanır; seçici girdilerinde AP yoktur.
"""
from __future__ import annotations
import time
import numpy as np
from sklearn.metrics import average_precision_score, roc_auc_score

import ayarlar as A
from adaylar import havuz, Uyarlanmis, PYOD_VAR
from gostergeler import (kararlilik, ust_uyum, dayaniklilik, perini_kararlilik,
                         asoi, uzlasma)


def bir_deney(X, y, tr, ca, te, tohum, *, yeniden=A.YENIDEN_EGITIM, etiket=None):
    """X: tüm veri (ham), tr/ca/te: indeksler. y yalnızca son adımda kullanılır."""
    etiket = etiket or {}
    rng = np.random.default_rng(tohum * 7919 + 11)
    Xtr, Xca, Xte = X[tr], X[ca], X[te]
    H = havuz(tohum)
    aileler = {a: H[a][0] for a in H}

    # Bütün adaylar için ORTAK alt örnekler ve ORTAK gürültü (eşleştirilmiş karşılaştırma)
    alt = [rng.choice(len(Xtr), size=max(20, int(rng.uniform(*A.ALT_ORNEK_ARALIK) * len(Xtr))),
                      replace=False) for _ in range(yeniden)]
    iqr = np.subtract(*np.percentile(Xtr, [75, 25], axis=0))
    gurultu = rng.normal(0.0, 1.0, size=Xca.shape) * (A.GURULTU_ORANI * iqr)

    satirlar, cal_skor, test_skor = [], {}, {}
    Xca_olcekli = None
    for ad, (aile, kurucu) in H.items():
        t0 = time.perf_counter()
        m = Uyarlanmis(kurucu, Xtr)
        if Xca_olcekli is None:   # RobustScaler adaydan bağımsız: aynı ölçekli kalibrasyon
            Xca_olcekli = m.olcek.transform(Xca)
        s_ca = m.skor(Xca)
        s_te = m.skor(Xte)
        s_gu = m.skor(Xca + gurultu)
        tekrar = []
        for i, idx in enumerate(alt):
            Hi = havuz(tohum * 100 + i + 1)
            tekrar.append(Uyarlanmis(Hi[ad][1], Xtr[idx]).skor(Xca))
        r = dict(aday=ad, aile=aile,
                 stability=kararlilik(tekrar),
                 perini=perini_kararlilik(tekrar, A.UST_ORAN, A.PERINI_PSI),
                 robustness=dayaniklilik(s_ca, s_gu))
        for q in A.UST_ORANLAR_DUYARLILIK:
            r[f"topk_{q}"] = ust_uyum(tekrar, q)
            k = max(1, int(np.ceil(q * len(s_ca))))
            yhat = np.zeros(len(s_ca), dtype=np.int8)
            yhat[np.argsort(s_ca, kind="stable")[-k:]] = 1
            r[f"asoi_{q}"] = asoi(Xca_olcekli, yhat, A.ASOI_ALFA)
        r["sure_sn"] = round(time.perf_counter() - t0, 3)
        cal_skor[ad], test_skor[ad] = s_ca, s_te
        satirlar.append(r)

    uz = uzlasma(cal_skor, aileler)
    # ---- ETİKETLERE İLK ERİŞİM: bütün seçici girdileri hesaplandıktan sonra
    yte = y[te]
    iki_sinif = len(np.unique(yte)) == 2
    for r in satirlar:
        r["consensus"] = uz[r["aday"]]
        s = test_skor[r["aday"]]
        r["AP"] = float(average_precision_score(yte, s)) if iki_sinif else np.nan
        r["ROC_AUC"] = float(roc_auc_score(yte, s)) if iki_sinif else np.nan
        r.update(tohum=tohum, egitim_n=len(tr), kalibrasyon_n=len(ca), test_n=len(te),
                 test_anomali_denetim=int(yte.sum()), egitim_anomali_denetim=int(y[tr].sum()),
                 test_anomali_orani=float(yte.mean()), pyod=PYOD_VAR, havuz_boyu=len(H), **etiket)
    return satirlar
