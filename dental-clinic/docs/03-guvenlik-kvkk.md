# 03 — Güvenlik ve KVKK

> **Bu dizindeki en kritik belge.** Teknik bir hata düzeltilebilir; KVKK ihlali idari para cezası ve müşteri kaybıdır.
>
> ⚠️ Bu belge hukuki görüş değildir. Production öncesi bir avukatla çalışılması zorunludur — §3'teki liste bunun için hazırlandı.

---

## 1. Güvenlik önlemleri

### Demo (Faz A) — zorunlu asgari

Demo "sadece bir demo" olduğu için güvenlik atlanamaz; bu proje demodan production'a **evrilecek**, sıfırdan yazılmayacak.

- [ ] Supabase **RLS açık** (varsayılan davranış: reddet)
- [ ] `anon` anahtarı yalnızca public okuma yetkisine sahip
- [ ] `service_role` anahtarı **asla** mobil uygulamada değil
- [ ] Admin paneli parolalı ve `noindex` (arama motorlarına kapalı)
- [ ] Gerçek kişisel veri yok — tüm veri kurgu
- [ ] Repo'da `.env` yok, `.gitignore` doğru yapılandırılmış
- [ ] Commit geçmişinde anahtar yok (`git log -p | grep -i "key\|secret"` temiz)

### Production (Faz B) — ek olarak

- [ ] Telefon OTP + **rate limit** (SMS bombardımanı hem maliyet hem taciz riski)
- [ ] Tüm yazma işlemleri Edge Function üzerinden, **sunucu tarafı doğrulama** (istemciye asla güvenme)
- [ ] Denetim kaydı (audit log): kim, ne zaman, hangi randevuyu değiştirdi
- [ ] **Supabase Pro** — günlük yedek. *Free katmanda yedek yoktur*; production'da Free katman kullanmak veri kaybı riskidir.
- [ ] Sentry ile hata izleme + PII maskeleme (hata raporuna telefon numarası düşmesin)
- [ ] Bağımlılık taraması (`npm audit`, Dependabot)
- [ ] **Veri minimizasyonu:** telefon + ad + randevu saati dışında hiçbir şey toplama

**Gereksiz görülen önlemler:** Sertifika pinning (bu risk profili için maliyeti faydasından yüksek), jailbreak/root tespiti (hasta uygulamasında anlamsız).

---

## 2. KVKK — asıl tuzak

### Temel ayrım

Randevu için toplanan **ad + telefon** normal kişisel veridir.

Ancak **"hangi tedavi için randevu alındı"** bilgisi (implant, kanal tedavisi, ortodonti) kişiyle ilişkilendiğinde **sağlık verisi** sayılabilir — KVKK m.6 kapsamında **özel nitelikli kişisel veri**dir ve **açık rıza** gerektirir.

Çoğu geliştiricinin kaçırdığı nokta budur. "Ben hasta dosyası tutmuyorum ki" demek yeterli değildir.

### Mimari cevabımız

`appointments.service_id` tutulacak (kaçınılmaz — randevu süresi ondan hesaplanıyor), ama:

| Önlem | Uygulama |
|---|---|
| **Ayrı açık rıza** | Aydınlatma onayından **ayrı** bir onay kutusu; `kvkk_consent_at` kolonunda zaman damgasıyla saklanır (ispat yükü veri sorumlusundadır) |
| **Serbest metin yok** | "Şikâyetiniz nedir?" alanı **konulmayacak** — hastalar oraya teşhis, ilaç adı ve geçmiş hastalık yazar |
| **Saklama süresi** | Randevu sonrası 2 yıl, sonra otomatik silme/anonimleştirme (`pg_cron`) |
| **Analytics izolasyonu** | PostHog/analytics'e **asla** tedavi bilgisi gitmez — yalnızca "randevu tamamlandı" olayı |
| **Sunucu bölgesi** | Supabase **Frankfurt (AB)** — bkz. aşağıdaki not |

### Veri yurt dışına aktarım

Supabase ABD merkezli bir şirkettir; sunucu bölgesi Frankfurt seçilse bile KVKK m.9 kapsamında **yurt dışına aktarım** değerlendirmesi gerekir. Bu, avukatın karar vermesi gereken bir konudur — sen yalnızca (a) AB bölgesini seçer, (b) hangi verinin nereye gittiğini belgelersin.

Müşteri "veriler Türkiye'de dursun" derse alternatif: Supabase **self-host** (açık kaynak) + Türkiye'de bir sunucu. Bu, aylık maliyeti ve bakım yükünü ciddi biçimde artırır — teklifte ayrı kalem olmalı.

---

## 3. Production öncesi hukuki kontrol listesi

| # | Madde | Kim yapar |
|---|---|---|
| 1 | Klinik **veri sorumlusu**, sen **veri işleyen**sin → KVKK m.12 uyarınca yazılı **Veri İşleyen Sözleşmesi** | Sen + klinik |
| 2 | **VERBİS kaydı** — ana faaliyeti özel nitelikli veri işlemek olan sağlık kuruluşları kayıt yükümlülüğü altındadır | Klinik |
| 3 | **Aydınlatma Metni** — uygulama içinde, veri toplanmadan önce görünür | Avukat |
| 4 | **Açık Rıza Metni** — sağlık verisi için **ayrı** metin ve ayrı onay | Avukat |
| 5 | **Gizlilik Politikası + Kullanım Koşulları** — App Store ve Play Store için zorunlu | Avukat |
| 6 | Çerez / izleme politikası (analytics kullanılıyorsa) | Avukat |
| 7 | **Yurt dışına aktarım analizi** — Supabase Frankfurt; KVKK m.9 aktarım şartını belgele | Sen + avukat |
| 8 | **Hasta hakları akışı** — erişim, düzeltme, **silme** talebi → uygulama içi "Hesabımı Sil" butonu (Apple ayrıca zorunlu tutuyor) | Sen |
| 9 | **Veri ihlali müdahale planı** — 72 saat içinde Kurul'a bildirim yükümlülüğü | Klinik |
| 10 | **Saklama ve İmha Politikası** | Avukat |
| 11 | Öncesi/sonrası fotoğraf kullanılacaksa **her hasta için ayrı yazılı rıza** | Klinik |
| 12 | Kampanya bildirimi için **ayrı ticari elektronik ileti izni** (İYS kaydı) | Klinik |

### Sözleşmeye net yaz

> Hukuki metinleri sen üretmezsin. Bu bir avukat işidir ve **maliyeti müşteriye aittir.** Sen yalnızca teknik uyumu (silme, saklama süresi, şifreleme, rıza kaydı) uygularsın.

Bu tek paragraf, ileride "ama sen yaptın" tartışmasından seni korur. Sözleşmede sorumluluk sınırı maddesi olarak yer alsın.

---

## 4. Demo ile production'ın ayrımı

Bu ayrımı müşteriye de açıkça söyle — hem dürüstlük hem beklenti yönetimi:

| | Demo | Production |
|---|---|---|
| Veri | Tamamen kurgu | Gerçek hasta verisi |
| Hukuki metinler | Yok (gerekmiyor) | **Zorunlu** — 6 belge |
| Yedekleme | Yok | Günlük (Supabase Pro) |
| Kimlik doğrulama | Yok | Telefon OTP |
| Denetim kaydı | Yok | Var |
| VERBİS | İlgisiz | Klinik kaydı olmalı |
| Sunum yeri | Senin telefonun / Expo Go | App Store + Google Play |

**Kural:** Demo verisi hiçbir koşulda production'a taşınmaz, production anahtarları demoya girmez. İki ayrı Supabase projesi kullan.

---

## Sonraki belge

→ [04 — Maliyet, Süre ve Fiyatlandırma](04-maliyet-sure-fiyatlandirma.md)
