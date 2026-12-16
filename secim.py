"""Etiketsiz seçiciler. Girdi: bir deneyin aday satırları. AP yalnızca kayıp hesabında."""
from __future__ import annotations
import numpy as np
import pandas as pd
from scipy.stats import rankdata

import ayarlar as A

SECICILER = ["sabit_iforest", "rastgele", "kararlilik", "perini", "ust_uyum",
             "dayaniklilik", "uzlasma", "asoi", "risk_min", "risk_min_asoi"]
ETIKET = {"sabit_iforest": "Sabit IForest", "rastgele": "Rastgele", "kararlilik": "Kararlılık (S)",
          "perini": "Perini vd. (2020)", "ust_uyum": "Üst sıra uyumu (T)",
          "dayaniklilik": "Gürültü dayanıklılığı (B)", "uzlasma": "Uzlaşma",
          "asoi": "ASOI", "risk_min": "Risk duyarlı min(S,T,B)",
          "risk_min_asoi": "Risk duyarlı min(S,T,B,ASOI)"}


def _yuzdelik(v):
    v = np.asarray(v, dtype=float)
    v = np.where(np.isfinite(v), v, -np.inf)
    return (rankdata(v, method="average") - 1) / max(1, len(v) - 1)


def _risk(g, kolonlar):
    """Göstergeler adaylar arasında sıra yüzdeliğine çevrilir; Q = min.
    Önceki sürümde ham değerlerin min'i alınıyordu; S ve B ~0.98 iken T 0.6–1.0
    aralığında olduğundan kural fiilen yalnızca T'ye indirgeniyordu."""
    Q = np.min(np.vstack([_yuzdelik(g[k]) for k in kolonlar]), axis=0)
    sira = np.argsort(-Q, kind="stable")
    en, iki = Q[sira[0]], Q[sira[1]]
    kacin = (en < A.RISK_ESIK) or (en - iki < A.RISK_FARK)
    sec = A.VARSAYILAN_MODEL if kacin else g["aday"].iloc[sira[0]]
    return sec, bool(kacin), float(en), float(en - iki)


def secimleri_hesapla(g: pd.DataFrame, ust_oran=A.UST_ORAN, tohum=0):
    g = g.reset_index(drop=True)
    tk, ao = f"topk_{ust_oran}", f"asoi_{ust_oran}"
    sonuc = {}
    sonuc["sabit_iforest"] = (A.VARSAYILAN_MODEL, False)
    rng = np.random.default_rng(10_000 + int(tohum))
    sonuc["rastgele"] = (g["aday"].iloc[rng.integers(len(g))], False)
    for s, k in [("kararlilik", "stability"), ("perini", "perini"), ("ust_uyum", tk),
                 ("dayaniklilik", "robustness"), ("uzlasma", "consensus"), ("asoi", ao)]:
        v = g[k].to_numpy(float)
        sonuc[s] = (g["aday"].iloc[int(np.nanargmax(v))], False)
    for s, kol in [("risk_min", ["stability", tk, "robustness"]),
                   ("risk_min_asoi", ["stability", tk, "robustness", ao])]:
        sec, kacin, q, fark = _risk(g, kol)
        sonuc[s] = (sec, kacin)
    ap = dict(zip(g["aday"], g["AP"]))
    en_iyi = g["aday"].iloc[int(np.nanargmax(g["AP"].to_numpy(float)))]
    satir = []
    for s in SECICILER:
        m, kacin = sonuc[s]
        satir.append(dict(secici=s, secilen=m, kacinma=kacin, secilen_AP=ap[m],
                          oracle_aday=en_iyi, oracle_AP=ap[en_iyi],
                          kayip=ap[en_iyi] - ap[m], en_iyiyi_buldu=float(np.isclose(ap[m], ap[en_iyi]))))
    return satir


def tum_secimler(df: pd.DataFrame, ust_oran=A.UST_ORAN,
                 anahtar=("veri", "grup", "kosul", "kosul_deger", "tohum")):
    anahtar = [k for k in anahtar if k in df.columns]
    out = []
    for key, g in df.groupby(anahtar, sort=False):
        if g["AP"].isna().all():
            continue
        for r in secimleri_hesapla(g, ust_oran, tohum=g["tohum"].iloc[0]):
            r.update(dict(zip(anahtar, key if isinstance(key, tuple) else (key,))))
            out.append(r)
    return pd.DataFrame(out)
