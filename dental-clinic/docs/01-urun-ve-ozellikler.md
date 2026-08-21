# 01 — Ürün ve Özellikler

> Bu belge *ne yapacağımızı* tanımlar. *Nasıl* yapacağımız [02 — Teknik Mimari](02-teknik-mimari.md)'de.

---

## 1. Projenin genel özeti

Bir diş kliniği için **dijital hasta deneyimi platformu**. Üç bileşen:

| Bileşen | Kullanıcı | Teknoloji |
|---|---|---|
| Mobil uygulama | Hasta | Expo + React Native (iOS + Android) |
| Yönetim paneli | Klinik personeli | Web (Next.js) |
| Backend | — | Supabase (Postgres + Auth + Storage + Edge Functions) |

### Ticari konumlandırma — müşteriye satacağın cümle bu

> "Bu bir randevu uygulaması değil. Kliniğinizin telefonla harcadığı zamanı, gelmeyen hastadan kaybettiği parayı ve Instagram'da kaybolan hasta sorularını tek yerde toplayan bir sistem."

### Ürün yöneticisi notu — en kritik içgörü

Bir diş kliniğinin gerçek acısı **"randevu almak zor" değil.** Gerçek acıları, önem sırasıyla:

1. **Gelmeyen hasta (no-show)** — boş koltuk = doğrudan gelir kaybı. Bir kliniğin aylık kaybı genelde beş haneli TL.
2. Sekreterin günün yarısını telefonda geçirmesi
3. Fiyat soran ama gelmeyen Instagram DM'leri
4. Google yorumu toplayamamak

Uygulamayı **bu dört acı üzerinden** anlatırsan satarsın. "Modern uygulama", "kullanıcı dostu arayüz" üzerinden anlatırsan satamazsın — çünkü bunlar müşterinin bütçesinde bir satır karşılığı yok.

---

## 2. Kullanıcı tipleri

| # | Tip | İhtiyacı | Demo'da var mı? |
|---|---|---|---|
| 1 | **Yeni hasta** (kliniği tanımıyor) | Güven, fiyat fikri, doktor görme | ✅ Ana odak |
| 2 | **Mevcut hasta** | Hızlı randevu, kendi randevularını görme | ✅ |
| 3 | **Sekreter / resepsiyon** | Günün randevu listesi, onay/iptal | ✅ Basit panel |
| 4 | **Doktor** | Kendi takvimi, izin günü girme | ❌ MVP |
| 5 | **Klinik sahibi / admin** | İçerik yönetimi, raporlar | ⚠️ Kısmen (sunumda anlatılır) |
| 6 | **Yurt dışı hasta** (sağlık turizmi) | İngilizce/Arapça/Rusça, fiyat, WhatsApp | ❌ Faz C — ama **en yüksek gelirli segment** |

**Not (6. tip):** İstanbul/Antalya bölgesindeki kliniklerin implant ve veneer gelirinin önemli kısmı sağlık turizminden gelir. Keşif toplantısında "yurt dışından hasta geliyor mu?" sorusuna *evet* alırsan, çok dilli destek Faz C'den Faz B'ye taşınmalı ve fiyat buna göre yükselmeli.

---

## 3. Kullanıcı akışları

### Ana akış — demoda birebir çalışacak, sunumun kalbi

```
Uygulamayı aç → Ana sayfa → "Randevu Al"
  → Doktor seç (4 doktor kartı)
  → Doktor profili (uzmanlık, eğitim, yorumlar)
  → Tedavi seç (İmplant / Beyazlatma / …)
  → Takvim: tarih seç (dolu günler gri)
  → Müsait saatler (gerçekten DB'den geliyor, dolu saatler kapalı)
  → Ad-soyad + telefon
  → KVKK aydınlatma onayı (checkbox)
  → ONAYLA
  → Randevu özeti + "Takvime Ekle" + "WhatsApp'tan Yaz"
  → "Randevularım" sekmesinde artık görünüyor
```

### İkinci akış — sunumdaki "wow" anı

Sekreterin laptopunda admin paneli açık dursun. Müşteri **kendi telefonundan** randevu alsın, panelde **canlı** düşsün.

Bu tek an, 10 slaytlık sunumdan daha ikna edicidir. Çünkü müşteri "yapılacak" olanı değil, **olanı** görür.

### Diğer akışlar

- İptal / erteleme
- Tedavi keşfi → ilgili doktorlar → randevu
- AI asistanı → "Randevu Al" butonuna yönlendirme
- WhatsApp ile iletişim
- Yol tarifi

---

## 4. Tüm özellik listesi (zorluk + faz)

**Zorluk:** 🟢 Kolay · 🟡 Orta · 🟠 Zor · 🔴 Çok zor

**Faz:** **A** = Demoda olmalı · **B** = Müşteri onayından sonra (MVP/Production) · **C** = İleride premium

| Özellik | Zorluk | Faz | Not |
|---|---|---|---|
| Ana sayfa (hero, hızlı erişim kartları) | 🟢 | A | |
| Alt navigasyon (5 sekme) | 🟢 | A | |
| Doktor listesi + profil sayfası | 🟢 | A | |
| Tedaviler listesi + detay | 🟢 | A | |
| Foto galeri | 🟢 | A | Video: B |
| Klinik hakkında / iletişim / çalışma saatleri | 🟢 | A | |
| WhatsApp deep link (`wa.me`) | 🟢 | A | API değil, sadece link |
| Sosyal medya linkleri | 🟢 | A | |
| Harita + "Yol tarifi al" | 🟢 | A | Native harita uygulamasını aç → **maliyet $0** |
| Telefonu ara (tek dokunuş) | 🟢 | A | |
| Hasta yorumları (statik) | 🟢 | A | Gerçek yorum toplama: B |
| SSS | 🟢 | A | |
| **Randevu akışı (takvim + saat + form)** | 🟡 | A | **Demonun kalbi** |
| Müsaitlik hesaplama (doktor mesaisi − dolu slotlar) | 🟡 | A | Postgres fonksiyonu |
| Randevularım (yaklaşan/geçmiş) + iptal | 🟡 | A | |
| AI asistanı — senaryolu | 🟢 | A | Öneri çipleriyle |
| Basit admin paneli (randevu listesi, durum değiştir) | 🟡 | A | Sunum için şart |
| Kampanyalar | 🟢 | A | Statik kart |
| | | | |
| Telefon OTP ile giriş (Supabase Auth) | 🟡 | B | TR'de e-posta değil, **telefon** |
| Çakışma önleme (DB seviyesinde) | 🟡 | B | `EXCLUDE` constraint — kritik |
| Push bildirim (randevu hatırlatma) | 🟡 | B | Expo Push, ücretsiz |
| Gerçek admin paneli (CRUD, doktor/tedavi/içerik) | 🟡 | B | |
| Doktor izin/tatil günleri | 🟡 | B | |
| Randevu erteleme | 🟡 | B | |
| KVKK: aydınlatma, açık rıza, veri silme talebi | 🟡 | B | **Hukuki olarak zorunlu** |
| Görsel yükleme + optimizasyon | 🟡 | B | |
| Takvime ekle (iOS/Android native) | 🟢 | B | |
| Analytics (klinik için rapor) | 🟡 | B | Sözleşme yenileme garantisi |
| Yorum toplama → Google Maps'e yönlendirme | 🟡 | B | Kliniğin en sevdiği özellik |
| App Store + Google Play yayını | 🟠 | B | Teknik değil, **bürokratik** zorluk |
| | | | |
| **AI asistanı — gerçek (Claude API + bilgi tabanı)** | 🟡 | C¹ | Mimari A'dan hazır |
| WhatsApp Business API (otomatik hatırlatma) | 🟠 | C | Meta iş doğrulaması gerekir |
| SMS hatırlatma | 🟢 | C | Netgsm / İletimerkezi |
| Çok dilli (EN/AR/RU) — sağlık turizmi | 🟡 | C | **En yüksek ROI'li C özelliği** |
| Doktor paneli (kendi takvimi) | 🟡 | C | |
| Öncesi/sonrası galeri (hasta rızalı) | 🟡 | C | KVKK: her hasta için yazılı rıza |
| Sadakat / puan sistemi | 🟡 | C | |
| Online ödeme / kapora | 🟠 | C | No-show'u ciddi oranda düşürür, PSP entegrasyonu |
| Tedavi planı / hasta dosyası | 🔴 | C | **Sağlık verisi** — ayrı hukuki proje |
| Online görüntülü ön görüşme | 🔴 | C | |
| Klinik yönetim yazılımı entegrasyonu | 🔴 | C | Müşteri isterse fiyat 2'ye katlanır |

¹ Gerçek AI teknik olarak Faz B'de yapılabilir; senaryolu asistan kararı gereği C'ye çekildi. **Kod arayüzü aynı kalacak**, sadece implementasyon değişecek — bkz. [02 § AI mimarisi](02-teknik-mimari.md#4-ai-asistanı-mimarisi).

---

## 5. Demo/MVP kapsamı — kesin sınır

Bu bölüm sözleşmenin eki olacak. Buradaki liste dışındaki her şey **ek teklif** konusudur.

### Demoda MUTLAKA olacak (11 madde)

1. Ana sayfa
2. Doktorlar listesi + 4 doktor profili
3. Tedaviler listesi + 6-8 tedavi detay sayfası
4. **Çalışan randevu akışı** (Supabase'e gerçek yazan)
5. Randevularım + iptal
6. Foto galeri
7. Klinik / iletişim / harita / çalışma saatleri
8. WhatsApp butonu (deep link)
9. Senaryolu AI asistanı
10. Hasta yorumları + SSS
11. Basit admin paneli (web, canlı randevu listesi)

### Demoda KESİNLİKLE olmayacak

Gerçek ödeme · Gerçek hasta verisi · Gerçek doktor isim/fotoğrafı (izinsiz) · Gerçek WhatsApp numarası · Sağlık verisi saklama · Push bildirim · Mağaza yayını · Üyelik/şifre sistemi · Çok dil

### Demoda hesap sistemi yok — bilinçli karar

Kayıt ekranı demo izleyicisini yorar ve KVKK yüzeyini gereksiz büyütür. Randevu sadece **ad + telefon** ile alınır; "Randevularım" cihaz-lokal bir anahtarla eşleşir.

Müşteriye söylenecek cümle: *"Üyelik sistemi hazır, onay verdiğinizde 2 günde açıyorum."*

### Demo veri kuralı — ihmal etme

- Doktor isimleri **açıkça kurgu** ("Dr. Elif Demir", "Dr. Kaan Yıldız")
- Fotoğraflar **lisanslı stok** (Unsplash/Pexels ticari kullanım izinli)
- Her ekranda ince bir **"DEMO"** rozeti

Gerçek bir hekimin fotoğrafını izinsiz kullanmak KVKK ihlalidir — ve bunu ilk müşteri toplantısında öğrenmek istemezsin.

---

## Sonraki belge

→ [02 — Teknik Mimari](02-teknik-mimari.md)
