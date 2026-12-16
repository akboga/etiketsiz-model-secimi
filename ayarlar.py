"""Deney protokolünün TÜM sabitleri burada. Doğrulama veri setleri çalıştırılmadan
önce bu dosya DONDURULUR (protokol_dondurma.json'a özet + SHA-256 yazılır).

Gelistirme (pilot) veri setleri: yöntem kararları yalnızca bunlara bakılarak verildi.
Dogrulama veri setleri: kurallar değiştirilmeden bir kez çalıştırılır.
"""

# ---------------------------------------------------------------- veri setleri
GELISTIRME = ["annthyroid", "pendigits", "shuttle", "creditcard"]

DOGRULAMA = ["Ionosphere", "musk", "Cardiotocography", "satellite", "optdigits",
             "thyroid", "Wilt", "PageBlocks", "breastw", "Waveform", "letter", "yeast"]

DOSYALAR = {
    "annthyroid": "2_annthyroid.npz", "pendigits": "28_pendigits.npz",
    "shuttle": "32_shuttle.npz", "creditcard": "creditcard.csv",
    "Ionosphere": "18_Ionosphere.npz", "musk": "25_musk.npz",
    "Cardiotocography": "7_Cardiotocography.npz", "satellite": "30_satellite.npz",
    "optdigits": "26_optdigits.npz", "thyroid": "38_thyroid.npz", "Wilt": "44_Wilt.npz",
    "PageBlocks": "27_PageBlocks.npz", "breastw": "4_breastw.npz",
    "Waveform": "41_Waveform.npz", "letter": "20_letter.npz", "yeast": "47_yeast.npz",
}

# Aynı kök veriden türeyen setler bağımsız kanıt sayılmaz (danışman raporu, Bölüm 5).
# Analizde 'kok' sütunu ile bu setler hariç tutularak duyarlılık analizi yapılır.
KOK_GRUBU = {"thyroid": "uci_thyroid", "annthyroid": "uci_thyroid"}
# Bilinçli olarak alınmayanlar: 13_fraud (creditcard ile aynı kök), 6_cardio
# (Cardiotocography ile aynı kök), 19_landsat ve 31_satimage-2 (satellite ile aynı kök),
# 42_WBC/43_WDBC (breastw ile aynı kök), 23_mammography (etiket sorunu notu).

# ---------------------------------------------------------------- bölünme
ORAN_EGITIM, ORAN_KALIBRASYON, ORAN_TEST = 0.80, 0.10, 0.10
# Credit Card: zamana göre sıralanır, Time sütunu SIRALAMADAN SONRA özelliklerden atılır.

# ---------------------------------------------------------------- deney ölçeği
TOHUMLAR = list(range(1, 21))          # 20 tekrar (danışman: 20–30)
MAKS_EGITIM = 10_000                   # bütün adaylar için ortak üst sınır (hesaplama)
MAKS_KALIBRASYON = 2_000
YENIDEN_EGITIM = 4                     # kararlılık için alt örnek sayısı (I)
ALT_ORNEK_ARALIK = (0.5, 0.9)          # Perini vd.: rastgele yüzde ile alt örnek

HIZLI = dict(TOHUMLAR=list(range(1, 6)), MAKS_EGITIM=3_000, MAKS_KALIBRASYON=1_500,
             YENIDEN_EGITIM=3)

# ---------------------------------------------------------------- göstergeler
# Gerçek anomali oranı bilinmediği için sabit "tahmini üst oran" kullanılır.
# Geliştirme deneylerinde (%1/%3/%5) en düşük kayıp %5'te gözlendiği için %5 seçildi;
# bu karar YALNIZCA geliştirme verisine dayanır ve doğrulamada değiştirilmez.
UST_ORAN = 0.05
UST_ORANLAR_DUYARLILIK = [0.01, 0.03, 0.05, 0.10]
GURULTU_ORANI = 0.03                   # gürültü std = %3 x eğitim IQR
PERINI_PSI = 0.75                      # Perini vd. (2020) önerisi
ASOI_ALFA = 0.5314                     # Mahmud vd. (2026) yayımlanmış ağırlık

# ---------------------------------------------------------------- risk duyarlı kural
# Göstergeler adaylar arasında [0,1] sıra yüzdeliklerine çevrilir, sonra min alınır.
RISK_GOSTERGELERI = ["stability", "topk", "robustness"]
RISK_ESIK = 0.50       # hiçbir aday üç göstergede de üst yarıda değilse kaçın
RISK_FARK = 0.05       # en iyi iki aday arasında fark yoksa (eşitlik) kaçın
VARSAYILAN_MODEL = "iforest_n100"      # kaçınmada dönülecek güçlü temel model

# ---------------------------------------------------------------- kontrollü koşullar
KONTAMINASYON = [0.0, 0.01, 0.03, 0.05, 0.10]
KOSUL_EGITIM_N = 2_000
ILGISIZ_OZELLIK_ORANI = [0.0, 0.5, 1.0]   # özellik sayısının katı kadar U(0,1) gürültü sütunu
EGITIM_BOYUTLARI = [250, 500, 1000, 2000, 5000]
KOSUL_TOHUMLARI = list(range(1, 11))
