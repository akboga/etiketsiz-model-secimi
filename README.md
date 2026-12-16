# Tablosal Verilerde Gözetimsiz Anomali Tespiti İçin Güvenilirlik Temelli Model Seçimi

Bu depo, Isparta Süleyman Demirel Üniversitesi Fen Bilimleri Enstitüsü Bilgisayar Mühendisliği
Anabilim Dalı'nda hazırlanan yüksek lisans tezinin deney yazılımını, dondurulmuş protokol
kayıtlarını ve sonuç dosyalarını içerir.

- **Yazar:** Halil İbrahim Akboğa
- **Danışman:** Dr. Öğr. Üyesi Turgay Aydoğan

*English summary:* Code, frozen protocol records and results of an M.Sc. thesis that evaluates
label-free reliability indicators (rank stability, top-rank agreement, noise robustness,
family-balanced consensus, ASOI) for unsupervised outlier model selection on 16 tabular
datasets, 19 candidate detectors and 2,209 experiments, against a default Isolation Forest.

## Çalışmanın özeti

Gözetimsiz anomali tespitinde etiket bulunmadığı için hangi algoritmanın kullanılacağına
doğrudan karar verilemez. Bu çalışmada yalnızca hedef veri setindeki etiketsiz bilgiyle
hesaplanan güvenilirlik göstergelerinin, varsayılan ayarlı Isolation Forest'tan daha iyi
model seçip seçemediği sınanmıştır.

| Öğe | Değer |
|---|---|
| Veri setleri | 16 (4 geliştirme + 12 doğrulama); 15'i ADBench, 1'i Credit Card |
| Aday modeller | 19 aday, 8 aile (IForest, LOF, KNN, OCSVM, PCA, HBOS, ECOD, COPOD) |
| Bölünme | ~%80 eğitim / %10 etiketsiz kalibrasyon / %10 test; gruplu, Credit Card'da kronolojik |
| Seçiciler | Sabit IForest, rastgele, 6 tek göstergeli seçici, 2 risk duyarlı seçici, topluluk seçicisi |
| Koşullar | Doğal (20 tohum), kontaminasyon, ilgisiz özellik, eğitim boyutu (10 tohum) |
| Deney sayısı | 2.209 |
| Ölçüt | Ortalama kesinlik (AP) ve seçim kaybı; veri seti düzeyinde Wilcoxon + Holm |

## Klasör yapısı

| Dosya / klasör | İçerik |
|---|---|
| `ayarlar.py` | Protokolün bütün sabitleri (dondurulmuş) |
| `veri.py` | Veri okuma ve %80/%10/%10 gruplu bölünme |
| `adaylar.py` | 19 aday model |
| `gostergeler.py` | Etiketsiz güvenilirlik göstergeleri |
| `cekirdek.py` | Tek bir deneyin akışı (etiketlere en son erişilir) |
| `secim.py` | Seçici kuralları (dondurulmuş) |
| `deney_calistir.py` | Deneyleri paralel çalıştırır |
| `protokol_dondur.py`, `protokol_dondurma.json` | Ana protokolün SHA-256 kaydı (28.11.2026) |
| `analiz.py` | Tablolar, istatistikler ve şekiller |
| `topluluk_*.py`, `topluluk_protokol.json` | Topluluk seçicisi ve ek protokolü (14.12.2026) |
| `holm_analiz.py` | Çoklu karşılaştırma için Holm düzeltmesi |
| `testler.py` | Protokol testleri |
| `sonuclar/parcalar/` | Her deneyin aday düzeyindeki ham ölçümleri (2.209 dosya) |
| `sonuclar/analiz/` | Ana analiz çıktıları (`OZET.md`) |
| `sonuclar/analiz_topluluk/` | Topluluk seçicisi çıktıları (`OZET_TOPLULUK.md`) |
| `sonuclar/analiz_holm/` | Holm düzeltmeli p değerleri (`OZET_HOLM.md`) |
| `sonuclar/ortam_*.json` | Yazılım sürümleri ve veri dosyalarının SHA-256 özetleri |

## Kurulum ve veri

Python 3.13 ile denenmiştir (`requirements.txt`).

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python veri_indir.py          # 15 ADBench .npz dosyasını veri/ klasörüne indirir
```

Credit Card veri seti ADBench'te bulunmadığı için ayrıca indirilmelidir: Kaggle'daki
"Credit Card Fraud Detection" veri seti (Dal Pozzolo vd., 2015) `creditcard.csv` adıyla
`veri/` klasörüne konur. Veri dosyaları lisans ve boyut nedeniyle depoya eklenmemiştir;
kullanılan dosyaların SHA-256 özetleri `sonuclar/ortam_*.json` içindedir.

## Deneyleri yeniden üretme

```bash
python testler.py
python deney_calistir.py --deney dogal --grup gelistirme
python protokol_dondur.py                                 # yalnızca bir kez
python deney_calistir.py --deney dogal --grup dogrulama
python deney_calistir.py --deney kontaminasyon --grup tumu
python deney_calistir.py --deney ilgisiz --grup tumu
python deney_calistir.py --deney boyut --grup tumu
python analiz.py
# Topluluk seçicisi (ek protokol)
python topluluk_dondur.py                                 # yalnızca bir kez
python topluluk_skor.py
python topluluk_analiz.py
# Çoklu karşılaştırma düzeltmesi
python holm_analiz.py
```

VS Code kullanıcıları aynı adımları **Terminal › Run Task…** menüsünden çalıştırabilir.
Yarıda kesilen çalıştırmalar aynı komutla kaldığı yerden sürer.

`topluluk_skor.py`, ana deneydeki 2.209 deneyin test puanlarını bağımsız olarak yeniden
üretir ve her adayın AP değerini ana deneyle karşılaştırır. Tezde kullanılan sonuçlarda
41.971 aday sonucunun tamamı birebir aynı çıkmıştır (en büyük fark 0).

## Protokol ve tasarım kararları

- **Dondurma:** Seçme kuralları dört geliştirme veri setinde belirlenmiş, `ayarlar.py` ve
  `secim.py` dosyalarının SHA-256 özetleri doğrulama setleri çalıştırılmadan önce
  `protokol_dondurma.json` dosyasına yazılmıştır. `deney_calistir.py` doğrulama grubunda bu
  özetleri denetler.
- **Dondurulmuş değerler:** tahmini üst oran %5 (geliştirme setlerinde %1/%3/%5 arasından),
  risk eşiği 0,50, fark eşiği 0,05, kaçınmada varsayılan model `iforest_n100`.
- **Etiket kullanımı:** Gerçek anomali oranı hiçbir göstergeye girdi değildir; Perini vd.
  (2020) ölçütündeki γ da sabit %5'tir. Kontaminasyon koşulunda etiketler yalnızca eğitim
  kümesini kurmak için kullanılır.
- **Credit Card:** Zamana göre bölünür; `Time` sütunu yalnızca sıralama için kullanılır ve
  modele verilmez.
- **Uzlaşma:** Aile dengelidir; çok varyantlı ailelerin uzlaşmayı yapay olarak artırması önlenir.
- **Risk duyarlı kural:** Göstergeler adaylar arasında sıra yüzdeliğine çevrilir, en küçüğü alınır.
- **Topluluk seçicisi:** Ana protokolden sonra eklenmiştir; kuralları `topluluk_ayarlar.py`
  içindedir ve kontrollü koşullardaki topluluk sonuçları hesaplanmadan önce dondurulmuştur.
  Doğal koşuldaki doğrulama sonuçları keşifsel olarak değerlendirilmelidir.
- **Eşitlikler:** Bir göstergede birden fazla aday aynı en yüksek değeri aldığında havuzdaki
  sırada önce gelen seçilir. `holm_analiz.py` seçimleri yeniden hesaplamaz,
  `analiz.py`'nin yazdığı kararları okur; böylece bütün tablolar aynı kararlara dayanır.
- **Dışarıda bırakılan ADBench setleri:** Aynı kaynak veriden türetilmiş sürümler
  (fraud, cardio, landsat, satimage-2, WBC, WDBC) alınmamıştır.

## Atıf

Bu depodaki yazılımı veya sonuçları kullanırsanız lütfen tezi kaynak gösteriniz:

> Akboğa, H. İ. (2026). *Tablosal verilerde gözetimsiz anomali tespiti için güvenilirlik
> temelli model seçimi* [Yüksek lisans tezi, Isparta Süleyman Demirel Üniversitesi].

## Lisans

Kod MIT lisansıyla paylaşılmıştır (`LICENSE`). Veri setleri kendi kaynaklarının
lisanslarına tabidir.
