"""Topluluk seçicisinin EK PROTOKOLÜ. Bu dosya topluluk_dondur.py ile dondurulur.

Neden ayrı bir protokol?
  Topluluk (ensemble) seçicisi, ana protokol (ayarlar.py) dondurulup doğal koşuldaki
  doğrulama sonuçları görüldükten SONRA danışman önerisiyle eklenmiştir. Ana protokol
  değiştirilmemiştir. Topluluk seçicisinin bütün tasarım kararları aşağıda sabitlenmiş
  ve kontrollü koşullarda (kontaminasyon, ilgisiz özellik, eğitim boyutu) topluluk
  sonuçları hesaplanmadan ÖNCE dondurulmuştur.

Kararların dayanağı:
  * K = 3 ve sıra ortalaması: danışman önerisi ("seçicinin ilk üç adayını birleştir").
  * Hangi sıralamanın kullanılacağı: ana protokoldeki ilkeyle aynı biçimde YALNIZCA
    geliştirme setlerine (doğal koşul, 4 set x 20 tohum) bakılarak seçilmiştir. Etiketsiz
    göstergeye dayanan 8 sıralama x 2 topluluk biçimi (16 seçenek) arasında geliştirme
    ortalama kaybı en düşük olan "uzlaşma, ilk 3, aile kısıtı yok" seçeneğidir (0,0999).
    Varsayılan IForest'ın kendi varyantlarından oluşan topluluk etiketsiz gösterge
    kullanmadığı için bu seçimin dışında tutulmuş, ayrı bir sabit referans olarak raporlanır.
  * Doğal koşuldaki doğrulama sonuçları bu karardan önce keşifsel olarak görülmüştür;
    tezde bu durum açıkça belirtilir. Kontrollü koşullardaki sonuçlar ise ilk kez bu
    dondurmadan sonra hesaplanır.
"""

TOPLULUK_K = 3                       # birleştirilecek aday sayısı
TOPLULUK_SIRALAMA = "uzlasma"        # adayları sıralayan etiketsiz gösterge (secim.py adı)
TOPLULUK_AILE_KISITI = False         # True: her aileden en fazla bir aday
TOPLULUK_BIRLESTIRME = "sira_ortalamasi"   # test skorları sıra yüzdeliğine çevrilip ortalanır

# Karşılaştırmada raporlanan ek topluluklar (seçici sayılmaz, bağlam içindir)
EK_TOPLULUKLAR = ["her_secici_ilk3", "her_secici_ilk3_aile", "tam_topluluk_19",
                  "iforest_varyantlari_ilk3"]
