# Schedule I Türkçe Yama (Xbox Game Pass / PC)

**Desteklenen oyun sürümü:** `0.4.808.0` (Xbox Game Pass / Microsoft Store, PC)

Oyundaki *Italiano* dil yuvasını Türkçe ile değiştirir ve adını **Türkçe** yapar.
Oyundaki yerelleştirme tablolarının (3000+ satır) tamamı çevrildi.

## Kurulum

1. Oyunu tamamen kapat.
2. [**Releases**](../../releases/latest) sayfasından `Schedule-I-Turkce-Yama-GamePass-v1.zip` dosyasını indir ve zip'i aç.
3. `KUR.bat`, `KALDIR.bat` ve `yama_dosyalari` klasörünü oyunun **Content** klasörüne at
   (içinde `Schedule I.exe` olan klasör; genelde `C:\XboxGames\Schedule I\Content`).
4. `KUR.bat` dosyasına çift tıkla.
5. Oyunda **Ayarlar > Dil > Türkçe** seç (menüde hâlâ *Italiano* yazıyorsa onu seç).

`KUR.bat` orijinal dosyaları `yedek_orijinal` klasörüne yedekler, oyun açıksa veya sürüm 0.4.808.0 değilse kurmaz.

## Kaldırma

Aynı klasörden `KALDIR.bat` çalıştır. Yedek yoksa Xbox uygulamasından oyunu **Onar / Yeniden yükle**.

## Game Pass güncelledikten sonra

Dosyalar sıfırlanır; eski dosyaları tekrar kopyalama (`KUR.bat` zaten kurmaz). Yamayı yeni sürümden yeniden üretmek için:

```
pip install UnityPy
cd araclar
python yama_olustur.py --kur
```

Betik oyunun güncel dosyalarını okur ve yalnızca tablo+id aynı, İngilizce metin değişmemiş satırlara Türkçeyi uygular.
Yeni/değişen satırlar İngilizce kalır. Çeviri verisi `araclar/ceviri.tsv` (tablo, id, ingilizce, turkce) dosyasındadır, düzenlemeye açıktır.

## Bilinen sınırlar

- İtalyanca yuvası kullanılıyor; oyunda İtalyanca seçilemez. Sayı/tarih biçimi İtalyanca kalır.
- Yalnızca dil tabloları çevrildi; sahneye/koda gömülü bazı metinler İngilizce kalabilir.
- Harflerin yerinde kutucuk (□) görünürse sorun yazı tipidir, çeviri değil. Lütfen bildir.

## Not

Resmî olmayan bir hayran çevirisidir; Schedule I ve TVGS ile bağlantısı yoktur.
Paket, oyunun dil paketlerini (yalnızca metni değiştirilmiş hâliyle) içerir.
Hata ve öneriler için [Issues](../../issues).
