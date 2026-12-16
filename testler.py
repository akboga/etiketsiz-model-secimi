#!/usr/bin/env python3
"""Protokol doğrulama testleri (gerçek veri gerekmez; sentetik veriyle çalışır).
  python testler.py
1) Etiket körlüğü: etiketler karıştırılınca bütün seçici GİRDİLERİ birebir aynı kalmalı.
2) Bölünme: tekrarlı satırlar farklı bölümlere düşmemeli, oranlar ~%80/%10/%10.
3) Skor yönü: bariz aykırı nokta her adayda en yüksek skoru almalı.
"""
import numpy as np, pandas as pd
from veri import bol
from cekirdek import bir_deney
from adaylar import havuz, Uyarlanmis

rng = np.random.default_rng(0)
X = np.r_[rng.normal(size=(950, 5)), rng.normal(4, 1, size=(50, 5))]
X = np.r_[X, X[:30]]                       # 30 birebir tekrar
y = np.r_[np.zeros(950), np.ones(50), np.zeros(30)].astype("int8")

tr, ca, te, _ = bol(X, "sentetik", 1)
print(f"bölünme: {len(tr)/len(X):.3f} / {len(ca)/len(X):.3f} / {len(te)/len(X):.3f}")
assert abs(len(tr) / len(X) - .8) < .02 and abs(len(te) / len(X) - .1) < .02

a = pd.DataFrame(bir_deney(X, y, tr, ca, te, 1, yeniden=2))
y2 = y.copy(); y2[te] = rng.permutation(y2[te])
b = pd.DataFrame(bir_deney(X, y2, tr, ca, te, 1, yeniden=2))
girdi = [c for c in a.columns if c.startswith(("stability", "perini", "robustness", "topk_", "asoi_", "consensus"))]
assert np.allclose(a[girdi].to_numpy(float), b[girdi].to_numpy(float), equal_nan=True)
assert not np.allclose(a["AP"], b["AP"])
print(f"etiket körlüğü: {len(girdi)} gösterge sütunu etiket karıştırmadan etkilenmedi; AP değişti ✓")

Xt = rng.normal(size=(500, 5)); q = np.r_[np.zeros((1, 5)), np.full((1, 5), 8.0)]
for ad, (aile, kur) in havuz(0).items():
    s = Uyarlanmis(kur, Xt).skor(q)
    assert s[1] > s[0], ad
print(f"skor yönü: {len(havuz(0))} adayın hepsinde 'yüksek = anomalik' ✓")
print("TÜM TESTLER GEÇTİ")
