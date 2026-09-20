# 06 · AutoDS Kurulumu — Ürünleri Ekle

**Senin seçtiğin araç bu. Şimdi kuruyoruz.**

Tahmini süre: **2-3 saat**

---

## Hangi planı alacaksın?

AutoDS'in Shopify için planları:

| Plan | Fiyat | Ürün limiti | Kime uygun |
|---|---|---|---|
| **Deneme** | **$0.99** | 3 gün, tam özellik | 🟢 **Buradan başla** |
| **Import** | $26.90/ay | 200 ürün | 🟢 **Yeni başlayan için yeterli** |
| Starter | $39.90/ay | 500 ürün | Büyüyünce |
| Advanced | $66.90/ay | 1000+ ürün | Çok sonra |

> 💡 **Yıllık ödemede ~%25 indirim var** — ama önce aylık dene, işin
> yürüyeceğinden emin ol. Sonra yıllığa geç.

**Senin planın:** Önce **$0.99 deneme**, sonra **Import ($26.90/ay)**.
200 ürün limiti sana fazlasıyla yeter — zaten 5-10 üründen fazlasıyla
uğraşmayacaksın.

---

## Adım 1 — Hesap aç

- [ ] **1.1** 🔗 **[autods.com](https://www.autods.com)** adresine git
- [ ] **1.2** **Start Free Trial** / **Get Started** butonuna bas
- [ ] **1.3** E-posta ve şifre ile kaydol
- [ ] **1.4** Satış kanalı sorulduğunda **Shopify** seç
- [ ] **1.5** $0.99'luk denemeyi başlat

**Ne göreceksin:** AutoDS kontrol paneli. Sol menüde "Products",
"Orders", "Product Research" gibi bölümler olur.

---

## Adım 2 — Shopify'a bağla

- [ ] **2.1** AutoDS panelinde **Add Store** / **Connect Store** bölümüne git
- [ ] **2.2** **Shopify** seç
- [ ] **2.3** Shopify mağaza adresini yaz (örn. `magazam.myshopify.com`)
- [ ] **2.4** Açılan Shopify sayfasında **Install** / **Yükle** de
- [ ] **2.5** İzinleri onayla

**Ne göreceksin:** AutoDS panelinde mağazan "Connected" (Bağlandı) olarak
yeşil görünür. Artık iki sistem konuşuyor.

> ⚠️ Bağlanmadıysa: Shopify'da **Settings → Apps** bölümüne bakıp
> AutoDS'in yüklü olduğunu kontrol et.

---

## Adım 3 — Fiyatlandırma kuralını kur ⚠️ EN ÖNEMLİ AYAR

Bu ayar, her ürünün satış fiyatını otomatik belirler. **Yanlış kurarsan
zarar edersin.**

- [ ] **3.1** **Settings** → **Pricing** (Fiyatlandırma) bölümüne git
- [ ] **3.2** Kural tipini **Multiply** (Çarp) olarak seç
- [ ] **3.3** Çarpanı **3.0** yap → alış fiyatının 3 katı
- [ ] **3.4** Kaydet

**Neden 3 kat?** Hatırla:

```
  Satış $24.90
  − Tedarikçi   $4.50
  − Shopify %2  $0.50
  − POS %1.79   $0.45
  − İade payı   $1.47
  ────────────────────
  = $17.99  ← reklam buradan çıkacak
  − Reklam      $8.00
  ────────────────────
  = $9.99 kâr
```

3 katın altında bu hesap tutmaz.

> 💡 Emin olmak için: `python3 eticaret/scripts/kar-hesapla.py --alis 4.5 --satis 24.9`

---

## Adım 4 — Ürün bul ve ekle

- [ ] **4.1** **Product Research** (Ürün Araştırma) bölümüne gir
- [ ] **4.2** Filtreleri ayarla:
  - Fiyat: **$5 – $15**
  - Sırala: **sipariş sayısına göre, çoktan aza**
  - Tedarikçi konumu: mümkünse **US / EU warehouse**
- [ ] **4.3** [03'te seçtiğin ürünleri](03-urun-secimi.md) ara
- [ ] **4.4** Beğendiğin ürünün üstündeki **Import** (İçe Aktar) butonuna bas
- [ ] **4.5** İçe aktarma ekranında düzenle:
  - **Başlık:** Çince/bozuk İngilizce olanları düzelt. Kısa ve net yaz
  - **Resimler:** Kötü olanları sil, en iyi 4-6 taneyi bırak
  - **Açıklama:** Kendi cümlelerinle yaz — kopyala yapıştır yapma
  - **Fiyat:** 3 kat kuralı otomatik uygulanmış olmalı, kontrol et
- [ ] **4.6** **Import to Store** (Mağazaya Aktar)

**Ne göreceksin:** Ürün birkaç saniye içinde Shopify mağazanda belirir.

> 🎯 **Kaç ürün eklemelisin?** Başlangıçta **3-5 ürün yeter.** 200 ürün
> eklemek acemi hatasıdır — hiçbirine düzgün reklam veremezsin.

---

## Adım 5 — Otomasyonu aç

- [ ] **5.1** **Settings** → **Automation** bölümüne git
- [ ] **5.2** Şunları **aç**:

| Ayar | Ne yapar |
|---|---|
| **Auto Order Fulfillment** | Sipariş gelince tedarikçiden otomatik satın alır |
| **Stock Monitoring** | Tedarikçide ürün biterse sitenden kaldırır |
| **Price Monitoring** | Tedarikçi zam yaparsa senin fiyatını günceller |
| **Auto Tracking Update** | Kargo takip numarasını müşteriye yollar |

> ⚠️ **Auto Order Fulfillment'ı açarken dikkat:** Ödeme yöntemini
> doğru kurduğundan emin ol. Yanlış kartla otomatik alım yapmaya
> çalışırsa siparişler takılır.

---

## Adım 6 — Kargo süresini ayarla

- [ ] **6.1** Her ürünün tedarikçi kargo süresine bak
- [ ] **6.2** Shopify'da ürün açıklamasına **açıkça yaz:**
      *"📦 Teslimat: 10-20 iş günü"*
- [ ] **6.3** [Kargo politikası sayfanı](05-shopify-kurulumu.md) da güncelle

**Neden bu kadar üstüne düşüyorum?** Çünkü dropshipping'de şikâyetlerin
**%80'i kargo gecikmesi.** Baştan dürüst söylersen müşteri kabul eder.
Gizlersen kavga çıkar.

---

## Adım 7 — Test siparişi

- [ ] **7.1** [05'teki test siparişi adımını](05-shopify-kurulumu.md) uygula
- [ ] **7.2** AutoDS panelinde **Orders** bölümüne bak — sipariş göründü mü?
- [ ] **7.3** Otomasyon çalıştı mı, tedarikçiye gitti mi kontrol et

---

## Sipariş geldiğinde ne oluyor? (Akış)

```
  Müşteri sipariş verir
        ↓
  Shopify sana e-posta atar: "Yeni sipariş!"
        ↓
  AutoDS siparişi görür (otomatik)
        ↓
  AutoDS tedarikçiden satın alır (otomatik)
        ↓
  Tedarikçi kargoya verir
        ↓
  AutoDS takip numarasını müşteriye yollar (otomatik)
        ↓
  SENİN İŞİN: sadece izlemek ve soru gelirse cevaplamak
```

---

## ⚠️ En sık yapılan hata

**200 ürün ekleyip hiçbirini tanımamak.**

Yeni başlayanlar "ne kadar çok ürün, o kadar çok satış" sanır. Yanlış.
Gerçek şu: **her ürün ayrı bir reklam, ayrı bir video, ayrı bir test demek.**

**3-5 ürünle başla.** Birini tutturana kadar yeni ürün ekleme.

---

## ✅ Bugün ne yapacaksın?

- [ ] AutoDS $0.99 denemesini başlat
- [ ] Shopify'a bağla
- [ ] Fiyat çarpanını **3.0** yap
- [ ] [03'te seçtiğin 3 ürünü](03-urun-secimi.md) ekle, başlık ve açıklamalarını düzelt
- [ ] Otomasyon ayarlarını aç
- [ ] Yarın: [07'ye](07-odeme-ve-sirket.md) geç — parayı nasıl tahsil edeceğin
