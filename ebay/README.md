# eBay'de Sıfırdan Satış — Türkiye'den Başlangıç Rehberi

Hedef: hiç satış yapmamış birinin, **barkod okutarak ürün değerlendirip** eBay'de
ilk satışını yapması ve bunu tekrarlanabilir bir düzene çevirmesi.

Araştırma tarihi: **14 Ağustos 2026**. Komisyonlar ve politikalar değişir —
6 ayda bir doğrula.

---

## Önce dürüst tablo: Türkiye'den eBay ne kadar mantıklı?

| Gerçek | Sonuç |
|---|---|
| Alıcıların çoğu ABD/İngiltere'de | Kargo mesafesi uzun, süre uzun |
| 250 g'lık bir paket TR→ABD ≈ **$8-15** | Ucuz ürün satmak matematiksel olarak imkânsız |
| Ödemeler Türkiye'de **Payoneer üzerinden** gider | Ek katman + ek komisyon |
| Yeni hesapta ödemen **21-30 gün** bloke | Sermayen döner sermaye değil, ilk ay kilitli |
| İlk ay limiti **10 ürün / $500** | "Hızlıca çok satış" ilk ay mümkün değil |

**Bunun anlamı:** Amerika'daki gibi "market outlet'inden $2'ye al, $15'e sat"
modeli Türkiye'den çalışmaz — kargo kârı yer. Türkiye'den çalışan model şudur:

> **Hafif (≤500 g), Türkiye'de ucuz, dışarıda pahalı, niş ürün.**

Kargo $10 sabit gider olduğu için ürünün satış fiyatı en az **$25-30** olmalı.
Bu tek cümle, ürün seçiminin %80'idir.

---

## 1. Hafta 0 — Hesap kurulumu (satıştan önce biten işler)

Sırayla, atlama:

1. **eBay hesabı aç** → ebay.com (ebay.de veya ebay.co.uk değil; ABD pazarı en büyüğü).
   Kişisel hesapla başla, sonra "Business" hesaba geçebilirsin.
2. **Kimlik doğrulaması.** Pasaport / kimlik / ehliyet istenir. Adres bilgisi
   faturayla eşleşsin.
3. **Payoneer hesabı aç ve eBay'e bağla.** Türkiye'de eBay ödemeleri için
   Payoneer zorunlu. **Onay 7-15 iş günü sürebilir** — bu yüzden ilk iş bu.
4. **Payoneer'i TL banka hesabına bağla.** Para akışı:
   `Alıcı → eBay → Payoneer → Türk bankası`.
5. **Kargo hesabı aç.** ShipEntegra / Navlungo gibi bir entegratör veya PTT.
   Entegratörler DHL/UPS'in kurumsal indirimli fiyatlarını KOBİ'ye açar.
6. **Seller Hub'ı aç** (ebay.com/sh) — tüm araçlar burada.

⚠️ 3. ve 5. adım gün alır. Bunlar beklerken 2. bölüme geç, boş oturma.

---

## 2. Bilmen gereken 5 sayı

### Komisyonlar

| Kalem | Oran |
|---|---|
| Final Value Fee (çoğu kategori) | **%13,6** (kategoriye göre %12,7-15,3) |
| Sipariş başı sabit ücret | **$0,30** ($10 ve altı) / **$0,40** (üstü) |
| Kur çevrim ücreti | **%3** |
| eBay Store (Basic+) indirimi | ≈ **-%0,9** (aylık ücret var; başta gereksiz) |

Komisyon **ürün fiyatı + alıcının ödediği kargo** üzerinden alınır. Yani
"kargoyu alıcıya yükleyeyim" komisyondan kaçmanı sağlamaz.

### Yeni satıcı kısıtları

- **İlk ay: 10 ürün / $500** — hangisi önce dolarsa o.
- Limit **aylık otomatik** artar; temiz performansla ilk çeyrekte 100+ olur.
- **Ödeme blokajı:** teslimat onayına kadar ya da 21-30 gün. Genelde
  **~90 gün + 25 işlem + $250** sonrası hafifler.

**Nakit akışı sonucu:** İlk ayda kâr çekemezsin. Başlangıç sermayeni
"1-2 ay geri dönmeyecek para" olarak planla.

---

## 3. Kâr formülü — teklif vermeden önce bunu hesapla

```
Net kâr = Satış × (1 − 0,136 − 0,03) − 0,40 − Kargo − Alış
```

Bu repoda hesaplayıcı var:

```bash
python3 ebay/kar_hesapla.py --alis 150 --satis 34.99 --kargo 10 --kur 42
```

Çıktı: net kâr, ROI, marj, başabaş satış fiyatı ve AL/GEÇ kararı.

### Kırmızı çizgiler (bunlara uymayan ürünü alma)

| Kriter | Eşik | Neden |
|---|---|---|
| Ağırlık | **≤ 500 g** | Kargo doğrusal artar |
| Satış fiyatı | **≥ $25** | $10 kargo + %16 komisyonu ancak bu taşır |
| ROI | **≥ %60** | Blokaj + iade riski payı |
| Net kâr | **≥ $8** | Altındaki iş, harcanan zamana değmiyor |
| Sell-through | **≥ %50 / 90 gün** | Satmayan ürün, ölü sermaye |

---

## 4. Barkod okutarak ürün değerlendirme — asıl iş akışı

Önce bir düzeltme: perakende ürünlerde okutacağın şey **QR kod değil, EAN/UPC
barkodu**dur (çizgili olan). eBay uygulaması onu okur.

### Sahada, telefonda, 20 saniyede

1. **eBay uygulaması** → üstteki arama çubuğundaki **kamera ikonuna** bas.
2. Ürünün **barkodunu okut.**
3. Çıkan sonuçlarda önce **"Sold" filtresi** uygula — istenen fiyat değil,
   **gerçekten satılan fiyat** önemlidir. Bu tek alışkanlık, acemi hatalarının
   çoğunu siler.
4. Daha derini için: **Selling → Seller Tools → Product Research (Terapeak)**.
   eBay'in ücretsiz aracı, **3 yıllık gerçek satış verisi** verir:
   ortalama satış fiyatı, satılma oranı (sell-through), mevsimsellik ve
   "Best Offer"da kabul edilen gerçek fiyat.
5. Sayıları hesaplayıcıya gir. **AL** çıkarsa al, **GEÇ** çıkarsa bırak.
   Duyguyla karar verme.

### Barkodla hızlı liste açma

eBay artık "listeleme ekranından direkt barkod" akışını kaldırdı. Güncel yol:

> Arama → barkod okut → doğru ürün kartına gir → sağ üstteki **⋮** →
> **"Sell One Like This"**

eBay katalogdan başlığı, stok fotoğrafını, ürün özelliklerini ve fiyat/kargo
önerisini otomatik doldurur. Kutulu kitap, oyun, plak, elektronik aksesuar gibi
barkodu sağlam ürünlerde bu akış gerçekten hızlıdır (ürün başına ~2 dakika).

**Barkodu olmayan ürünlerde** (vintage, el yapımı, ikinci el parça) barkod işe
yaramaz — orada araç, Terapeak'te **kelimeyle** "Sold" araması yapmaktır.

---

## 5. Ürünü nereden bulacaksın

### İlk 10 ürün: evinden çıkar

Ciddi öneri. İlk ay limiti zaten 10 ürün, ödemen de bloke olacak. Sermayeni
riske atmadan **sistemi öğrenmenin** en ucuz yolu: evdeki satılabilir şeyler.
Amaç kâr değil, **ilk 25 işlemi ve puanı** biriktirmek — blokajı kaldıran şey bu.

### Sonrası: Türkiye'de ucuz, dışarıda pahalı olan

| Kaynak | Ne için |
|---|---|
| Bit pazarı / antikacı (Feriköy, Dolapdere, Horhor) | Vintage, koleksiyon, eski kamera-lens, saat |
| Sahaf ve plakçı (Akmar, Aslıhan, Beyazıt) | Plak, niş kitap, efemera — hafif ve yüksek marjlı |
| Toptancı çarşıları (Kapalıçarşı hanları, Tahtakale) | Gümüş takı, hediyelik, el sanatı |
| Dolap / Letgo / sahibinden | İkinci el marka ürün — **orijinallik riski var, dikkat** |
| Tasfiye / stok fazlası ilanları | Tek kalemde çok adet, aynı listeyi tekrar tekrar aç |
| Yedek parça (otomotiv, elektronik, hobi) | Küçük, ağır olmayan, arayan çok az satıcı var |

📍 **İstanbul'daysan:** adres, gün ve saat düzeyinde saha rehberi →
[ebay/istanbul-tedarik.md](istanbul-tedarik.md)

### Satma

- **Kültür varlığı** (100+ yaşında eser, sikke, arkeolojik obje) — yurt dışına
  çıkarmak **5-12 yıl hapis**. Ayrıntı: [istanbul-tedarik.md](istanbul-tedarik.md#1-kültür-varlığı-ihracatı-suçtur)
- **Replika / marka taklidi** — hesap kapanır, itiraz şansın yok.
- **Sıvı, kozmetik, gıda, batarya** — gümrük ve kargo yasakları.
- **Garantili elektronik cihaz** — iade geldiğinde kargo kârı yer.
- **Ağır ve ucuz her şey.**

---

## 6. Kargo ve mikro ihracat

- **Mikro ihracat (ETGB):** 2026 limiti gönderi başına **600 kg / 30.000 EUR**.
  Bu kapsamda ihracat beyannamesine gerek kalmaz, gümrükçü masrafı düşer ve
  **KDV iadesi** hakkı doğar. eBay satışlarının neredeyse tamamı bu kapsama girer.
- **Yetkili operatörler:** PTT, DHL Express, UPS, FedEx, TNT, Aras.
  **Entegratörler:** ShipEntegra, Navlungo — kurumsal indirimli fiyat verirler.
- **PTT ucuz ama yavaş** (15-30 gün). eBay'de geç teslimat = kötü satıcı
  metriği = arama sıralamasında düşüş. Başta biraz pahalı ama takip numaralı
  ve hızlı seçeneği tercih et.
- **Takip numarası şart.** Numarasız gönderide alıcı "gelmedi" derse parayı
  geri alır ve savunman olmaz.

---

## 7. İlk 30 gün planı

| Hafta | İş |
|---|---|
| 1 | eBay hesabı + kimlik doğrulama, Payoneer başvurusu, kargo hesabı. Terapeak'te günde 30 dk ürün araştırması (satın alma yok). |
| 2 | Evden çıkan **10 ürünü** listele. Fotoğraf: beyaz zemin, 8-12 kare, doğal ışık. Başlıkta 80 karakteri sonuna kadar kullan. |
| 3 | İlk satışlar → **48 saat içinde** kargola, takip numarasını sisteme gir. Alıcı mesajlarına aynı gün dön. |
| 4 | Sonuçları oku: hangi ürün kaç günde satıldı, hangisi hiç görüntülenmedi. Limit artışını kontrol et. İlk **satın alarak** stok kararını şimdi ver — artık veriye dayanıyor. |

**Ay 2-3 hedefi:** 25 işlem + $250 ciro + %98 üzeri pozitif → ödeme blokajı
hafifler, limit artar, asıl iş burada başlar.

---

## 8. Acemi hataları

1. **İstenen fiyata bakmak.** Sadece "Sold" fiyatı gerçektir.
2. **Kargoyu hesaba katmamak.** $10 kargo, $15'lik üründe kâr bırakmaz.
3. **Aynı anda 50 çeşit ürün denemek.** Tek kategoride derinleş — ne aldığını,
   ne kadar ettiğini ezbere bilmen gerekir.
4. **Geç kargolamak.** Satıcı metriği düşer, eBay listeni gömer.
5. **Kâr çekilebilir sanmak.** İlk ay para bloke; ona göre bütçele.
6. **Dropshipping'e kaymak.** Tedarikçiden alıcıya direkt gönderim eBay'de
   politikaya aykırı; hesabı riske atar.

---

## Araçlar

| Araç | Ücret | Ne için |
|---|---|---|
| **eBay uygulaması — barkod tarayıcı** | Ücretsiz | Sahada 20 saniyede değerlendirme |
| **Terapeak / Product Research** (Seller Hub) | Ücretsiz | 3 yıllık gerçek satış verisi, sell-through |
| **`ebay/kar_hesapla.py`** (bu repo) | Ücretsiz | AL/GEÇ kararı, başabaş fiyat |
| eBay Store aboneliği | Aylık | 250+ ürüne çıkınca değerlendir, önce değil |

---

## Kaynaklar

- [eBay Selling Limits 2026](https://nifty.ai/post/ebay-selling-limits) — yeni satıcı limitleri
- [eBay Seller Fees 2026 (Taxomate)](https://taxomate.com/blog/ebay-seller-fees) — komisyon oranları
- [eBay Final Value Fee kategori bazlı (ListingForge)](https://www.listing-forge.com/blog/ebay-final-value-fee)
- [eBay Payments on hold (resmî)](https://export.ebay.com/en/fees-regulations-policies/transactions/payment-holds/) — ödeme blokajı
- [eBay is managing payments (resmî)](https://export.ebay.com/en/fees-and-payments/payments/managed-payments) — Payoneer akışı
- [eBay'de Satış: Türkiye'den mağaza açma (SEO Turuncu)](https://www.seoturuncu.com/ebayde-satis-yapmak-turkiyeden-magaza-acma-2026.html) — Payoneer zorunluluğu
- [Mikro İhracat / ETGB 2026 limitleri](https://ithalatakademi.com/rehberler/mikro-ihracat-etgb-2026-yeni-limit-rehberi)
- [E-ihracat kargo karşılaştırma 2026](https://www.eticaretmerkezim.com/e-ihracat-kargo-fiyatlari-2026-ptt-dhl-ups-karsilastirma-ve-ipuclari/)
- [Terapeak kullanım rehberi](https://underpricedai.com/blog/best-product-research-tools-for-ebay-resellers-in-2026-terapeak-beyond)
- [eBay barkod tarama akışı (eBay Community)](https://community.ebay.com/t5/Ask-a-Mentor/How-do-you-list-items-using-bar-codes/td-p/33863699)
