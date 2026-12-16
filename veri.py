"""Veri okuma ve %80/%10/%10 bölünme. Etiketler bölünmeye GİRMEZ."""
from __future__ import annotations
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

import ayarlar as A


def yukle(ad: str, kok: Path):
    """X, y ve (Credit Card için) zaman sırası döndürür.

    Credit Card'da Time sütunu yalnızca sıralama anahtarıdır; modele verilmez.
    Zamana göre bölünmede test kayıtlarının Time değerleri eğitim aralığının
    dışında kaldığı için bu sütun özellik olarak kullanılırsa her test kaydı
    yapay olarak 'olağan dışı' görünür.
    """
    yol = Path(kok) / A.DOSYALAR[ad]
    if not yol.exists():
        raise FileNotFoundError(f"{yol} yok. Önce: python veri_indir.py")
    zaman = None
    if ad == "creditcard":
        d = pd.read_csv(yol)
        y = d.pop("Class").to_numpy("int8")
        zaman = d.pop("Time").to_numpy("float64")
        X = d.to_numpy("float64")
    else:
        with np.load(yol, allow_pickle=False) as z:
            X = z["X"].astype("float64")
            y = z["y"].astype("int8").ravel()
    if not np.isfinite(X).all():
        raise ValueError(f"{ad}: sonlu olmayan değer var")
    if set(np.unique(y)) != {0, 1}:
        raise ValueError(f"{ad}: etiketler 0/1 değil")
    return X, y, zaman


def grup_anahtari(X):
    return pd.util.hash_pandas_object(pd.DataFrame(X), index=False).to_numpy("uint64")


def bol(X, ad: str, tohum: int, zaman=None):
    """Yaklaşık %80/%10/%10. Birebir aynı özellik vektörleri aynı bölümde kalır."""
    g = grup_anahtari(X)
    if ad == "creditcard":
        sira = np.argsort(zaman, kind="stable")
        n = len(sira)
        t, c = int(n * A.ORAN_EGITIM), int(n * (A.ORAN_EGITIM + A.ORAN_KALIBRASYON))
        tr, ca, te = sira[:t], sira[t:c], sira[c:]
        # sınır aşan tekrarlar: daha eski bölümdeki kopya çıkarılır
        tr = tr[~np.isin(g[tr], np.unique(g[np.r_[ca, te]]))]
        ca = ca[~np.isin(g[ca], np.unique(g[te]))]
        tur = "zamana_gore"
    else:
        dis = GroupShuffleSplit(1, test_size=A.ORAN_TEST, random_state=tohum)
        trca, te = next(dis.split(X, groups=g))
        ic_oran = A.ORAN_KALIBRASYON / (A.ORAN_EGITIM + A.ORAN_KALIBRASYON)
        ic = GroupShuffleSplit(1, test_size=ic_oran, random_state=tohum + 101)
        a, b = next(ic.split(X[trca], groups=g[trca]))
        tr, ca = trca[a], trca[b]
        tur = "gruplu"
    tr, ca, te = np.sort(tr), np.sort(ca), np.sort(te)
    for p, q in [(tr, ca), (tr, te), (ca, te)]:
        assert not set(g[p]) & set(g[q]), "tekrar sızıntısı"
    return tr, ca, te, tur


def alt_ornekle(idx, n_maks, rng):
    if n_maks and len(idx) > n_maks:
        return np.sort(rng.choice(idx, size=n_maks, replace=False))
    return idx
