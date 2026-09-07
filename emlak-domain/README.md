# uzunogluemlak.com — Satın Alma Rehberi

**Karar:** Alınacak alan adı `uzunogluemlak.com`.
**Durum:** 7 Eylül 2026, 18:30 UTC itibarıyla **müsait**.
**En ucuz yol:** Spaceship, ilk yıl **≈ ₺242**.

Bu dosyadaki her rakam ve her müsaitlik sonucu, 7 Eylül 2026'da canlı sorguyla
üretildi — ezberden yazılmadı. Sorguyu kendin tekrarlamak için:
`./domain-sorgula.sh uzunogluemlak`

---

## 1. Şu an ne durumda

`uzunogluemlak.com` için RDAP sorgusu **404** döndürüyor. RDAP, alan adı
kayıtlarının resmi kaynağıdır; 404 "bu alan adı hiç kaydedilmemiş" demektir.
Yani sonuç kesin, tahmin değil.

### Uluslararası uzantılar — kesin sonuç

| Alan adı | Durum |
|---|---|
| **`uzunogluemlak.com`** | ✅ **MÜSAİT** ← alınacak olan |
| `uzunogluemlak.net` | ✅ Müsait |
| `uzunogluemlak.org` | ✅ Müsait |
| `uzunogluemlak.co` / `.xyz` / `.online` / `.site` | ✅ Müsait |
| `uzunoglu-emlak.com` | ✅ Müsait |
| `uzunogluemlakcilik.com` | ✅ Müsait |
| `uzunoglugayrimenkul.com` | ✅ Müsait |
| `emlakuzunoglu.com` | ✅ Müsait |
| `uzunoglu.com` | ❌ Alınmış |
| `uzunogluinsaat.com` | ❌ Alınmış |

### Türkiye uzantıları — sinyal, kesin değil

| Alan adı | Sinyal |
|---|---|
| `uzunogluemlak.com.tr` | ✅ Boşta görünüyor |
| `uzunogluemlak.tr` | ✅ Boşta görünüyor |
| `uzunogluemlak.net.tr` / `.web.tr` | ✅ Boşta görünüyor |
| `uzunoglu.com.tr` | ❌ Kayıtlı |

> **Neden "kesin değil"?** nic.tr / TRABİS, `.com` tarafındaki gibi herkese açık
> bir RDAP servisi yayınlamıyor. Elimizdeki tek yol DNS'e bakmak. Kayıtlı ama
> henüz bir siteye bağlanmamış bir alan adı bu yöntemde "boşta" görünür.
> Ödemeden önce **https://www.trabis.gov.tr/whois** adresinden teyit et.

⏳ **Bu bilgi zamana duyarlı.** Alan adları ilk gelene verilir. `uzunogluemlak.com`
bugün boşta; yarın olmayabilir. Ödemeden hemen önce sorguyu tekrarla.

---

## 2. Nereden almalı

Kur: **1 USD = 48,46 ₺** (7 Eylül 2026). Bu kurda yerli ve yabancı sağlayıcılar
başabaşa geldiği için karşılaştırma TL üzerinden yapıldı.

| Sağlayıcı | 1. yıl | Yenileme | 5 yıl toplam |
|---|---|---|---|
| **Spaceship** | **₺242** ($4,99) | ₺484 ($9,98) | **₺2.176** |
| Cloudflare Registrar | ₺506 ($10,44) | ₺506 | ₺2.530 |
| Dynadot | ₺527 ($10,88) | ₺527 | ₺2.636 |
| Porkbun | ₺533 ($10,99) | ₺533 | ₺2.663 |
| NameSilo | ₺533 ($10,99) | ₺533 | ₺2.663 |
| TR registrar (Natro, İsimtescil, Turhost) | ₺456-540 | ₺456-540 | ₺2.280-2.700 |
| ~~Namecheap~~ | ~~$9,58~~ | $13,98 ↑ | İlk yıl tuzağı — **elendi** |

### Öneri

**Sadece en ucuzu istiyorsan → [Spaceship](https://www.spaceship.com)**
İlk yıl ₺242, yenileme ₺484. Beş yılda en düşük toplam. ICANN akrediteli,
Namecheap grubunun markası, 5 milyondan fazla alan adı yönetiyor — yeni ama
sağlam. WHOIS gizliliği ücretsiz dahil. `$4,99` promosyon fiyatıdır, yenileme
`$9,98`; yine de tabloda hem 1. yılda hem 5 yılda en ucuz olan bu.

**Her şeyi tek hesapta toplamak istiyorsan → [Cloudflare](https://www.cloudflare.com/products/registrar/)**
₺506 sabit — Cloudflare alan adlarını maliyetine satar, yenilemede asla zam
yapmaz. Fark 5 yılda sadece ₺354; karşılığında siteyi ücretsiz yayınlayacağın
Cloudflare Pages, ücretsiz SSL ve `info@uzunogluemlak.com` için ücretsiz e-posta
yönlendirme aynı panelde gelir. Emlak sitesi için bu paket, ₺354'ü fazlasıyla
karşılar.

**TL fatura ve Türkçe destek şartsa → TR registrar**
₺456-540. Şirket adına fatura kesilmesi gerekiyorsa veya yurt dışı ödeme
yapabilen kartın yoksa doğru seçim. **Dikkat:** TR registrar'lar fiyatları
**KDV hariç** ilan ediyor — sitede gördüğün ₺380-450, kasada ₺456-540 oluyor.

> Yabancı sağlayıcıda USD ödersen bankan kur farkı ve muhtemelen yurt dışı işlem
> komisyonu ekler (kabaca %1-3). Bu dahil edilse bile Spaceship'in ₺242'si TR
> registrar'ın ₺456'sının altında kalıyor.

---

## 3. Adım adım satın alma

Örnek Spaceship üzerinden; diğerlerinde akış neredeyse aynı.

1. **Sorgula.** Sağlayıcının arama kutusuna `uzunogluemlak.com` yaz. "Available"
   / "Müsait" görmelisin. Görmüyorsan bu rehber eskimiş demektir — dur ve
   `./domain-sorgula.sh uzunogluemlak --hizli` çalıştır.
2. **Sepete ekle.** Sadece `.com`. Sağlayıcı yanına `.net`, `.info`, `.shop`
   eklemeye çalışacak — hepsini çıkar. Şu an ihtiyacın yok.
3. **Süreyi seç.** 1 yıl yeterli. Çok yıllı alım fiyatı kilitler ama bu
   sağlayıcılarda yenileme zaten sabit, avantajı yok.
4. **Hesap aç.** Bilgiler **gerçek ve sana ait** olmalı. Tescil kaydındaki kişi
   alan adının yasal sahibidir; yanlış bilgi ileride alan adını kaybettirebilir.
5. **WHOIS gizliliğini aç.** Spaceship, Porkbun ve Cloudflare'de ücretsiz ve
   varsayılan olarak açık. Açık olduğunu teyit et — kapalıysa ev adresin ve
   telefonun herkese açık bir veritabanına düşer.
6. **Öde.** Uluslararası ödemeye açık kart gerekir.
7. **E-postanı DOĞRULA.** ⚠️ En kritik adım. ICANN kuralı gereği 15 gün içinde
   doğrulama bağlantısına tıklamazsan alan adı **askıya alınır** ve site
   çalışmaz. Gelen kutunu ve spam klasörünü kontrol et.
8. **Otomatik yenilemeyi aç.** Unutulup düşen bir alan adını geri almak, yenisini
   almaktan çok daha zor ve pahalıdır.

---

## 4. Satın alırken dikkat edilecekler

| Tuzak | Ne yapmalı |
|---|---|
| İlk yıl indirimi, yenilemede zam | Yenileme fiyatına bak, ilk yıla değil. Yukarıdaki tabloda "5 yıl toplam" sütunu bunun içindir. |
| Sepete eklenen ek hizmetler | Site kurucu, premium DNS, SEO paketi, "domain koruma" — hiçbiri gerekmiyor. Çıkar. |
| Ücretli WHOIS gizliliği | Önerilen sağlayıcılarda ücretsiz. Para isteyen bir sağlayıcıdaysan yanlış yerdesin. |
| KDV | TR registrar'larda fiyat KDV hariç ilan edilir; %20 ekle. |
| Otomatik yenileme kapalı | Aç. Kart bilgisinin güncel kaldığından emin ol. |
| Yanlış tescil bilgisi | Alan adının sahibi tescildeki kişidir. Gerçek bilgi gir. |

---

## 5. `.com.tr` de alınmalı mı?

Hedef pazar Türkiye olduğu için değerlendirmeye değer. Zorunlu değil.

**Lehine:** `.com.tr` Türk müşteride "kurumsal" algısı yaratır, Türkiye'den
yapılan aramalarda hafif avantaj sağlar ve markanı başkasının aynı isimle
`.com.tr` alıp kullanmasına karşı korur. Fiyatı düşük: **≈ ₺155/yıl**.

**Aleyhine:** İki alan adı iki yenileme demek. Sadece `.com` ile de tam
profesyonel bir emlak sitesi yürütülür.

**Nasıl alınır:** TRABİS'e kayıtlı yetkili kayıt kuruluşlarından (Natro,
İsimtescil, Turhost vb.). 2022'den beri **belgesiz** ve ilk gelen alır —
şirket evrakı gerekmiyor. Yetkili kuruluş listesi: https://www.trabis.gov.tr

İkisini de alırsan `.com.tr`'yi `.com`'a 301 ile yönlendir; ana adres tek
kalsın, aksi hâlde Google iki siteyi ayrı sayar.

---

## 6. Satın aldıktan sonra

Alan adı tek başına bir site değil — sadece adres. Barındırma için para ödemene
gerek yok, emlak sitesi için ücretsiz seçenekler fazlasıyla yeterli.

**Siteyi ücretsiz yayınlama**

| Platform | Artısı |
|---|---|
| **Cloudflare Pages** | Sınırsız bant genişliği, ücretsiz SSL, alan adı da Cloudflare'deyse tek panel |
| Netlify | Kurulumu en kolay, form desteği hazır (iletişim formu için pratik) |
| GitHub Pages | Site zaten GitHub'daysa doğal seçim |

Üçünde de: GitHub deposunu bağla, `uzunogluemlak.com`'u "custom domain" olarak
ekle, sağlayıcının verdiği nameserver / CNAME kaydını registrar panelinde gir.
SSL sertifikası otomatik ve ücretsiz gelir — `https://` birkaç dakikada aktif olur.

**Kurumsal e-posta** (`info@uzunogluemlak.com`)

- **Cloudflare Email Routing** — ücretsiz. Gelen postayı mevcut Gmail'ine
  yönlendirir. Alan adı Cloudflare'deyse en kolayı.
- **Zoho Mail** — küçük ekipler için ücretsiz katman, gerçek posta kutusu.
- **Google Workspace** — aylık ücretli, tam Gmail deneyimi.

Emlak işinde `info@uzunogluemlak.com` yazan bir kartvizit, `@gmail.com`
yazandan ciddiye alınır. Bu adım atlanmamalı.

---

## 7. Sorgulama scripti

Başka isim düşünürsen kendin sorgulayabilirsin:

```bash
./domain-sorgula.sh uzunogluemlak          # tüm uzantılar + subdomainler
./domain-sorgula.sh uzunogluemlak --hizli  # sadece .com ve .com.tr
./domain-sorgula.sh "Uzunoğlu-Emlak"       # Türkçe karakteri kendi çevirir
```

Sadece `curl` ve `python3` kullanır, kurulum gerektirmez. Uzantıya göre farklı
yöntem uygular (`.com` için RDAP kesin sonuç, `.tr` için DNS sinyali,
subdomain platformları için HTTP) — hangisinin ne kadar güvenilir olduğunu
çıktıda belirtir.

---

## 8. Kaynaklar ve geçerlilik

Araştırma tarihi: **7 Eylül 2026**. Kur: 1 USD = 48,46 ₺.

- Müsaitlik: RDAP (`rdap.verisign.com`, `rdap.org`) ve DNS-over-HTTPS (`dns.google`)
- [Porkbun fiyatları](https://porkbun.com/products/domains) — $10,99, WHOIS gizliliği ve SSL ücretsiz
- [Cloudflare Registrar](https://www.cloudflare.com/products/registrar/) — maliyetine satış, 390+ uzantı
- [Registrar fiyat karşılaştırması](https://domaindetails.com/registrars/cheapest) — 5 yıllık gerçek maliyet
- [TRABİS](https://www.trabis.gov.tr) — `.tr` yetkili kayıt kuruluşları ve WHOIS
- Kur: [open.er-api.com](https://open.er-api.com/v6/latest/USD)

⚠️ Domain fiyatları ve döviz kuru hızlı değişir. **6 ayda bir** bu tabloyu
yeniden doğrula. Özellikle kur, TL fiyatlarını doğrudan etkiliyor.

### Ücretsiz domain hakkında not

"Tamamen ücretsiz domain" arıyorsan: 2026'da böyle bir şey artık yok. Freenom
(`.tk`, `.ml`, `.ga`, `.cf`, `.gq`) Meta'nın açtığı dava sonrası kapandı.
Geriye kalan tek gerçekten ücretsiz seçenek `uzunogluemlak.netlify.app` gibi
**subdomain**'lerdir — bunlar bedava ve kalıcıdır, ama emlak işinde müşteri
güvenini ve Google'daki yerel sıralamayı düşürür. Yılda ₺242-506'ya gerçek bir
`.com` alınabilecekken tavsiye edilmez.
