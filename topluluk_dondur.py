#!/usr/bin/env python3
"""Topluluk seçicisinin ek protokolünü dondurur.

topluluk_ayarlar.py, topluluk_skor.py ve topluluk_analiz.py dosyalarının SHA-256 özetlerini
ve dondurma zamanını topluluk_protokol.json dosyasına yazar. topluluk_analiz.py her
çalıştığında bu özetleri yeniden hesaplar; dosyalardan biri değiştiyse uyarı verir.
Ana protokolün (protokol_dondurma.json) değişmediği de ayrıca kontrol edilir.

Kullanım:  python topluluk_dondur.py        (topluluk_skor.py'den ÖNCE, bir kez)
"""
from __future__ import annotations
import hashlib, json, sys
from datetime import datetime, timezone
from pathlib import Path

import topluluk_ayarlar as T

KLASOR = Path(__file__).resolve().parent
DOSYALAR = ["topluluk_ayarlar.py", "topluluk_skor.py", "topluluk_analiz.py"]
HEDEF = KLASOR / "topluluk_protokol.json"


def ozet(dosya: Path) -> str:
    return hashlib.sha256(dosya.read_bytes()).hexdigest()


def ana_protokol_saglam() -> bool:
    """protokol_dondurma.json içindeki her dosya özeti bugünkü dosyayla aynı mı?"""
    f = KLASOR / "protokol_dondurma.json"
    if not f.exists():
        return False
    kayit = json.loads(f.read_text("utf8"))
    return (ozet(KLASOR / "ayarlar.py") == kayit.get("ayarlar_sha256")
            and ozet(KLASOR / "secim.py") == kayit.get("secim_sha256"))


def main():
    if HEDEF.exists() and "--zorla" not in sys.argv:
        print(f"{HEDEF.name} zaten var; ek protokol daha önce dondurulmuş. "
              "Yeniden dondurmak tezde ayrıca açıklanmalıdır (--zorla).")
        return
    kayit = dict(
        aciklama="Topluluk seçicisinin ek protokolü. Ana protokol dondurulduktan ve doğal "
                 "koşuldaki doğrulama sonuçları görüldükten sonra eklenmiştir; kontrollü "
                 "koşullardaki topluluk sonuçları bu dondurmadan sonra hesaplanmıştır.",
        dondurma_zamani_utc=datetime.now(timezone.utc).isoformat(timespec="seconds"),
        kurallar=dict(K=T.TOPLULUK_K, siralama=T.TOPLULUK_SIRALAMA,
                      aile_kisiti=T.TOPLULUK_AILE_KISITI, birlestirme=T.TOPLULUK_BIRLESTIRME),
        sha256={d: ozet(KLASOR / d) for d in DOSYALAR},
        ana_protokol_degismedi=ana_protokol_saglam(),
    )
    HEDEF.write_text(json.dumps(kayit, ensure_ascii=False, indent=2), "utf8")
    print(json.dumps(kayit, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
