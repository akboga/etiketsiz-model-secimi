#!/usr/bin/env python3
"""Geliştirme deneyleri bittikten sonra, doğrulama veri setleri çalıştırılmadan ÖNCE
bir kez çalıştırılır. ayarlar.py'nin SHA-256 özetini ve bütün kural sabitlerini kaydeder.
deney_calistir.py doğrulama grubunda bu özeti kontrol eder."""
import datetime, hashlib, json
from pathlib import Path
import ayarlar as A

K = Path(__file__).resolve().parent
kayit = {
    "tarih": datetime.datetime.now().isoformat(timespec="seconds"),
    "ayarlar_sha256": hashlib.sha256((K / "ayarlar.py").read_bytes()).hexdigest(),
    "secim_sha256": hashlib.sha256((K / "secim.py").read_bytes()).hexdigest(),
    "kurallar": {k: getattr(A, k) for k in ["UST_ORAN", "RISK_GOSTERGELERI", "RISK_ESIK", "RISK_FARK",
                                             "VARSAYILAN_MODEL", "GURULTU_ORANI", "PERINI_PSI",
                                             "ASOI_ALFA", "MAKS_EGITIM", "YENIDEN_EGITIM"]},
    "gelistirme": A.GELISTIRME, "dogrulama": A.DOGRULAMA,
}
f = K / "protokol_dondurma.json"
if f.exists():
    raise SystemExit(f"{f.name} zaten var (dondurma tek seferliktir). Bilerek yenilemek için dosyayı silin.")
f.write_text(json.dumps(kayit, ensure_ascii=False, indent=2), "utf8")
print("Protokol donduruldu:", kayit["tarih"]); print(json.dumps(kayit["kurallar"], ensure_ascii=False, indent=2))
