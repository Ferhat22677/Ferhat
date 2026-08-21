# Diş Kliniği Mobil Uygulaması — Proje Planı

İlk freelance müşteri (bir diş kliniği) için iOS + Android mobil uygulama. **Faz 1 (bu dizin): plan, mimari ve ticari analiz.** Faz 2: demo kodu.

> ⚠️ **Bu dizinde henüz uygulama kodu yok.** Plan onaylandı, geliştirme başlamadı.

---

## Stratejinin özeti

```
PROFESYONEL DEMO  →  MÜŞTERİ ONAYI  →  MVP  →  TEST  →  PRODUCTION
   3-4 hafta          1-3 hafta        6-8 hafta  2-3 hafta   2-4 hafta
      $0                  —              ~$25/ay'a geçiş
```

İlk aşamada hedef **mükemmel uygulama değil**, müşterinin *"Evet, tam olarak böyle bir şey istiyorum"* diyeceği profesyonel bir demo.

---

## Dokümanlar

Sırayla oku — her biri bir öncekinin kararına dayanıyor.

| # | Doküman | İçerik |
|---|---|---|
| 01 | [Ürün ve Özellikler](docs/01-urun-ve-ozellikler.md) | Konumlandırma, kullanıcı tipleri, akışlar, tüm özellik listesi (zorluk + faz), demo kapsamının kesin sınırı |
| 02 | [Teknik Mimari](docs/02-teknik-mimari.md) | Stack seçimleri ve gerekçeleri, veritabanı şeması, AI mimarisi, WhatsApp, bildirimler, admin paneli |
| 03 | [Güvenlik ve KVKK](docs/03-guvenlik-kvkk.md) | **En kritik belge.** Sağlık verisi tuzağı, production öncesi 12 maddelik hukuki kontrol listesi |
| 04 | [Maliyet, Süre ve Fiyatlandırma](docs/04-maliyet-sure-fiyatlandirma.md) | 2026 doğrulanmış fiyatlar, saat tahminleri, ölçeklendirme, sana özel fiyat önerisi |
| 05 | [Demo, Sunum ve Riskler](docs/05-demo-sunum-riskler.md) | Gün gün demo planı, 8 dakikalık sunum akışı, 13 risk + çözümü, ilk adım listesi |

**Az vaktin varsa:** [01'in demo kapsamı bölümü](docs/01-urun-ve-ozellikler.md#5-demomvp-kapsamı--kesin-sınır) → [05'in sunum planı](docs/05-demo-sunum-riskler.md#3-müşteriye-sunum-planı-8-dakika) → [05'in ilk adım listesi](docs/05-demo-sunum-riskler.md#5-i̇lk-olarak-ne-yapmalıyım).

---

## Kararlar, tek bakışta

| Karar | Sonuç | Neden |
|---|---|---|
| **Mobil stack** | Expo + React Native | QR kod ile müşteriye anında demo — mağaza hesabı beklemeden |
| **Backend** | Supabase (Postgres) | Randevu ilişkisel bir problem; çakışmayı DB seviyesinde çözer |
| **Demo backend** | Gerçek Supabase | "Bu gerçek bir sistem" hissi = satışın kendisi |
| **Demo AI** | Senaryolu + öneri çipleri | $0 maliyet; çipler senaryo dışı soru riskini kapatır |
| **Harita** | Native deep link | Google Maps SDK gereksiz → maliyet $0 |
| **Demo maliyeti** | **$0** | Mevcut abonelik dışında sıfır harcama |
| **Production maliyeti** | ~$140 tek seferlik + $25-35/ay | Apple $99/yıl + Play $25 + Supabase Pro |
| **Demo → mağazada canlı** | **4-6 ay** (310-425 saat) | İyimser değil, gerçekçi tahmin |
| **Fiyat önerisi** | MVP 90-140K TL · Tam 160-240K TL · Bakım 4-8K TL/ay | §04'te gerekçeli |

---

## En kritik 5 uyarı

1. **D-U-N-S numarası başvurusunu bugün başlat** — klinik adına Apple hesabı için gerekli, ücretsiz ama 1-2 hafta sürüyor. Unutulunca yayını 2 hafta geciktiren klasik hata.
2. **Claude Pro aboneliği uygulamanın AI'ını çalıştırmaz** — o senin geliştirme aracın. Uygulama içi AI ayrı API anahtarı + kullandıkça-öde faturası ister.
3. **Çift rezervasyonu Postgres `EXCLUDE` kısıtıyla engelle** — uygulama katmanında `if (slot dolu mu)` yarış koşulunu çözmez.
4. **"Hangi tedavi için randevu" bilgisi sağlık verisi sayılabilir** (KVKK m.6, özel nitelikli) → ayrı açık rıza gerekir. Bkz. [03](docs/03-guvenlik-kvkk.md).
5. **Kapsam kayması en büyük para kaybın olacak** — sözleşmede yazılı kapsam listesi, her ek talep yazılı ek teklif.

---

## Bir sonraki adım

[05 numaralı dokümanın "İLK OLARAK NE YAPMALIYIM?"](docs/05-demo-sunum-riskler.md#5-i̇lk-olarak-ne-yapmalıyım) bölümündeki 4 maddeyi **kod yazmadan önce** tamamla. Geliştirme onayı verildiğinde `dental-clinic/app/` altında Expo projesi kurulacak.
