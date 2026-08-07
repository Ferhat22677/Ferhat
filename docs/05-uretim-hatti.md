# 05 — Üretim Hattı ve Maliyet

> Bu doküman Faz 2'de kurulacak sistemin **teknik şartnamesi**. Kod henüz yok;
> burada araç seçimleri, maliyetler ve akış tanımlı.

---

## 1. Araç zinciri ve gerçek maliyet

Bütçe: **$0-50/ay**. Seçilen zincir bunun çok altında kalıyor.

| Aşama | Araç | Neden | Aylık maliyet |
|---|---|---|---|
| Fikir & trend | YouTube Data API + Claude API | Kota ücretsiz, analiz ucuz | ~$1-3 |
| Senaryo | **Claude API** | 9 uzun video × ~4K token | ~$2-6 |
| Seslendirme | **Kokoro TTS** (yerel) | CPU'da çalışır, açık kaynak | **$0** |
| Görüntü | **Ekran kaydı** (OBS) | Nişin doğası — sınırsız, bedava | **$0** |
| Ek görsel | Pexels / Pixabay API | Ücretsiz lisans | **$0** |
| Montaj | **FFmpeg** | Endüstri standardı, betiklenebilir | **$0** |
| Altyazı | **faster-whisper** (yerel) | Ses→metin, çok dilli | **$0** |
| Thumbnail | **Pillow** + marka paleti | Şablon değil, parametrik kompozisyon | **$0** |
| SEO | Claude API + YouTube API | Başlık/açıklama/etiket | ~$1-2 |
| Yükleme | YouTube Data API v3 | Resmî, ücretsiz | **$0** |
| Analitik | YouTube Analytics API | Ücretsiz | **$0** |
| **TOPLAM** | | | **~$5-15/ay** |

**Bütçenin ~%70'i kullanılmadan kalıyor.** Bu bilinçli: ilk gelir gelene kadar sıfıra yakın maliyetle çalış, sonra kalan payı büyümeyi hızlandıran yerlere aktar (bkz. §6).

### Neden ElevenLabs değil

| | ElevenLabs | Kokoro |
|---|---|---|
| Maliyet | ~$165/1M karakter (~$22/ay plan = 100 dk) | **$0** |
| Donanım | Bulut | **CPU yeter** — GPU gerekmez |
| Kalite | Referans | Karşılaştırılabilir |

2026'da açık kaynak TTS ticari araçları yakaladı: Resemble AI'ın kör testinde dinleyiciler **%65.3 Chatterbox**, %24.5 ElevenLabs tercih etti. Kokoro 82M parametreyle CPU'da çalışıyor ve YouTube anlatımı için özellikle öneriliyor.

**Öneri:** Kokoro ile başla. Ses kalitesi kanalın büyümesini engelliyorsa (analitikte izleyici kaybı ilk 30 saniyede yoğunlaşıyorsa) Chatterbox'a geç — o da ücretsiz.

---

## 2. Sert tavan: API kotası

```
Günlük kota                        10.000 birim
Video yükleme                       1.600 birim  →  6 yükleme/gün teorik tavan
Arama (search.list)                   100 birim/çağrı
Video detayı (videos.list)              1 birim/çağrı
```

Gerçekçi günlük bütçe:

| İş | Çağrı | Birim |
|---|---|---|
| 2 video yükleme | 2 × 1.600 | 3.200 |
| Rakip/trend taraması | 30 × 100 | 3.000 |
| Analitik çekme | ~200 × 1 | 200 |
| Güvenlik payı | | ~3.600 |

→ **Günde 2 yükleme rahat, 3 sıkışık, 4+ imkânsız.** Planlanan tempo (haftada 2 uzun + 3 Shorts) kotanın çok altında.

Kota artırımı Google Cloud Console'dan istenebilir ama inceleme haftalar sürüyor ve yeni kanallar için onay beklenmemeli.

---

## 3. Günlük akış

```
  ┌─ OTOMATİK (gece, sen uyurken) ──────────────────────────┐
  │                                                          │
  │  1. Trend & rakip taraması      YouTube API              │
  │  2. Video fikri üret            Claude API               │
  │  3. Senaryo yaz                 Claude API               │
  │  4. Seslendirme                 Kokoro (yerel)           │
  │  5. Ekran kaydını kes/birleştir FFmpeg                   │
  │  6. Altyazı üret (EN + TR)      faster-whisper           │
  │  7. Thumbnail üret (3 varyant)  Pillow                   │
  │  8. Başlık/açıklama/etiket      Claude API               │
  │                                                          │
  │             ↓ hepsi ONAY KUYRUĞUNA düşer                 │
  └──────────────────────────────────────────────────────────┘
                            ↓
  ┌─ SEN (~15 dakika) ───────────────────────────────────────┐
  │                                                          │
  │  • Senaryoyu oku, ÖZGÜN KATKINI ekle                     │
  │  • 3 thumbnail'dan birini seç                            │
  │  • Başlığı onayla veya değiştir                          │
  │  • 6 maddelik politika kontrol listesini işaretle        │
  │  • "Yayınla" veya "Reddet"                               │
  │                                                          │
  └──────────────────────────────────────────────────────────┘
                            ↓
  ┌─ OTOMATİK ───────────────────────────────────────────────┐
  │  9. Zamanlanmış yükleme        YouTube API               │
  │ 10. 48 saat sonra performans raporu                      │
  └──────────────────────────────────────────────────────────┘
```

**Kritik tasarım kararı:** 8. adımdan sonra hiçbir şey otomatik yayımlanmaz. Onay kuyruğu atlanabilir bir aşama değil, kodda zorunlu bir kapı — 6 maddelik kontrol listesi ([02 §6](02-politika-riskleri.md)) işaretlenmeden `upload` çağrısı yapılmaz.

Bu, orijinal isteğindeki "hiç karışmayayım"dan sapıyor. Sapmanın sebebi §7'de.

---

## 4. Thumbnail: şablon değil, parametrik

Her video için 3 varyant üretilir, sen birini seçersin. Varyantlar aynı şablonun renk değişimi **değil** — farklı kompozisyon kuralları:

| Varyant | Kompozisyon |
|---|---|
| A | Büyük sayı/sonuç odaklı (`6 HOURS → 20 MIN`) |
| B | Önce/sonra bölünmüş ekran |
| C | Tek büyük soru/iddia + araç logosu |

Ortak kurallar: marka paleti (amber `#F5A524` vurgu), maksimum 4 kelime, minimum 90px yazı yüksekliği (telefonda okunabilirlik), yüksek kontrast.

**A/B testi.** YouTube'un yerleşik thumbnail testi özelliği varsa onu kullan — 3 varyantı da yükle, YouTube kazananı seçsin. Yoksa: ilk 48 saatte CTR %4'ün altındaysa thumbnail'ı değiştir.

---

## 5. Donanım gereksinimi

Sistem senin makinende veya ucuz bir VPS'te çalışır:

| Bileşen | Minimum | Not |
|---|---|---|
| CPU | 4 çekirdek | Kokoro ve FFmpeg CPU'da çalışır |
| RAM | 8 GB | 16 GB rahat |
| Disk | 100 GB | Ham ekran kayıtları yer kaplar |
| GPU | **Gerekmez** | Bilinçli seçim — maliyeti sıfırda tutar |
| OS | Linux / macOS / WSL | FFmpeg ve Python her üçünde de çalışır |

VPS gerekirse: $5-6/ay'lık bir sunucu (2 vCPU / 4 GB) yeter, ama render süresi uzar. **Öneri: kendi bilgisayarında başla**, gece çalışacak şekilde zamanla.

---

## 6. Gelir geldikçe bütçe nereye gider

Bütçenin kullanılmayan ~$35'ı, ilk gelir sonrası şu sırayla değerlendirilmeli:

| Öncelik | Harcama | Neden bu sırada |
|---|---|---|
| 1 | Araç abonelikleri (n8n Cloud, Make) | İçeriğin kendisi — video çekmek için gerekli |
| 2 | Thumbnail için stok görsel (~$10/ay) | CTR doğrudan izlenmeyi çarpar |
| 3 | TTS yükseltmesi (gerekirse) | Yalnızca analitik ses kaynaklı kayıp gösteriyorsa |
| 4 | Trend/SEO aracı (vidIQ, TubeBuddy) | Ay 6'dan önce gereksiz — veri yokken analiz edilecek şey yok |
| 5 | AI video üretimi | **En son.** $45/dk; ancak kanal aylık $2K+ üretirken mantıklı |

---

## 7. Neden tam otomasyon değil — bir kez daha

Orijinal istekte "her şeyi otomatik yönet, ben sadece sonucu göreyim" vardı. Teknik olarak bu sistem kurulabilir: 8. adımdan sonra `upload` çağrısını doğrudan bağlamak 10 satırlık iş.

Bağlamıyoruz, çünkü YouTube'un **inauthentic content** politikası sıfır insan katkısıyla üretilen seri içeriği YPP'den çıkarıyor: uyarı → 90 gün askı → kalıcı çıkarma. Yani tam otomasyon, kanalın gelir üretme hakkını kaybetmesinin en kısa yolu.

Sistem otomasyonu **üretimin %95'inde** maksimuma çıkarıyor. Kalan %5 — günde 15 dakika — kanalın para kazanma hakkını koruyan şey. Bu bir tasarım tercihi değil, politikanın dayattığı bir kısıt.

---

## 8. Faz 2'de yazılacaklar

```
pipeline/
  research.py     trend + rakip tarama, fikir üretimi
  script.py       senaryo (hook → gelişme → CTA)
  voice.py        Kokoro TTS + normalizasyon
  video.py        FFmpeg montaj, ekran kaydı kesme, Shorts dikey format
  subtitles.py    faster-whisper → SRT (EN + TR)
  thumbnail.py    3 varyant, marka paleti
  seo.py          başlık/açıklama/etiket/hashtag
  review.py       ONAY KUYRUĞU — 6 maddelik kapı
  upload.py       YouTube Data API, kota takibi
  report.py       48 saat sonrası performans raporu
config/
  channel.yaml    kanal kimliği, palet, tempo
  prompts/        senaryo ve SEO promptları
```

Kurulum talimatları, `.env` şablonu ve OAuth adımları da Faz 2'de.

---

Önceki: [04 — Kanal Kurulum Paketi](04-kanal-kurulum-paketi.md) · Sonraki: [06 — Yol Haritası](06-yol-haritasi.md)
