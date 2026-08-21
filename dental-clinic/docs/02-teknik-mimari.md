# 02 — Teknik Mimari

> Özellik listesi [01](01-urun-ve-ozellikler.md)'de. Güvenlik ve KVKK [03](03-guvenlik-kvkk.md)'te.

---

## 1. Sistem şeması

```
┌─────────────────────────────────────────────┐
│  Expo + React Native (iOS / Android)        │
│  expo-router · NativeWind · TanStack Query  │
│  Zustand · react-native-calendars           │
└──────────────────┬──────────────────────────┘
                   │ HTTPS (supabase-js)
┌──────────────────▼──────────────────────────┐
│  SUPABASE                                   │
│  ├ Postgres + Row Level Security            │
│  ├ Auth (telefon OTP — Faz B)               │
│  ├ Storage (foto / video)                   │
│  ├ Realtime (admin paneli canlı)            │
│  └ Edge Functions (Deno)                    │
│      └ /ai-chat ← API anahtarı SADECE burada│
└──────────────────┬──────────────────────────┘
                   │ (Faz C)
     ┌─────────────┼──────────────┐
     ▼             ▼              ▼
 Claude API   WhatsApp API   SMS (Netgsm)
```

### Değişmez kural

**Hiçbir gizli anahtar mobil uygulamaya gömülmez.** React Native bundle'ı birkaç komutla açılır ve içindeki string'ler okunur. Claude, WhatsApp ve SMS anahtarlarının tamamı Edge Function'da durur; mobil uygulama yalnızca kendi Supabase `anon` anahtarını taşır (bu anahtar RLS ile korunduğu için ifşası zararsızdır).

---

## 2. Teknoloji seçimleri ve gerekçeleri

| Katman | Seçim | Neden |
|---|---|---|
| **Frontend** | Expo + React Native | Tek kod tabanı; Expo Go / dev build ile **QR kod verip müşteriye anında gösterebilirsin** — mağaza hesabı beklemeden. Bu proje için tek başına belirleyici avantaj. |
| **Stil** | NativeWind (Tailwind) | Tutarlı tasarım sistemi, hızlı iterasyon, öğrenme maliyeti düşük |
| **Navigasyon** | expo-router | Dosya tabanlı; deep link (WhatsApp/bildirim → belirli ekran) hazır gelir |
| **Server state** | TanStack Query | Cache, retry, offline davranışı bedava — elle yazmak 1 hafta |
| **Client state** | Zustand | Randevu akışı sihirbazı için yeterli; Redux gereksiz |
| **Takvim** | react-native-calendars | Olgun, TR yerelleştirmesi var |
| **Backend** | **Supabase** | Postgres + Auth + Storage + Realtime + Functions tek üründe. Randevu sistemi **ilişkisel** bir problem (çakışma, kısıt, transaction). Açık kaynak → self-host çıkışı var (KVKK için önemli koz). |
| **DB** | Postgres | `EXCLUDE` constraint ile çift rezervasyonu **veritabanı seviyesinde** imkânsız kılar |
| **Admin** | Next.js (veya Refine.dev) | Web; sekreterin tarayıcıdan girmesi gerekiyor |
| **Push** | Expo Push (FCM/APNs) | Ücretsiz, sınırsız |
| **AI** | Faz A: yerel senaryo · Faz C: Claude API | Bkz. §4 |
| **Harita** | Native deep link (`maps://`, `geo:`) | Google Maps SDK'ya **hiç ihtiyaç yok** → maliyet $0. Gömülü harita gerekirse MapLibre/OSM ücretsiz. |
| **Analytics** | PostHog ücretsiz katmanı | Ayda 1M event ücretsiz, AB barındırma seçeneği (KVKK dostu) |
| **Hata takibi** | Sentry ücretsiz katmanı | 5.000 hata/ay |
| **Build/dağıtım** | EAS Build ücretsiz katmanı | Ayda 30 build (15 iOS + 15 Android) — bu proje için fazlasıyla yeterli |

### Reddedilen alternatifler

| Alternatif | Neden reddedildi |
|---|---|
| **Flutter** | İyi bir seçenek, ama demo paylaşımı Expo Go kadar hızlı değil (APK build gerekir). Bu projede belirleyici kriter demo hızı. |
| **Firebase / Firestore** | Randevu ilişkisel bir problem. NoSQL'de çakışma kontrolü, "şu doktorun şu tarihteki müsait saatleri" gibi sorgular ve raporlama erken duvara toslar. Sorun geç fark edilir, geç fark edilince göç pahalıdır. |
| **Kendi Node.js backend'i** | Tek kişilik ekipte +3 hafta, sıfır ürün faydası. Auth, storage, realtime'ı yeniden yazmanın müşteriye hiçbir karşılığı yok. |
| **Google Maps SDK** | Mart 2025'te $200 aylık kredi kaldırıldı, yerine SKU başına ücretsiz kota geldi. Yol tarifi için native deep link hem bedava hem daha iyi UX (kullanıcının tercih ettiği harita uygulaması açılır). |

---

## 3. Veritabanı yapısı

```sql
clinics          id, name, address, lat, lng, phone, whatsapp,
                 socials(jsonb), about, working_hours(jsonb)

doctors          id, clinic_id, full_name, title, photo_url,
                 specialties(text[]), education(jsonb), experience_years,
                 bio, rating_avg, is_active, sort_order

services         id, clinic_id, name, slug, category, short_desc, long_desc,
                 duration_min, price_min, price_max, cover_url,
                 media(jsonb), is_active
                 -- fiyat null olabilir: "Muayene sonrası belirlenir"

doctor_services  doctor_id, service_id            -- N:N

doctor_schedules id, doctor_id, weekday 0-6, start_time, end_time,
                 slot_minutes                     -- haftalık şablon

schedule_exceptions id, doctor_id, date, is_closed,
                    start_time, end_time          -- izin / tatil / ek mesai

appointments     id, clinic_id, doctor_id, service_id, patient_id,
                 starts_at timestamptz, ends_at timestamptz,
                 status: pending|confirmed|cancelled|completed|no_show,
                 patient_name, patient_phone, note,
                 kvkk_consent_at, source, created_at
                 -- ⚠️ Sağlık / teşhis alanı YOK. Bilinçli karar.

patients         id, phone (unique), full_name, email?, auth_user_id?,
                 kvkk_consent_at, marketing_consent_at

reviews          id, doctor_id, patient_id, rating 1-5, comment,
                 is_approved, created_at          -- moderasyon şart

media            id, clinic_id, type, url, thumb_url, caption, sort_order
campaigns        id, clinic_id, title, description, image_url, valid_until
faqs             id, clinic_id, question, answer, category, sort_order
ai_knowledge     id, clinic_id, topic, content, tags(text[])   -- Faz C
notifications    id, patient_id, type, title, body, sent_at, read_at
```

### Kritik kısıt — çift rezervasyon önleme

```sql
ALTER TABLE appointments ADD CONSTRAINT no_double_booking
EXCLUDE USING gist (
  doctor_id WITH =,
  tstzrange(starts_at, ends_at) WITH &&
) WHERE (status IN ('pending','confirmed'));
```

İki hasta aynı saniyede aynı slotu almaya çalışırsa Postgres birini reddeder.

**Uygulama katmanında `if (slot dolu mu)` kontrolü yeterli değildir** — iki eşzamanlı istek de kontrolü geçer, ikisi de yazar. Bu, klinikte güveni bir anda bitiren türden bir hatadır ve gerçek trafikte kesinlikle olur.

### `clinic_id` neden her tabloda var?

Bugün tek klinik var. Ama şemayı `clinic_id` ile kurarsan **ikinci klinikte proje %80 hazır** olur ve çok şubeli klinik desteği kod değişikliği gerektirmez. Maliyeti bugün sıfır, getirisi ileride çok yüksek. Bkz. [04 § Ölçeklendirme](04-maliyet-sure-fiyatlandirma.md#4-ölçeklendirme-planı).

### RLS politikası özeti

| Tablo | Public okuma | Yazma |
|---|---|---|
| `doctors`, `services`, `media`, `faqs`, `campaigns` | ✅ | Yalnızca admin/servis rolü |
| `reviews` | ✅ ama `is_approved = true` olanlar | Hasta ekler, admin onaylar |
| `appointments` | ❌ — hasta yalnızca **kendi** kaydını görür | Edge Function / servis rolü |
| `patients` | ❌ hiçbir zaman | Edge Function / servis rolü |

**Faz A'da bile RLS açık olmalı.** Demo için kapatılan RLS, canlıya alırken unutulan bir güvenlik açığına dönüşür. Varsayılan davranış "reddet" olsun.

---

## 4. AI asistanı mimarisi

### Faz A — Senaryolu (demo kararı)

```
components/ai/AssistantProvider.tsx

  interface AssistantEngine {
    ask(message: string): Promise<AssistantReply>
  }

  → ScriptedEngine   (Faz A)
  → ClaudeEngine     (Faz C — sadece bu dosya değişir)
```

- 25-30 soru-cevap; anahtar kelime + eşanlamlı eşleştirme
- Yazıyor animasyonu ve kademeli metin akışı (gerçek hissi verir)

#### Risk ve çözümü — bunu atlarsan demo bozulur

Müşteri kaçınılmaz olarak senaryoda olmayan bir soru soracak.

**Çözüm:** Serbest yazı alanını **ikincil** yap, ekranı **öneri çipleriyle** doldur:

> `İmplant nedir?` `Bugün açık mısınız?` `Beyazlatma fiyatı?` `Kimler implant yapıyor?` `Randevu almak istiyorum`

Kullanıcı yazmak yerine dokunur. Eşleşmeyen sorularda kibar bir kaçış:

> *"Bu konuda size en doğru bilgiyi hekimimiz verir — randevu oluşturayım mı?"* + `📅 Randevu Al` `📞 Hemen Ara`

Bu bir kaçamak değil. **Gerçek AI'da da olması gereken doğru davranış** — çünkü asistan teşhis vermeyecek. Sunumda bunu açıkça söylemek profesyonellik göstergesidir.

### Faz C — Gerçek AI

- **Model:** `claude-haiku-4-5` ($1 / $5 per MTok) — bu iş yükü için doğru seçim. Kalite yetmezse `claude-sonnet-5`.
- **RAG gerekmez.** Kliniğin tüm bilgisi (doktorlar, tedaviler, saatler, SSS) ~3-5K token. Doğrudan sistem promptuna gömülür; **prompt caching** ile maliyet ~%90 düşer. Vektör veritabanı bu ölçekte gereksiz karmaşıklıktır — kurma.
- **Anahtar Edge Function'da**, mobilde asla değil.

#### Zorunlu güvenlik korkulukları (sistem promptunda)

- Teşhis koyma, ilaç/doz önerme, kişiye özel tedavi planı verme **yok**
- Acil belirti (şişlik + ateş, kontrolsüz kanama, travma) → **derhal 112 / acil servis yönlendirmesi**
- Fiyat: yalnızca "başlangıç fiyatı" aralığı + *"kesin fiyat muayene sonrası belirlenir"*
- Bilgi tabanı dışına çıkma; bilmiyorsan randevuya veya telefona yönlendir
- Her oturumda görünür uyarı: *"Bu asistan bilgilendirme amaçlıdır, tıbbi tavsiye değildir."*

#### Kötüye kullanım koruması

Cihaz başına günlük mesaj limiti · mesaj uzunluk sınırı · Edge Function'da rate limit.

Bu olmadan tek bir kişi API faturanı uçurabilir. Demo aşamasında bile mimaride yeri hazır dursun.

---

## 5. WhatsApp entegrasyonu

| Aşama | Yöntem | Maliyet | Emek |
|---|---|---|---|
| **A / B** | `https://wa.me/90XXXXXXXXXX?text=<ön dolu mesaj>` deep link | **$0** | 🟢 30 dk |
| **C** | WhatsApp Business Platform (Cloud API) | Mesaj başına | 🟠 3-5 gün + doğrulama |

### Faz C gereksinimleri

Meta Business hesabı + **iş doğrulaması** (klinik vergi levhası, imza sirküleri — 1-3 hafta sürebilir, klinikten evrak beklersin) + onaylı mesaj şablonları (her şablon ayrı ayrı Meta onayından geçer).

### Türkiye tarifeleri

Temmuz 2025'ten beri fiyatlandırma **mesaj başına** (eskiden konuşma başınaydı):

| Kategori | Ne zaman | Türkiye ~fiyat |
|---|---|---|
| **Service** | Hastanın yazdığı mesaja 24 saat içinde cevap | **Ücretsiz, limitsiz** |
| **Utility** | Randevu onayı / hatırlatma | **~$0.0008** |
| **Authentication** | OTP | ~$0.0053 |
| **Marketing** | Kampanya | ~$0.013 |

Açık müşteri hizmetleri penceresinde gönderilen utility şablonları ücretsizdir. Meta rate card'ı çeyreklik günceller.

**Sonuç:** Ayda 500 randevu hatırlatması ≈ **$0.40**. Aynı iş SMS ile ≈ **450 TL**.

Bu tek satır, WhatsApp entegrasyonunu müşteriye satmanın en kolay yolu — ama Faz C'ye ait, **demoda vaat etme**.

---

## 6. Bildirim sistemi

| Kanal | Ne zaman | Maliyet | Faz |
|---|---|---|---|
| Push (Expo/FCM/APNs) | Randevu onayı, 24s + 2s hatırlatma, iptal, kampanya | **$0** | B |
| WhatsApp utility | Uygulamayı silen/açmayan hastalar | ~$0.0008 | C |
| SMS | Son çare (WhatsApp'ı olmayan hastalar) | ~0.90 TL | C |
| E-posta (Resend) | Özet / fatura | 3.000/ay ücretsiz | C |

### Mimari

`notifications` tablosu + Supabase `pg_cron` ile saatlik tarama → Edge Function → **kanal seçimi**: push varsa push, yoksa WhatsApp, o da yoksa SMS.

Kanal soyutlaması **Faz B'de** kurulsun ki Faz C'de yalnızca yeni bir sağlayıcı eklensin, akış yeniden yazılmasın.

**Demoda:** Uygulama içi sahte bildirim listesi + randevu onayında yerel bildirim. Yeterli ve dürüst.

---

## 7. Yönetim paneli

| Aşama | Kapsam | Emek |
|---|---|---|
| **A (demo)** | Tek sayfa: bugünün randevuları (Realtime), durum değiştir, doktor filtresi, basit şifre | 🟡 1-1.5 gün |
| **B (MVP)** | Randevu takvim görünümü · Doktor CRUD + mesai · Tedavi CRUD · Galeri yükleme · Kampanya · Rol yönetimi (sekreter/admin) · CSV dışa aktarma | 🟡 8-10 gün |
| **C** | AI bilgi tabanı editörü · Raporlar · Toplu mesaj · Çok şubeli klinik | 🟡 |

**Demoda panelin varlığı, kapsamından önemlidir.** Müşteri mutlaka *"peki bunları ben nasıl değiştireceğim?"* diye soracak. Tek sayfa bile olsa göstermen, cevabı "yapılacak" olmaktan çıkarıp "var" yapar.

---

## Sonraki belge

→ [03 — Güvenlik ve KVKK](03-guvenlik-kvkk.md)
