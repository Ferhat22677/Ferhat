# 00 · Başla Burada

**Bu tek sayfayı oku. 10 dakika sürer. Sonra ne yapacağını bileceksin.**

---

## Bu iş nasıl para kazandırıyor?

Çok basit. Bir örnekle anlatayım:

```
  1.  Amerika'da yaşayan Sarah, TikTok'ta senin videonu görüyor.
      Videoda kedi tüyü toplayan bir rulo var. "Aa bu lazım" diyor.

  2.  Videodaki linke tıklıyor, SENİN sitene geliyor.
      Sitede o ürün $24.90. Kartıyla ödüyor.

  3.  Sen o parayı alıyorsun. Aynı anda AutoDS, Çin'deki
      tedarikçiye $4.50 ödeyip siparişi veriyor.

  4.  Tedarikçi ürünü Çin'den DOĞRUDAN Sarah'ın adresine
      gönderiyor. Sen ürünü hiç görmüyorsun, elinle tutmuyorsun.

  5.  Aradaki fark senin.
```

**Sende hiç stok yok. Depo yok. Kutu taşıma yok.** Sen sadece bilgisayar başında oturuyorsun.

---

## Ama dur — o $20.40 hep senin değil

Yeni başlayan herkesin yaptığı hata bu. Gerçek hesap şöyle:

| | |
|---|---|
| Sarah'tan gelen | **$24.90** |
| Tedarikçiye giden | −$4.50 |
| Shopify'ın kestiği (%2) | −$0.50 |
| Ödeme sisteminin kestiği (%1.79) | −$0.45 |
| İade payı (%5) | −$1.47 |
| **Reklamdan önce kalan** | **$17.99** |
| Sarah'ı siteye getiren reklam | −$8.00 |
| **CEBİNE KALAN** | **$9.99** |

Yani $24.90'lık satıştan **$9.99 kâr**. Fena değil — ama $20 değil.

> 💡 Bu hesabı kendi ürünün için yapmak istersen, sana bir hesap makinesi yazdım:
> ```bash
> python3 eticaret/scripts/kar-hesapla.py --alis 4.5 --satis 24.9 --reklam 8
> ```

---

## Senin günlük işin ne olacak?

Günde **2-3 saat**, bilgisayar başında:

- 🔍 **Ürün aramak** — AutoDS'te gezinip "bu satar mı?" diye bakmak
- 🎬 **Video çekmek** — telefonla, 15-30 saniyelik ürün videoları
- 📊 **Reklamı izlemek** — "kaç kişi tıkladı, kaç kişi satın aldı?"
- 💬 **Müşteriye cevap yazmak** — "kargom nerede?" sorularına

**Olmayan işler:** kutu taşımak, kargoya gitmek, depo tutmak, ürün paketlemek.

---

## Nereye satacaksın? (Bu kısım önemli)

**Türkiye'ye DEĞİL. Amerika ve Avrupa'ya.**

Sebebini basitçe anlatayım:

> 6 Şubat 2026'da Türkiye, yurtdışından gelen paketlerdeki gümrük muafiyetini
> **sıfırladı**. Eskiden ucuz paketler kolayca geçiyordu, artık geçmiyor.
>
> Şimdi Türk müşterin, senden aldığı $25'lık ürünü eline alabilmek için
> **notere gidip** gümrük müşavirine vekalet vermek zorunda.
>
> **$25'lık bir rulo için kimse notere gitmez.**

Ama iyi haber şu: **AutoDS'in asıl kullanımı zaten bu değil.** Ürün Çin'den
**doğrudan Amerika'daki müşteriye** gidiyor — Türkiye'ye hiç uğramıyor. Yani
gümrük sorunu **oluşmuyor bile**.

Üstelik **dolar kazanıyorsun.** Aynı iş, daha iyi para.

---

## Dürüst olmam gereken 3 şey

Sana yalan söylemeyeceğim. Bunları başta bilmen lazım:

**1. İlk ay büyük ihtimalle zarar edeceksin.** Bu normaldir. Reklam vererek
hangi ürünün tuttuğunu öğreniyorsun. Öğrenmenin bir bedeli var.

**2. İlk denediğin ürün büyük ihtimalle tutmayacak.** Ortalama olarak 3-5 ürün
denenir, biri tutar. Bu bir başarısızlık değil, **işin doğası budur.**

**3. Para toplamak için şirket kurmak zorundasın.** Ödeme sistemleri
(iyzico, PayTR) şirketsiz hesap açmıyor. Bu, işin en pahalı kısmı ve
[01 numaralı dokümanda](01-butce-ne-kadar.md) tüm rakamlarıyla yazdım.

---

## ⚠️ En sık yapılan hata

**"Sıfır riskli, hemen para kazandıran iş" sanmak.**

Dropshipping stok riskini kaldırır — **reklam riskini kaldırmaz.** Reklama
verdiğin para, ürün tutmazsa geri gelmez. Bu yüzden:

- Elindeki son parayı reklama verme
- "Şu ürün kesin tutar" deme — **test et, veriye bak**
- Kaybetmeyi göze alamayacağın parayla reklam verme

---

## Okuma sırası

Bu dokümanları **sırayla** oku. Her biri bir öncekine dayanıyor.

| # | Doküman | Ne öğreneceksin |
|---|---------|-----------------|
| **01** | [Bütçe Ne Kadar](01-butce-ne-kadar.md) | **Toplam ne kadar para lazım** — tam rakam |
| 02 | [Dropshipping Nedir](02-dropshipping-nedir.md) | İşin mantığı, AutoDS ne yapar ne yapmaz |
| 03 | [Ürün Seçimi](03-urun-secimi.md) | Kazanan ürün nasıl bulunur |
| 04 | [Rakip Analizi](04-rakip-analizi.md) | Rakibini bedava röntgenleme |
| 05 | [Shopify Kurulumu](05-shopify-kurulumu.md) | Mağazanı açmak |
| 06 | [AutoDS Kurulumu](06-autods-kurulumu.md) | Ürünleri eklemek |
| 07 | [Ödeme ve Şirket](07-odeme-ve-sirket.md) | Parayı tahsil etmek |
| 08 | [Sosyal Medya ve Reklam](08-sosyal-medya-ve-reklam.md) | Müşteri getirmek |
| 09 | [İlk 30 Gün](09-ilk-30-gun.md) | Gün gün ne yapacağın |

---

## ✅ Bugün ne yapacaksın?

Sadece şunu: **[01 numaralı dokümanı oku](01-butce-ne-kadar.md)** ve elindeki
parayla nereye kadar gidebileceğini gör.

Hiçbir şey satın alma. Hiçbir hesap açma. Sadece oku.
