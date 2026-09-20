# 03 · Ürün Seçimi — Kazanan Ürün Nasıl Bulunur?

**İşin en önemli dokümanı bu. Yanlış ürün seçersen, mükemmel bir mağaza ve
mükemmel bir reklam bile seni kurtarmaz.**

---

## Sana ürün listesi vermeyeceğim. Nedeni şu:

Trend ürünler **6 ayda eskiyor.** Sana bugünün listesini versem, uyguladığında
o ürünler doymuş olur ve binlerce kişi aynı listeyi kullanıyor olur.

**Onun yerine sana avlanmayı öğreteceğim.** Bunu bir kere öğrenirsen, ömür boyu
kendi ürününü bulursun.

---

## Önce: 2026'da hangi kategoriler büyüyor?

Hedef pazarın Amerika ve Avrupa olduğu için veriler oradan:

| Kategori | Durum |
|---|---|
| 🐱 **Evcil hayvan** | En güçlü. Duygusal alım, fiyat pazarlığı yok, tekrar alım yüksek |
| 💄 **Güzellik** | Çok büyük ama rekabet de çok |
| 🏠 **Ev gereçleri** | #CleanTok sayesinde patlıyor |
| 📱 **Teknoloji aksesuarı** | Sürekli talep, ama marka taklidi riski var |
| 🧘 **Wellness / sağlık** | Hızlı büyüyor |

**En önemli kanal bilgisi:**

> **TikTok Shop, ABD'de 2025'te %108 büyüyerek 15,82 milyar dolara ulaştı** —
> ülkenin en hızlı büyüyen e-ticaret kanalı.
>
> **Dönüşüm oranı %4,7** — Instagram Shopping'in (%2,1) **iki katından fazla**,
> Facebook Shops'un (%1,8) neredeyse **üç katı**.

Yani: **TikTok'a odaklan.** Orada satış olasılığın iki-üç kat daha yüksek.

Hedefleyeceğin topluluklar: **#PetTok · #CleanTok · #BeautyTok · #FitTok**

---

## Kazanan ürünün 6 şartı

Bir ürünü değerlendirirken bu 6 soruyu sor:

### 1. 🎬 Videoda çarpıcı mı? (En önemlisi)
15 saniyede "vay be" dedirtiyor mu? Ürünün çalışması **gösterilebiliyor** mu?

- ✅ Tüy toplayıcı rulo — önce/sonra görüntüsü muazzam
- ❌ Düz beyaz tişört — gösterecek bir şey yok

### 2. 🩹 Gerçek bir derde çözüm mü?
İnsanın canını sıkan bir şeyi çözüyor mu?

- ✅ Kedi tüyü her yerde → rulo çözüyor
- ❌ "Güzel duruyor" — yeterli sebep değil

### 3. 💰 3 kat kuralını sağlıyor mu?
**Satış fiyatı, alış fiyatının en az 3 katı olmalı.** Altındaysa reklam parası
kârı yer. $5'a alıp $15'a satacaksın demektir.

### 4. 📦 Kargosu kolay mı?
Hafif, küçük, kırılmaz mı? Ağır ürün kargo parasını, kırılgan ürün hasar
iadesini getirir.

### 5. ↩️ İadesi az mı?
**Beden ve renk sorunu olan üründen kaç.** Giyim ve ayakkabıda iade oranı
korkunçtur. Tek bedenli, tek renkli ürünler çok daha güvenli.

### 6. 🥊 Rakip az mı?
Herkesin sattığı üründe reklam maliyeti tavan yapar. Biraz niş ürün ara.

---

## 💵 Altın fiyat aralığı: $15 – $50

Araştırma net: **$15-50 arası ürünler en yüksek dönüşümü veriyor.**

- **$15 altı:** kâr marjı reklam masrafını karşılamıyor
- **$15-50:** 🎯 insanlar düşünmeden alıyor — **tatlı nokta**
- **$50 üstü:** insanlar araştırmaya başlıyor, dönüşüm düşüyor

---

## Ürün fikirlerini puanla — tahmin etme, hesapla

Sana bir puanlama aracı yazdım. Ürün fikrini girersin, satılır mı söyler.

**Kendi fikrini eklemek için:**

1. `eticaret/data/urun-kriterleri.yaml` dosyasını aç
2. `urunler:` listesinin altına yeni bir madde ekle:
   ```yaml
     - id: benim-urunum
       ad: "Ürünün adı"
       kategori: "Evcil hayvan"
       alis_usd: 5.0          # tedarikçide kaça?
       satis_usd: 24.9        # kaça satacaksın?
       gorsellik: 8           # videoda çarpıcı mı? 1-10
       problem_cozme: 9       # derde çözüm mü? 1-10
       kargo_kolayligi: 9     # hafif/kırılmaz mı? 1-10
       iade_riski: 8          # 10 = iade gelmez, 1 = iade yağar
       rekabet: 6             # 10 = rakip yok, 1 = pazar doymuş
   ```
3. Çalıştır:
   ```bash
   python3 eticaret/scripts/urun-puanla.py
   ```

**Ne göreceksin:** Aşağıdaki tablo kendini yeniden hesaplar ve ürününü
sıraya koyar. Kararı da yazar: ✅ Test et / 🟡 Belki / ❌ Satma.

---

<!-- URUN_TABLO:START -->

### Ürün fikirleri, puan sırasına göre

| # | Ürün | Kategori | Alış | Satış | Kat | Skor | Karar |
|---|------|----------|------|-------|-----|------|-------|
| 1 | **Evcil hayvan tüy toplayıcı rulo** | Evcil hayvan | $4.50 | $24.90 ⭐ | 5.5x | **8.54** | ✅ Test et |
| 2 | **Kedi zihinsel aktivite / yavaş yedirme oyuncağı** | Evcil hayvan | $5.50 | $29.90 ⭐ | 5.4x | **8.21** | ✅ Test et |
| 3 | **Köpek iletişim/eğitim düğme seti** | Evcil hayvan | $11.00 | $44.90 ⭐ | 4.1x | **7.91** | ✅ Test et |
| 4 | **LED ışıklı katlanır makyaj aynası** | Güzellik | $6.00 | $27.90 ⭐ | 4.6x | **6.85** | 🟡 Belki |
| 5 | **Duruş düzeltici sırt bandı** | Wellness | $5.00 | $26.90 ⭐ | 5.4x | **6.84** | 🟡 Belki |
| 6 | **Sensörlü otomatik sabunluk** | Ev gereçleri | $7.00 | $29.90 ⭐ | 4.3x | **6.67** | 🟡 Belki |
| 7 | **Taşınabilir USB şarjlı blender** | Mutfak / wellness | $9.00 | $34.90 ⭐ | 3.9x | **6.64** | 🟡 Belki |
| 8 | **Halka ışıklı telefon tripodu** | Teknoloji aksesuarı | $8.00 | $32.90 ⭐ | 4.1x | **6.32** | 🟡 Belki |

> ⭐ = satış fiyatı tatlı noktada ($15-50) — en yüksek dönüşümün alındığı aralık.
> **Kat** = satış ÷ alış. 3x altı otomatik elenir: reklam masrafı kârı yer.

### Puanların detayı

| # | Ürün | Görsellik | Problem çözme | Kâr marjı | Kargo | İade riski | Rekabet |
|---|------|-----------|---------------|-----------|-------|------------|---------|
| 1 | Evcil hayvan tüy toplayıcı rulo | 9/10 | 9/10 | 9.2/10 | 9/10 | 8/10 | 5/10 |
| 2 | Kedi zihinsel aktivite / yavaş yedirme oyuncağı | 8/10 | 8/10 | 9.1/10 | 8/10 | 9/10 | 7/10 |
| 3 | Köpek iletişim/eğitim düğme seti | 10/10 | 7/10 | 6.8/10 | 7/10 | 8/10 | 8/10 |
| 4 | LED ışıklı katlanır makyaj aynası | 8/10 | 7/10 | 7.7/10 | 6/10 | 6/10 | 4/10 |
| 5 | Duruş düzeltici sırt bandı | 6/10 | 8/10 | 9.0/10 | 9/10 | 3/10 | 3/10 |
| 6 | Sensörlü otomatik sabunluk | 8/10 | 6/10 | 7.1/10 | 7/10 | 6/10 | 4/10 |
| 7 | Taşınabilir USB şarjlı blender | 9/10 | 7/10 | 6.5/10 | 6/10 | 5/10 | 3/10 |
| 8 | Halka ışıklı telefon tripodu | 7/10 | 7/10 | 6.9/10 | 6/10 | 6/10 | 3/10 |

> Tüm sütunlarda **yüksek iyidir**. *İade riski* 10 = iade gelmez, 1 = iade yağar. *Rekabet* 10 = rakip yok, 1 = pazar doymuş.
> **Kâr marjı puanı elle verilmez**, alış/satış fiyatından hesaplanır — insan kendi fikrine iyimser puan verir, kat sayısı yalan söylemez.

### Puanın ağırlıkları

| Boyut | Ağırlık | Neden bu ağırlık |
|-------|---------|------------------|
| gorsellik | 0.25 | reklamın tamamı video; gösterilemeyen ürün satılamaz |
| problem_cozme | 0.20 | derde çözüm olmayan ürün bir kez satılır, tekrar satılmaz |
| kar_marji | 0.20 | 3 kat yoksa reklam masrafı kârı yer |
| kargo_kolayligi | 0.15 | ağır/kırılgan ürün kargo ve hasar iadesiyle kârı bitirir |
| iade_riski | 0.10 | beden ve renk sorunu olan ürün para kaybettirir |
| rekabet | 0.10 | doymuş pazarda reklam maliyeti yeni satıcıyı ezer |

Ağırlıklar `eticaret/data/urun-kriterleri.yaml` içinde. Önceliğin değişirse oradan düzenleyip `python3 eticaret/scripts/urun-puanla.py` çalıştır — tablo kendini günceller.

<!-- URUN_TABLO:END -->

---

## AutoDS'te ürün avlama — adım adım

- [ ] **1.** AutoDS panelinde **Product Research** (Ürün Araştırma) bölümüne gir
- [ ] **2.** Filtreleri ayarla:
  - Fiyat: **$5 – $15** (sen 3 katına satacaksın → $15-45)
  - Sipariş sayısı: **yüksekten düşüğe** sırala
  - Tedarikçi konumu: mümkünse **ABD/AB deposu** (kargo 3-7 gün olur)
- [ ] **3.** İlk 50 ürünü tara. Her birine 6 şart sorusunu sor
- [ ] **4.** Beğendiğin **10 ürünü** bir listeye yaz
- [ ] **5.** Her birini `urun-kriterleri.yaml`'a ekleyip puanlat
- [ ] **6.** En yüksek puanlı **3 ürünü** [rakip analizine](04-rakip-analizi.md) götür

**Ne göreceksin:** AutoDS'te her ürünün yanında sipariş sayısı ve trend grafiği
olur. Sipariş sayısı **artıyorsa** yükselen trend, **düşüyorsa** kaçırdın.

---

## ❌ Bunları SATMA

| Satma | Neden |
|---|---|
| **Marka taklidi** (sahte Nike, Apple vs.) | Yasa dışı. Mağazan kapanır, dava gelir |
| **Giyim ve ayakkabı** | Beden sorunu → iade oranı korkunç |
| **Pil / lityum içeren ürünler** | Kargo kısıtlı, gümrükte takılır |
| **Sıvı, sprey, parfüm** | Uçak kargosunda yasaklı |
| **Gıda takviyesi, vitamin** | Sağlık izni gerekir, ülkeye göre yasak |
| **Kozmetik (kendi markan olarak)** | Türkiye'de **ÜTS/TİTCK bildirimi** zorunlu (5324 s. Kanun) |
| **Elektronik cihaz** | Arıza → iade → kâr biter |
| **Kırılgan ürün** (cam, seramik) | Hasar iadesi |
| **Silah, vape, yetişkin ürünü** | Reklam platformları hesabını kapatır |

---

## ⚠️ En sık yapılan hata

**"Bana güzel geldi" diye ürün seçmek.**

Senin beğenmen önemli değil. Önemli olan:
- Videoda gösterilebiliyor mu?
- Birinin derdini çözüyor mu?
- 3 kat marj var mı?

**Duygu değil, veri.** Bu yüzden puanlama aracını yazdım — kendi fikrine
iyimser puan vermeni engellemek için kâr marjı puanını fiyattan hesaplıyor.

---

## ✅ Bugün ne yapacaksın?

- [ ] Yukarıdaki **6 şartı** bir kâğıda yaz, masana yapıştır
- [ ] **10 ürün fikri** bul (henüz AutoDS hesabın yoksa TikTok'ta "tiktokmademebuyit"
      etiketine bak — bedava fikir deposu)
- [ ] Fikirleri `urun-kriterleri.yaml`'a ekleyip puanlat
- [ ] En iyi 3'ünü seç, [04'e](04-rakip-analizi.md) geç
