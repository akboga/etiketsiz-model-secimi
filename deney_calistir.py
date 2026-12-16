#!/usr/bin/env python3
"""Bütün deneylerin tek giriş noktası.

Örnekler (VSCode terminalinde, bu klasörde):
  python deney_calistir.py --deney dogal --grup gelistirme --hizli
  python deney_calistir.py --deney dogal --grup dogrulama
  python deney_calistir.py --deney kontaminasyon --grup tumu
  python deney_calistir.py --deney ilgisiz --grup tumu
  python deney_calistir.py --deney boyut --grup tumu

Her (veri, koşul, tohum) sonucu ayrı CSV olarak 'sonuclar/parcalar/' altına yazılır.
Yarıda kesilirse aynı komut kaldığı yerden devam eder.
"""
from __future__ import annotations
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse, hashlib, json, platform, sys, time, traceback
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache
from pathlib import Path
import numpy as np
import pandas as pd

import ayarlar as A
from veri import yukle, bol, alt_ornekle
from cekirdek import bir_deney

KLASOR = Path(__file__).resolve().parent


@lru_cache(maxsize=4)
def _veri(ad, kok):
    return yukle(ad, Path(kok))


def _is(ad, grup, deney, deger, tohum, kok, olcek, cikti):
    onek = "kontaminasyonD" if deney == "kontaminasyon" else deney   # v2: dengeli tasarım
    dosya = Path(cikti) / "parcalar" / f"{onek}__{ad}__{deger}__{tohum}.csv"
    if dosya.exists():
        return str(dosya), "atlandi", 0.0
    t0 = time.perf_counter()
    X, y, zaman = _veri(ad, kok)
    tr, ca, te, tur = bol(X, ad, tohum, zaman)
    rng = np.random.default_rng(tohum + 555)
    etiket = dict(veri=ad, grup=grup, kosul=deney, kosul_deger=deger, bolunme=tur,
                  kok=A.KOK_GRUBU.get(ad, ad))

    if deney == "dogal":                      # gerçek, etiketsiz kullanım senaryosu
        tr = alt_ornekle(tr, olcek["MAKS_EGITIM"], rng)
    elif deney == "kontaminasyon":            # etiket YALNIZCA koşulu kurmak için
        # Dengeli tasarım: eğitim boyutu n, EN YÜKSEK oran bile uygulanabilecek şekilde
        # veri seti ve tohum başına bir kez belirlenir ve bütün oranlarda aynı tutulur.
        # Böylece her oran aynı veri setleri ve aynı n üzerinden karşılaştırılır.
        etiket["kosul"] = "kontaminasyon_dengeli"
        nor = rng.permutation(tr[y[tr] == 0]); ano = rng.permutation(tr[y[tr] == 1])
        n = int(min(A.KOSUL_EGITIM_N, len(nor), np.floor(len(ano) / max(A.KONTAMINASYON))))
        if n < 100:
            return _atla(dosya, etiket, tohum, f"dengeli tasarim icin egitim n={n} < 100")
        na = int(round(n * float(deger)))
        tr = np.sort(np.r_[nor[:n - na], ano[:na]])
    elif deney == "ilgisiz":                  # U(0,1) ilgisiz özellik sütunları
        ek = int(round(float(deger) * X.shape[1]))
        tr = alt_ornekle(tr, olcek["MAKS_EGITIM"], rng)
        if ek:
            X = np.hstack([X, np.random.default_rng(tohum + 99).uniform(size=(len(X), ek))])
    elif deney == "boyut":
        n = int(deger)
        if n > len(tr):
            return _atla(dosya, etiket, tohum, f"egitim havuzu {len(tr)} < {n}")
        tr = np.sort(rng.choice(tr, size=n, replace=False))
    else:
        raise ValueError(deney)
    ca = alt_ornekle(ca, olcek["MAKS_KALIBRASYON"], rng)

    satir = bir_deney(X, y, tr, ca, te, tohum, yeniden=olcek["YENIDEN_EGITIM"], etiket=etiket)
    dosya.parent.mkdir(parents=True, exist_ok=True)
    gecici = dosya.with_suffix(".tmp")
    pd.DataFrame(satir).to_csv(gecici, index=False)
    gecici.replace(dosya)
    return str(dosya), "tamam", time.perf_counter() - t0


def _atla(dosya, etiket, tohum, neden):
    f = dosya.parent.parent / "uygulanamayan_kosullar.csv"
    f.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame([dict(**etiket, tohum=tohum, neden=neden)]).to_csv(
        f, mode="a", header=not f.exists(), index=False)
    return str(dosya), "uygulanamaz: " + neden, 0.0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--deney", choices=["dogal", "kontaminasyon", "ilgisiz", "boyut"], default="dogal")
    p.add_argument("--grup", choices=["gelistirme", "dogrulama", "tumu"], default="gelistirme")
    p.add_argument("--veriler", default="", help="virgülle; boşsa gruptaki hepsi")
    p.add_argument("--veri-klasoru", default=str(KLASOR / "veri"))
    p.add_argument("--cikti", default=str(KLASOR / "sonuclar"))
    p.add_argument("--hizli", action="store_true", help="5 tohum, küçük örnek (sunum öncesi)")
    p.add_argument("--tohumlar", default="", help="ör. 1,2,3 (ayarlar.py'yi geçersiz kılar)")
    p.add_argument("--is-parcacigi", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    a = p.parse_args()

    olcek = dict(MAKS_EGITIM=A.MAKS_EGITIM, MAKS_KALIBRASYON=A.MAKS_KALIBRASYON,
                 YENIDEN_EGITIM=A.YENIDEN_EGITIM)
    tohumlar = A.TOHUMLAR if a.deney == "dogal" else A.KOSUL_TOHUMLARI
    if a.hizli:
        olcek.update({k: v for k, v in A.HIZLI.items() if k != "TOHUMLAR"})
        tohumlar = A.HIZLI["TOHUMLAR"] if a.deney == "dogal" else A.KOSUL_TOHUMLARI[:3]
    if a.tohumlar:
        tohumlar = [int(t) for t in a.tohumlar.split(",")]
    if a.hizli:
        a.cikti = str(Path(a.cikti).with_name(Path(a.cikti).name + "_hizli"))

    gruplar = {"gelistirme": A.GELISTIRME, "dogrulama": A.DOGRULAMA}
    secili = a.veriler.split(",") if a.veriler else (
        A.GELISTIRME + A.DOGRULAMA if a.grup == "tumu" else gruplar[a.grup])
    grup_of = {d: ("gelistirme" if d in A.GELISTIRME else "dogrulama") for d in secili}
    eksik = [d for d in secili if not (Path(a.veri_klasoru) / A.DOSYALAR[d]).exists()]
    if eksik:
        print("EKSİK VERİ:", eksik, "\n -> python veri_indir.py  (creditcard.csv elle konmalı)")
        secili = [d for d in secili if d not in eksik]

    if grup_of and "dogrulama" in grup_of.values():
        _protokol_kontrol(Path(a.cikti))

    degerler = {"dogal": ["-"], "kontaminasyon": A.KONTAMINASYON,
                "ilgisiz": A.ILGISIZ_OZELLIK_ORANI, "boyut": A.EGITIM_BOYUTLARI}[a.deney]
    isler = [(d, grup_of[d], a.deney, str(v), t, a.veri_klasoru, olcek, a.cikti)
             for d in secili for v in degerler for t in tohumlar]
    # büyük setleri öne al: paralel kuyrukta en uzun işler beklemesin
    isler.sort(key=lambda j: j[0] not in ("creditcard", "shuttle"))
    Path(a.cikti).mkdir(parents=True, exist_ok=True)
    _ortam(Path(a.cikti), a, olcek, tohumlar, secili)
    print(f"{len(isler)} iş, {a.is_parcacigi} paralel süreç -> {a.cikti}", flush=True)

    t0, bitti = time.perf_counter(), 0
    with ProcessPoolExecutor(max_workers=a.is_parcacigi) as ex:
        fut = {ex.submit(_is, *j): j for j in isler}
        for f in as_completed(fut):
            j = fut[f]; bitti += 1
            try:
                _, durum, sn = f.result()
                print(f"[{bitti}/{len(isler)}] {j[0]:16s} {j[2]}={j[3]:<5s} tohum={j[4]:<3d} "
                      f"{durum} {sn:6.1f}s  (toplam {(time.perf_counter()-t0)/60:.1f} dk)", flush=True)
            except Exception:
                print(f"HATA {j[:5]}\n{traceback.format_exc()}", flush=True)
    print("BİTTİ. Analiz için: python analiz.py --cikti", a.cikti)


def _ortam(cikti, a, olcek, tohumlar, veriler):
    import sklearn, scipy
    from adaylar import PYOD_VAR, havuz
    try:
        import pyod; pv = pyod.__version__
    except Exception:
        pv = None
    bilgi = dict(python=platform.python_version(), platform=platform.platform(),
                 numpy=np.__version__, pandas=pd.__version__, sklearn=sklearn.__version__,
                 scipy=scipy.__version__, pyod=pv, adaylar=list(havuz(0)),
                 ayar=vars(a), olcek=olcek, tohumlar=tohumlar,
                 veri_sha256={d: hashlib.sha256((Path(a.veri_klasoru) / A.DOSYALAR[d]).read_bytes()).hexdigest()
                              for d in veriler})
    (cikti / f"ortam_{a.deney}_{a.grup}.json").write_text(json.dumps(bilgi, ensure_ascii=False, indent=2), "utf8")
    if not PYOD_VAR:
        print("UYARI: PyOD kurulu değil; HBOS/ECOD/COPOD adayları ATLANIYOR. pip install pyod", flush=True)


def _protokol_kontrol(cikti):
    f = KLASOR / "protokol_dondurma.json"
    if not f.exists():
        print("UYARI: Doğrulama verisi çalıştırılıyor ama protokol dondurulmamış.\n"
              "  Önce: python protokol_dondur.py", flush=True)
        return
    kay = json.loads(f.read_text("utf8"))
    simdi = hashlib.sha256((KLASOR / "ayarlar.py").read_bytes()).hexdigest()
    if kay["ayarlar_sha256"] != simdi:
        sys.exit("DURDU: ayarlar.py dondurulduktan sonra değişmiş. Doğrulama geçersiz olur.")
    print("Protokol dondurma kaydı doğrulandı:", kay["tarih"], flush=True)


if __name__ == "__main__":
    main()
