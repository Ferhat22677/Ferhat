# 04 — Maliyet, Süre ve Fiyatlandırma

> Fiyatlar **Ağustos 2026** itibarıyla web'den doğrulandı; kaynaklar en altta. USD cinsinden verildi — TL karşılığı için güncel kuru uygula.

---

## 1. Maliyet analizi

### 1.1 Sabit / tek seferlik

| Kalem | Demo | İlk production | Not |
|---|---|---|---|
| Apple Developer Program | **$0** (Expo Go ile göster) | **$99/yıl** | Tüzel kişi hesabı için **D-U-N-S numarası** gerekir — ücretsiz ama 1-2 hafta sürer |
| Google Play Console | **$0** | **$25 tek seferlik** | Yeni kişisel hesaplarda **12 test kullanıcısı / 14 gün** kuralı var — takvime yaz |
| Domain (`klinikadi.app`) | $0 | ~$12-15/yıl | |
| Hukuki metinler (avukat) | $0 | **Müşteriye ait** | Piyasa ~5.000-15.000 TL |
| Stok görsel/video | $0 (Unsplash/Pexels) | ~$0-50 | Gerçek klinik çekimi yapılırsa müşteriye ait |
| **TOPLAM** | **$0** | **~$140 + hukuk** | |

### 1.2 Aylık işletme

| Servis | Demo | Production (0-500 kullanıcı) | 2.000-5.000 kullanıcı |
|---|---|---|---|
| **Supabase** | $0 — Free: 500MB DB, 1GB storage, 5GB egress, 50K MAU, **yedek yok**, 7 gün inaktifse durur | **$25/ay** Pro: 8GB DB, 100GB storage, 100K MAU, günlük yedek, $10 compute kredisi dahil | $25-45/ay |
| **Expo EAS** | $0 — 30 build/ay (15 iOS + 15 Android) | **$0** — ücretsiz katman yeterli | $0-99/ay |
| **Push** (Expo/FCM/APNs) | $0 | **$0** | $0 |
| **Harita** | $0 (native deep link) | **$0** | $0 |
| **AI (Claude)** | **$0** (senaryolu) | Faz C: ~$3-10/ay (Haiku 4.5 + prompt caching) | ~$15-40/ay |
| **WhatsApp API** | $0 (wa.me linki) | Faz C: ~**$0.50/ay** (500 utility @ ~$0.0008) | ~$2-5/ay |
| **SMS** (yedek kanal) | $0 | ~450 TL / 500 SMS (Netgsm: 1.000 SMS 899 TL'den) | Kullanıma göre |
| **E-posta** (Resend) | $0 | $0 (3.000/ay ücretsiz) | $20/ay |
| **Analytics** (PostHog) | $0 | $0 (1M event ücretsiz) | $0 |
| **Hata takibi** (Sentry) | $0 | $0 (5K hata/ay) | $0-26/ay |
| **Admin hosting** (Vercel) | $0 | $0 Hobby¹ | $20/ay Pro |
| **TOPLAM (USD)** | **$0** | **~$25-35/ay** | **~$60-130/ay** |

¹ Vercel Hobby planı **ticari kullanıma kapalıdır.** Ticari müşteri için Pro ($20/ay) gerekir — **veya** admin panelini Supabase üzerinde barındır, maliyet $0 kalır. İkincisini öneriyorum.

### 1.3 Claude Pro aboneliğin hakkında — önemli uyarı

Claude Pro / Claude Code aboneliğin **senin geliştirme aracın.** Uygulamanın içindeki AI asistanı bununla çalışmaz; ayrı bir **Anthropic API anahtarı** ve kullandıkça öde faturası gerektirir. İkisi farklı ürünlerdir ve bu, faturalandırmada en sık yapılan hatadır.

Bu projede AI'ı demoda senaryolu yaptığın için **demo maliyetin gerçekten $0** — mevcut aboneliğin dışında tek kuruş harcamayacaksın.

**Referans model fiyatları (per MTok, input/output):** Haiku 4.5 $1/$5 · Sonnet 5 $3/$15 · Opus 5 $5/$25.

### 1.4 Bakım maliyeti — çoğu freelancer'ın unuttuğu kalem

Yılda **~40-60 saat** zorunlu, doğrudan gelir getirmeyen iş:

- iOS/Android yeni sürüm uyumluluğu (yılda 2 kez, zorunlu)
- Expo SDK yükseltmeleri (~yılda 2 kez)
- Bağımlılık ve güvenlik yamaları
- Mağaza politika değişiklikleri (Apple/Google düzenli olarak yeni zorunluluk getirir)
- Apple sertifika/provisioning yenileme (yıllık)

**Bunu aylık bakım paketine yansıtmazsan, ikinci yıl bu projeye ücretsiz çalışırsın.**

---

## 2. Geliştirme süresi — gerçekçi, iyimser değil

**Varsayım:** Tek geliştirici, haftada ~25-30 saat, Expo/RN deneyimi orta seviye.

| Aşama | Süre | Saat | İçerik |
|---|---|---|---|
| **0. Hazırlık** | 2-3 gün | 15-20 | Tasarım sistemi, içerik toplama, Supabase kurulumu, şema |
| **1. DEMO** | **3-4 hafta** | **70-95** | 11 maddelik demo kapsamı + admin sayfası + sunum provası |
| ↳ Ana sayfa + navigasyon | 3 gün | 18 | |
| ↳ Doktorlar + tedaviler + galeri | 4 gün | 25 | |
| ↳ **Randevu akışı + müsaitlik** | 5 gün | 30 | En riskli kısım |
| ↳ AI (senaryolu) + WhatsApp + harita | 2 gün | 12 | |
| ↳ Admin sayfası | 1.5 gün | 9 | |
| ↳ Cila + demo verisi + prova | 2 gün | 12 | |
| **↓ MÜŞTERİ ONAYI + SÖZLEŞME** | 1-3 hafta | — | **Senin kontrolünde değil.** Buna hazır ol. |
| **2. MVP** | **6-8 hafta** | 150-200 | Telefon OTP, gerçek admin CRUD, push, çakışma kısıtı, izin günleri, erteleme, KVKK akışları, gerçek içerik |
| **3. Test + sertleştirme** | **2-3 hafta** | 50-70 | Gerçek cihaz testi, sekreterle saha testi, hata düzeltme |
| **4. Mağaza yayını** | **2-4 hafta** | 25-40 | Apple hesabı / D-U-N-S · Play 12-tester / 14 gün · ekran görüntüleri · gizlilik formları · **ilk red neredeyse kesin** |
| **TOPLAM (demo → yayın)** | **4-6 ay** | **310-425 sa** | |
| **5. Bakım** | Sürekli | 40-60 sa/yıl | |

### Çabuk cevap için

Demo **3-4 hafta** · MVP **+6-8 hafta** · Production hazır **+2-3 hafta** · Mağazada canlı **+2-4 hafta**

### Neden "6 haftada biter" demiyorum

Bu tahminler şunları **içeriyor**: içerik gecikmesi (klinik doktor fotoğraflarını 3 hafta göndermez), mağaza redleri, kapsam kayması, gerçek cihazda çıkan beklenmedik hatalar.

**Müşteriye her zaman üst sınırı söyle, alt sınırda teslim et.** Tersi, ilk müşteri ilişkisini bitiren en yaygın hatadır.

---

## 3. Geliştirme zorluğu özeti

| Özellik | Zorluk | Gerekçe |
|---|---|---|
| Ana sayfa | 🟢 Kolay | Statik içerik + navigasyon |
| Doktor profili | 🟢 Kolay | Liste + detay, standart |
| Tedavi sayfaları | 🟢 Kolay | Aynı desen |
| WhatsApp deep link | 🟢 Kolay | Tek satır `Linking.openURL` |
| Harita / yol tarifi | 🟢 Kolay | Native deep link |
| **Randevu sistemi** | 🟡 Orta | Müsaitlik hesabı + saat dilimi + durum yönetimi. Demonun en riskli kısmı. |
| Admin paneli | 🟡 Orta | CRUD + rol yönetimi |
| Push notification | 🟡 Orta | Sertifika/anahtar kurulumu can sıkar, kod kolay |
| AI asistanı (senaryolu) | 🟢 Kolay | Eşleştirme mantığı |
| AI asistanı (gerçek) | 🟡 Orta | Prompt tasarımı + korkuluklar + rate limit |
| WhatsApp Business API | 🟠 Zor | Teknik değil — **Meta doğrulama süreci** zor |
| Gerçek zamanlı randevu (çakışmasız) | 🟠 Zor | Yarış koşulu; DB kısıtı olmadan çözülmez |
| Mağaza yayını | 🟠 Zor | Bürokrasi, red döngüsü |
| KVKK uyumlu production | 🟠 Zor | Teknik + hukuki + süreç, üçü birden |
| Klinik yazılımı entegrasyonu | 🔴 Çok zor | Dokümantasyonsuz eski sistemler |
| Hasta dosyası / tedavi planı | 🔴 Çok zor | Sağlık verisi — ayrı proje sayılmalı |

---

## 4. Ölçeklendirme planı

| Ölçek | Aylık aktif | Değişiklik | Maliyet |
|---|---|---|---|
| **Tek klinik** | 0-2.000 | Mevcut mimari değişmeden çalışır | ~$25-35/ay |
| **Büyüyen klinik** | 2.000-10.000 | Supabase compute yükseltme, CDN önbellek, görsel optimizasyonu | ~$60-130/ay |
| **Çok şubeli** | 10.000+ | `clinic_id` zaten şemada → şube desteği **kod değişikliği gerektirmez** | ~$150-300/ay |
| **SaaS ürünü** 🎯 | Çok klinik | Multi-tenant (RLS ile hazır), white-label tema, self-servis kurulum, abonelik faturalama | Klinik başına ~$10-25 |

### Buradaki asıl fırsat

Şemayı `clinic_id` ile kurduğun için bu proje **ikinci klinikte %80 hazır** olacak.

İlk müşteri bir *referans*. Gerçek gelir modeli **klinik başına aylık abonelik**: 2.500-7.500 TL/ay × 10 klinik.

Tek seferlik proje olarak fiyatlarsan bir kez para kazanırsın; SaaS'a çevirirsen her ay kazanırsın. **Bu kararı şimdi ver** — çünkü mimariyi etkiler. Bu plandaki mimari zaten SaaS'a hazır kuruldu, ekstra maliyeti yok.

---

## 5. Fiyatlandırma önerisi

> Bu bölüm **sana özel**, müşteriye gösterilecek belge değil.

**Maliyet tabanın:** 310-425 saat.
**Türkiye piyasası 2026:** freelance 60-500 TL/saat (Anadolu 60-150, İstanbul ajans 200-500).
**İlk müşteri için makul konum:** ~250-350 TL/saat efektif.

**Piyasa referansı:** basit randevu uygulaması 30.000-70.000 TL · orta düzey (giriş + bildirim + panel) 100.000-300.000 TL · doktor randevu + gelişmiş özellikler 200.000-350.000 TL.

| Paket | Kapsam | Önerilen fiyat |
|---|---|---|
| **Demo** | 11 maddelik demo | **Ücretsiz** — portföy + referans karşılığı, sözleşmede yazılı |
| **MVP** | Demo + gerçek içerik + üyelik + push + admin CRUD + KVKK akışları | **90.000 - 140.000 TL** |
| **Tam sürüm** | MVP + mağaza yayını + gerçek AI + WhatsApp + analitik + çok dil | **160.000 - 240.000 TL** |
| **Aylık bakım** | Güncelleme, hata düzeltme, ayda 4 saat değişiklik, izleme | **4.000 - 8.000 TL/ay** (12 ay taahhüt) |
| **Altyapı (yansıtmalı)** | Supabase, mağaza ücretleri, AI, SMS | **Maliyet + %20**, ayrı fatura |
| **Ek geliştirme** | Kapsam dışı talepler | **1.500 - 2.500 TL/gün** |

### Uygulama tavsiyeleri

- **Ödeme planı:** %40 başlangıç · %30 MVP teslimi · %30 mağaza yayını. **Peşinat almadan kod yazma.**
- **Demoyu ücretsiz ver ama bedelsiz verme.** Karşılığında iste: (a) yazılı referans mektubu, (b) portföyünde kullanma izni, (c) 2 klinik tanıtımı. Bunu toplantıda söyle — demonun algılanan değerini yükseltir.
- **Altyapı maliyetini asla kendi cebinden ödeme.** Aylık $30 küçük görünür; 12 ayda birikir ve müşteri onu "senin işin" saymaya başlar.
- **İlk müşteride %20-30 indirim yapabilirsin — ama indirimi listede göster.**
  > "160.000 TL · ilk referans müşteri indirimi −%25 → **120.000 TL**"

  İndirimi gizlersen sadece ucuz olursun. Gösterirsen değer vermiş olursun.
- **AI ve WhatsApp'ı ilk teklife koyma.** Ayrı kalem olarak sun — bu, sonraki ay yeni bir satış fırsatı demektir.
- **Fikri mülkiyet kararını baştan ver:** kod tam ödeme sonrası devredilecek mi, yoksa kullanım lisansı mı verilecek? SaaS hedefin varsa **lisans** modelini seç.

---

## Kaynaklar

- [Apple Developer ücreti 2026](https://magora-systems.com/apple-developer-fee/) · [Google Play $25 + 12-tester kuralı](https://www.iconikai.com/blog/google-play-developer-account-fee-2026)
- [Supabase fiyatlandırma 2026](https://uibakery.io/blog/supabase-pricing) · [Supabase Pro detayları](https://makerkit.dev/blog/saas/supabase-pricing)
- [Expo abonelik planları](https://docs.expo.dev/billing/plans/) · [Expo ücretsiz katman 2026](https://agentdeals.dev/vendor/expo)
- [WhatsApp Business API ülke tarifeleri](https://formbeep.com/whatsapp-api-pricing/) · [Nisan 2026 fiyat güncellemesi](https://www.ycloud.com/blog/whatsapp-api-message-pricing-update-effective-april-1-2026)
- [Google Maps Platform fiyatlandırma](https://developers.google.com/maps/billing-and-pricing/pricing) · [$200 kredinin kaldırılması](https://www.woosmap.com/blog/is-google-maps-api-free)
- [Netgsm toplu SMS fiyatları](https://www.netgsm.com.tr/fiyatlar/toplu-sms)
- [Türkiye mobil uygulama fiyatları 2026](https://www.demircode.com/blog/mobil-uygulama-maliyeti-ve-fiyatlari-2026) · [Randevu uygulaması maliyet aralıkları](https://devpixel.com.tr/blog/mobil-uygulama-yaptirma-fiyatlari-2026)
- Claude API model fiyatları: Anthropic resmi fiyat listesi

---

## Sonraki belge

→ [05 — Demo, Sunum ve Riskler](05-demo-sunum-riskler.md)
