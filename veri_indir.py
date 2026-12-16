#!/usr/bin/env python3
"""ADBench 'Classical' .npz dosyalarını veri/ klasörüne indirir (Han vd., 2022).
creditcard.csv ADBench'te yoktur; elle veri/ içine konur.

macOS'ta python.org Python'u sertifika deposu olmadan geldiği için urllib
'CERTIFICATE_VERIFY_FAILED' verebilir. Bu yüzden önce sistemin curl aracı
(macOS anahtar zincirini kullanır) denenir, olmazsa certifi ile urllib."""
import hashlib, shutil, ssl, subprocess, sys, urllib.request
from pathlib import Path
import numpy as np
import ayarlar as A

URL = "https://raw.githubusercontent.com/Minqi824/ADBench/main/adbench/datasets/Classical/"
hedef = Path(__file__).resolve().parent / "veri"
hedef.mkdir(exist_ok=True)


def indir(url, yol):
    if shutil.which("curl"):
        r = subprocess.run(["curl", "-fsSL", "--retry", "3", "-o", str(yol), url],
                           capture_output=True, text=True)
        if r.returncode == 0:
            return
        hata = r.stderr.strip()
    else:
        hata = "curl yok"
    try:
        import certifi
        ctx = ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(url, context=ctx, timeout=60) as r, open(yol, "wb") as f:
            f.write(r.read())
    except Exception as e:
        raise RuntimeError(f"curl: {hata} | urllib: {e}")


for ad, dosya in A.DOSYALAR.items():
    if not dosya.endswith(".npz"):
        continue
    yol = hedef / dosya
    if yol.exists():
        print(f"var     {dosya}"); continue
    try:
        indir(URL + dosya, yol)
        with np.load(yol) as z:              # bozuk/yarım indirme kontrolü
            n, d = z["X"].shape
        print(f"indi    {dosya:28s} {n:>7} kayıt, {d:>3} özellik  "
              f"sha256={hashlib.sha256(yol.read_bytes()).hexdigest()[:12]}")
    except Exception as e:
        yol.unlink(missing_ok=True)
        print(f"HATA    {dosya}: {e}", file=sys.stderr)
if not (hedef / "creditcard.csv").exists():
    print("\nNOT: veri/creditcard.csv eksik -> eski veri klasörünüzden kopyalayın.")
