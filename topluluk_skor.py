#!/usr/bin/env python3
"""Topluluk seçicisi — ADIM 1: bütün deneylerin test skorlarını yeniden üret ve kaydet.

Dondurulmuş dosyalara (ayarlar.py, secim.py, cekirdek.py, deney_calistir.py) DOKUNMAZ;
onları yalnızca içe aktarır. Ana deney her aday için yalnızca AP'yi kaydetmiş, test
skorlarını saklamamıştır. Topluluk seçicisi test skorlarını birleştirdiği için bu betik
ana deneydeki HER parçayı (doğal, kontaminasyon, ilgisiz özellik, eğitim boyutu):
  * deney_calistir._is ile BİREBİR aynı bölünme, aynı rastgele sayı sırası ve aynı
    eğitim kümesiyle kurar,
  * 19 adayı aynı tohumla bir kez eğitir (kararlılık tekrarları gerekmez),
  * test skorlarını float64 olarak sonuclar/topluluk_skorlar_v2/<parça adı>.npz dosyasına yazar,
  * yeniden hesaplanan AP'yi ana deneydeki AP ile karşılaştırarak birebir yeniden
    üretimi DOĞRULAR (sonuclar/topluluk_skorlar_v2/dogrulama_ap.csv).

Kullanım (VSCode terminalinde, bu klasörde):
  python topluluk_skor.py                     # ana deneydeki bütün parçalar (2.209 iş)
  python topluluk_skor.py --kosullar dogal    # yalnızca doğal koşul
Yarıda kesilirse aynı komut kaldığı yerden devam eder.
"""
from __future__ import annotations
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse, time, traceback
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score

import ayarlar as A
from veri import yukle, bol, alt_ornekle
from adaylar import havuz, Uyarlanmis

KLASOR = Path(__file__).resolve().parent
KLASOR_ADI = "topluluk_skorlar_v2"
ONEK_DENEY = {"dogal": "dogal", "kontaminasyonD": "kontaminasyon", "ilgisiz": "ilgisiz",
              "boyut": "boyut"}
OLCEK = dict(MAKS_EGITIM=A.MAKS_EGITIM, MAKS_KALIBRASYON=A.MAKS_KALIBRASYON)


def egitim_kumesi(X, y, tr, deney, deger, tohum):
    """deney_calistir._is içindeki koşul kurulumunun birebir kopyası.
    Rastgele sayı üreticisi aynı tohumla ve aynı çağrı sırasıyla kullanılır."""
    rng = np.random.default_rng(tohum + 555)
    if deney == "dogal":
        tr = alt_ornekle(tr, OLCEK["MAKS_EGITIM"], rng)
    elif deney == "kontaminasyon":
        nor = rng.permutation(tr[y[tr] == 0]); ano = rng.permutation(tr[y[tr] == 1])
        n = int(min(A.KOSUL_EGITIM_N, len(nor), np.floor(len(ano) / max(A.KONTAMINASYON))))
        if n < 100:
            return None, X
        na = int(round(n * float(deger)))
        tr = np.sort(np.r_[nor[:n - na], ano[:na]])
    elif deney == "ilgisiz":
        ek = int(round(float(deger) * X.shape[1]))
        tr = alt_ornekle(tr, OLCEK["MAKS_EGITIM"], rng)
        if ek:
            X = np.hstack([X, np.random.default_rng(tohum + 99).uniform(size=(len(X), ek))])
    elif deney == "boyut":
        n = int(deger)
        if n > len(tr):
            return None, X
        tr = np.sort(rng.choice(tr, size=n, replace=False))
    else:
        raise ValueError(deney)
    return tr, X


def _is(stem, kok, cikti):
    hedef = Path(cikti) / KLASOR_ADI / f"{stem}.npz"
    if hedef.exists():
        return stem, "atlandi", 0.0
    t0 = time.perf_counter()
    onek, ad, deger, tohum = stem.split("__")
    tohum = int(tohum)
    X, y, zaman = yukle(ad, Path(kok))
    tr, ca, te, _ = bol(X, ad, tohum, zaman)
    tr, X = egitim_kumesi(X, y, tr, ONEK_DENEY[onek], deger, tohum)
    if tr is None:
        return stem, "uygulanamaz", 0.0
    H = havuz(tohum)
    adlar = list(H)
    S = np.vstack([np.asarray(Uyarlanmis(H[a][1], X[tr]).skor(X[te]), dtype=np.float64)
                   for a in adlar])
    hedef.parent.mkdir(parents=True, exist_ok=True)
    gecici = hedef.with_name(hedef.stem + "_tmp.npz")
    np.savez_compressed(gecici, skor=S, y=y[te].astype(np.int8), aday=np.array(adlar),
                        aile=np.array([H[a][0] for a in adlar]))
    gecici.replace(hedef)
    return stem, "tamam", time.perf_counter() - t0


def dogrula(cikti: Path):
    """Yeniden hesaplanan AP ile ana deneydeki AP'yi her aday için karşılaştırır."""
    sat = []
    for f in sorted((cikti / KLASOR_ADI).glob("*.npz")):
        csv = cikti / "parcalar" / f"{f.stem}.csv"
        if not csv.exists():
            continue
        z = np.load(f, allow_pickle=False)
        if len(np.unique(z["y"])) < 2:
            continue
        ana = pd.read_csv(csv).set_index("aday")["AP"]
        for i, a in enumerate(z["aday"]):
            if a in ana.index and np.isfinite(ana[a]):
                ap = average_precision_score(z["y"], z["skor"][i])
                sat.append(dict(parca=f.stem, aday=a, AP_ana=ana[a], AP_yeni=ap,
                                fark=abs(ana[a] - ap)))
    d = pd.DataFrame(sat)
    if d.empty:
        print("Doğrulama: karşılaştırılacak satır bulunamadı.")
        return
    d.to_csv(cikti / KLASOR_ADI / "dogrulama_ap.csv", index=False)
    print(f"\nDOĞRULAMA: {d.parca.nunique()} parça, {len(d)} aday-deney karşılaştırıldı. "
          f"En büyük AP farkı = {d.fark.max():.2e}, ortalama = {d.fark.mean():.2e}")
    kotu = d[d.fark > 1e-6]
    if len(kotu):
        print(f"UYARI: {len(kotu)} satırda fark > 1e-6. İlk satırlar:\n{kotu.head(10)}")
    else:
        print("Ana deney birebir yeniden üretildi (bütün farklar < 1e-6).")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--kosullar", default="", help="virgülle: dogal,kontaminasyonD,ilgisiz,boyut")
    p.add_argument("--veriler", default="", help="virgülle; boşsa hepsi")
    p.add_argument("--veri-klasoru", default=str(KLASOR / "veri"))
    p.add_argument("--cikti", default=str(KLASOR / "sonuclar"))
    p.add_argument("--is-parcacigi", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    a = p.parse_args()

    kos = set(a.kosullar.split(",")) if a.kosullar else set(ONEK_DENEY)
    ver = set(a.veriler.split(",")) if a.veriler else None
    stemler = []
    for f in sorted((Path(a.cikti) / "parcalar").glob("*.csv")):
        onek, ad, _, _ = f.stem.split("__")
        if onek in kos and (ver is None or ad in ver):
            stemler.append(f.stem)
    stemler.sort(key=lambda s: ("creditcard" not in s and "shuttle" not in s))
    print(f"{len(stemler)} iş, {a.is_parcacigi} paralel süreç", flush=True)
    t0, bitti = time.perf_counter(), 0
    with ProcessPoolExecutor(max_workers=a.is_parcacigi) as ex:
        fut = {ex.submit(_is, s, a.veri_klasoru, a.cikti): s for s in stemler}
        for f in as_completed(fut):
            s = fut[f]; bitti += 1
            try:
                _, durum, sn = f.result()
                if bitti % 25 == 0 or durum != "atlandi":
                    print(f"[{bitti}/{len(stemler)}] {s:45s} {durum} {sn:6.1f}s "
                          f"(toplam {(time.perf_counter()-t0)/60:.1f} dk)", flush=True)
            except Exception:
                print(f"HATA {s}\n{traceback.format_exc()}", flush=True)
    dogrula(Path(a.cikti))
    print("BİTTİ. Sonraki adım: python topluluk_analiz.py")


if __name__ == "__main__":
    main()
