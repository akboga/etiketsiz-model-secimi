#!/usr/bin/env python3
"""Çoklu karşılaştırma düzeltmesi (Holm, 1979) — ana ve topluluk analizlerinin üzerine.

Ana analiz (analiz.py) ve topluluk analizi (topluluk_analiz.py) her seçiciyi sabit
IForest ile veri seti düzeyinde Wilcoxon işaretli sıra testiyle karşılaştırır ve
düzeltilmemiş p değerleri verir. Bu betik aynı testleri yeniden hesaplar ve iki
karşılaştırma ailesi için Holm düzeltmesi uygular:

  1. Doğal koşul: bir veri grubunda (doğrulama / tümü) sabit IForest'a karşı yapılan
     bütün seçici karşılaştırmaları bir ailedir (9 seçici + topluluk seçicisi = 10 test).
  2. Kontrollü koşullar: bir seçicinin aynı koşulun farklı düzeylerinde sabit IForest'a
     karşı yapılan karşılaştırmaları bir ailedir (ör. kontaminasyonun 5 düzeyi).

Testler analiz.py ile aynıdır: tohumlar önce veri seti içinde ortalanır, fark = seçici
kaybı − sabit IForest kaybı, iki yönlü Wilcoxon (zero_method="wilcox"), en az 5 veri seti.
Seçim kararları yeniden hesaplanmaz; analiz.py'nin yazdığı secim_kararlari_*.csv dosyaları
okunur. Böylece eşit gösterge değerlerinde (ör. aynı Jaccard değeri) yapılan seçim,
farklı bilgisayarlarda sayıların son basamakta farklı okunmasından etkilenmez.

Kullanım:  python holm_analiz.py
Girdi : sonuclar/analiz/secim_kararlari_*.csv, sonuclar/analiz_topluluk/topluluk_kararlari.csv
Çıktı : sonuclar/analiz_holm/ (holm_dogal.csv, holm_kosullar.csv, OZET_HOLM.md)
"""
from __future__ import annotations
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from secim import SECICILER, ETIKET

KLASOR = Path(__file__).resolve().parent
TOPLULUK = "topluluk"
ETIKET_T = {**ETIKET, TOPLULUK: "Topluluk seçicisi"}
KARSI = [s for s in SECICILER if s != "sabit_iforest"] + [TOPLULUK]
KOSULLAR = [("kontaminasyon_dengeli", ""), ("ilgisiz", ""), ("boyut", ""), ("boyut", "_le1000")]


def holm(p):
    """Holm (1979) adım adım düzeltilmiş p değerleri; NaN değerler aileye katılmaz."""
    p = np.asarray(p, dtype=float)
    out = np.full_like(p, np.nan)
    ok = np.where(np.isfinite(p))[0]
    m = len(ok)
    if m == 0:
        return out
    sira = ok[np.argsort(p[ok], kind="stable")]
    onceki = 0.0
    for j, i in enumerate(sira):
        onceki = max(onceki, min(1.0, (m - j) * p[i]))
        out[i] = onceki
    return out


def test(fark: pd.Series):
    d = fark.dropna()
    sat = dict(n_veri=len(d), ort_fark=d.mean(), kazanc=int((d < -1e-12).sum()),
               kayip=int((d > 1e-12).sum()), p=np.nan)
    if len(d) >= 5 and (d.abs() > 1e-12).any():
        sat["p"] = float(wilcoxon(d, zero_method="wilcox").pvalue)
    return sat


def veri_ortalamalari(sec: pd.DataFrame, top: pd.DataFrame, anahtar):
    """veri x seçici ortalama kayıp tablosu (topluluk seçicisi eklenmiş)."""
    v = sec.groupby(anahtar + ["veri", "secici"])["kayip"].mean().unstack("secici")
    t = top.groupby(anahtar + ["veri"])["kayip"].mean().rename(TOPLULUK)
    return v.join(t, how="left")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cikti", default=str(KLASOR / "sonuclar"))
    a = p.parse_args()
    c = Path(a.cikti)
    hedef = c / "analiz_holm"; hedef.mkdir(parents=True, exist_ok=True)

    tk = pd.read_csv(c / "analiz_topluluk" / "topluluk_kararlari.csv", dtype={"kosul_deger": str})
    tk = tk[tk.secici == TOPLULUK]

    # ---------------- 1. doğal koşul: aile = bir gruptaki 10 karşılaştırma
    sec = pd.read_csv(c / "analiz" / "secim_kararlari_dogal.csv")
    tdog = tk[tk.kosul == "dogal"]
    satir = []
    for grup in ["dogrulama", "tumu"]:
        s = sec if grup == "tumu" else sec[sec.grup == grup]
        t = tdog if grup == "tumu" else tdog[tdog.grup == grup]
        v = veri_ortalamalari(s, t, [])
        aile = []
        for k in KARSI:
            r = test(v[k] - v["sabit_iforest"])
            r.update(grup=grup, secici=k, etiket=ETIKET_T[k])
            aile.append(r)
        ph = holm([r["p"] for r in aile])
        for r, h in zip(aile, ph):
            r["p_holm"] = h
        satir += aile
    hd = pd.DataFrame(satir)[["grup", "secici", "etiket", "n_veri", "ort_fark", "kazanc", "kayip",
                              "p", "p_holm"]]
    hd.to_csv(hedef / "holm_dogal.csv", index=False)

    # ---------------- 2. kontrollü koşullar: aile = bir seçicinin bir koşuldaki düzeyleri
    satir = []
    for kosul, ek in KOSULLAR:
        s = pd.read_csv(c / "analiz" / f"secim_kararlari_{kosul}{ek}.csv", dtype={"kosul_deger": str})
        t = tk[tk.kosul == kosul]
        t = t[t.veri.isin(s.veri.unique())]          # analiz.py'deki kapsam (tam düzeyli setler)
        s = s.assign(kd=s["kosul_deger"].astype(float))
        t = t.assign(kd=t["kosul_deger"].astype(float))
        t = t[t.kd.isin(s.kd.unique())]
        v = veri_ortalamalari(s, t, ["kd"])
        ad = kosul + ek
        for k in KARSI:
            aile = []
            for deger, sub in v.groupby(level="kd"):
                r = test(sub[k] - sub["sabit_iforest"])
                r.update(kosul=ad, kosul_deger=deger, secici=k, etiket=ETIKET_T[k])
                aile.append(r)
            ph = holm([r["p"] for r in aile])
            for r, h in zip(aile, ph):
                r["p_holm"] = h
            satir += aile
    hk = pd.DataFrame(satir)[["kosul", "kosul_deger", "secici", "etiket", "n_veri", "ort_fark",
                              "kazanc", "kayip", "p", "p_holm"]]
    hk.to_csv(hedef / "holm_kosullar.csv", index=False)

    # ---------------- özet
    def md(x):
        return x.drop(columns=["secici"]).to_markdown(index=False, floatfmt=".4f")
    anl = hk[(hk.p < 0.05)]
    metin = ["# Holm düzeltmesi", "",
             "Fark = seçici kaybı − sabit IForest kaybı (negatif = seçici daha iyi). "
             "p: düzeltilmemiş iki yönlü Wilcoxon; p_holm: Holm (1979) düzeltmesi.", "",
             "## Doğal koşul (aile: gruptaki 10 karşılaştırma)", "", md(hd), "",
             "## Kontrollü koşullar — düzeltilmemiş p < 0,05 olan karşılaştırmalar", "",
             md(anl) if len(anl) else "Yok.", "",
             "## Kontrollü koşullar — bütün karşılaştırmalar (aile: bir seçicinin koşul düzeyleri)", "",
             md(hk), ""]
    (hedef / "OZET_HOLM.md").write_text("\n".join(metin), "utf8")
    print("\n".join(metin[:12]))
    print("\nDüzeltilmemiş p<0,05 olan koşul karşılaştırmaları:")
    print(anl.drop(columns=["secici"]).to_string(index=False))


if __name__ == "__main__":
    main()
