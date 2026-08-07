# 01 — 2026 YouTube Pazar Analizi

> Bu dokümandaki her sayının kaynağı `data/sources.yaml` içinde.
> Araştırma tarihi: **7 Ağustos 2026**.

---

## 1. Gelirin tek en büyük belirleyicisi: izleyicinin nerede olduğu

Niş seçmeden önce verilmesi gereken karar bu, çünkü diğer her şeyi 10-20 kat çarpanla etkiliyor.

| Pazar | Tipik CPM | 1M izlenmenin karşılığı |
|---|---|---|
| ABD / İngiltere (İngilizce) | $10-50 | **$8.000-20.000** |
| Türkiye (Türkçe) | ~$1 | **$400-1.000** |

Türkiye dünyanın **4. büyük** YouTube izleyici kitlesi, ama RPM'i ABD'nin **%91 altında**. Sebep içerik kalitesi değil, reklamveren bütçesi: TL'nin değer kaybı ve enflasyon, reklamverenin gösterim başına ödediği tutarı doğrudan bastırıyor.

**Sonuç:** Aynı emek, aynı video sayısı, aynı izlenme — sadece dil farkıyla **10-20 kat** gelir farkı. Bu projede hedef pazar **ABD/İngiltere, dil İngilizce**.

Yüz göstermediğimiz için aksan/telaffuz dezavantajı da yok: seslendirme native İngilizce AI sesiyle yapılıyor.

---

## 2. Niş bazında CPM/RPM tablosu

Reklamverenin ödediği tutar, izleyicinin ticari değerine göre değişiyor. Bir "kredi kartı karşılaştırması" izleyicisi bankaya potansiyel olarak binlerce dolar değerinde; bir "komedi skeç" izleyicisi kimseye bir şey satmıyor.

| Kategori | CPM (ABD/İngiltere) | Not |
|---|---|---|
| Kredi kartları / sigorta | $20-50 | En üst bant |
| B2B yazılım / SaaS | $20-45 | Reklamveren başına LTV çok yüksek |
| Kişisel finans / yatırım | $15-45 | Yüksek CPM, acımasız rekabet |
| Hukuk / gayrimenkul | $12-40 | Yerel hizmet reklamları güçlü |
| **Eğitim & Bilim** | ~$18-20 | **Medyan RPM $10.22 — tüm kategorilerde 1.** |
| Teknoloji / AI araçları | $12-30 | Ekran kaydıyla üretimi bedava |
| Verimlilik / kariyer | $8-22 | Orta bant |
| Jeopolitik / tarih | $4-14 | Yüksek izlenme, düşük CPM |
| **Tüm nişlerin medyanı** | — | **RPM $2.30** |

Referans noktası: **Eğitim & Bilim'in medyan RPM'i ($10.22), genel medyanın ($2.30) 4 katından fazla ve çocuk içeriğinin ~30 katı.** En yüksek CPM'li nişler (finans, B2B, gayrimenkul), en düşüklerden (oyun, vlog, komedi) izlenme başına **10-20 kat** fazla kazandırıyor.

### Buradan çıkan operasyonel sonuç

Düşük CPM'li bir nişte 1 milyon izlenme, yüksek CPM'li bir nişte 50-100 bin izlenmeyle aynı parayı getiriyor. **İzlenme peşinde koşmak yerine doğru izleyiciyi hedeflemek, bu bütçe ve zaman kısıtında tek mantıklı strateji.**

---

## 3. Üretim maliyeti gerçeği: AI video neden kapsam dışı

Aylık $0-50 bütçeyle tam AI video üretimi matematiksel olarak mümkün değil:

| Model | Saniye başı | 1 dakika video |
|---|---|---|
| Veo 3 (1080p Pro) | ~$0.75 | **~$45** |
| Veo 3 (720p Standard) | ~$0.10 | ~$6 |
| Sora 2 | ~$0.10 | ~$6 |
| Kling 3.0 | $0.09-0.14 | ~$5-8 |

Ayrıca ses genelde ayrı üretiliyor: +$0.01-0.05/sn.

En ucuz seçenekle bile 10 dakikalık tek bir video **$50-60** — yani tüm aylık bütçe, tek video için. Günde 1 video hedefi için bu rakam ayda **$1.500-1.800**'e çıkıyor.

**Sonuç:** Bu projede AI video üretimi yok. Görsel kaynağı olarak **ekran kaydı** (maliyeti sıfır, sınırsız) ve ücretsiz stok kütüphaneleri kullanılıyor. Bu, niş seçimini doğrudan şekillendiriyor — ayrıntı: `03-nis-analizi.md`.

### Seslendirmede durum tam tersi

Video pahalı, ses artık bedava. Açık kaynak TTS 2026'da ticari araçları yakaladı:

- **Kokoro** — 82M parametre, **CPU'da çalışıyor**, kendi makinende ücretsiz. Kalite olarak çok daha büyük modellerle karşılaştırılabilir; YouTube/podcast/sesli kitap anlatımı için öneriliyor.
- **Chatterbox** — Resemble AI'ın kör testinde dinleyiciler **%65.3 oranında Chatterbox'ı**, %24.5 oranında ElevenLabs'i tercih etti.
- Maliyet farkı: Fish Audio ~$15/1M karakter, **ElevenLabs ~$165/1M karakter**, Kokoro **$0**.

Yani $22/ay'lık ElevenLabs aboneliğine gerek yok. Detay: `05-uretim-hatti.md`.

---

## 4. Sert tavan: YouTube API kotası

Ne kadar otomasyon kurulursa kurulsun aşılamayan bir sınır var:

- Google Cloud projesi başına **günlük 10.000 birim** (Pasifik saatiyle gece yarısı sıfırlanır)
- Video yükleme: **1.600 birim**
- → **Günde en fazla 6 yükleme**

Üstelik bu, arama/analitik çağrıları için hiç birim ayırmazsak geçerli. Gerçekte trend analizi ve rakip takibi de kota harcadığı için pratik tavan **günde 3-4 yükleme**.

Daha yüksek kota Google Cloud Console üzerinden başvuruyla alınabiliyor, ama inceleme süreci haftalar sürüyor ve yeni kanallar için onay olası değil.

**Sonuç:** "Günde 10 video" tarzı planlar teknik olarak imkânsız. Yol haritası buna göre kuruldu.

---

## 5. Taban oranlar — beklenti kalibrasyonu

Bu bölüm hedefleri küçültmek için değil, **takvimi doğru kurmak** için.

| Gerçek | Kaynak |
|---|---|
| Faceless/otomasyon kanallarının **%3'ü** monetizasyona ulaşıyor | frameloop |
| **%97'si** üretim maliyetini bile çıkaramıyor | frameloop |
| Monetizasyon eşiği tipik olarak **6-12 ayda** geçiliyor | virvid |
| Ay 1-3: çoğu video **<100 izlenme** | virvid |
| Ay 4-6: **500-800 abone** | virvid |
| İlk ödemeler: **$50-500/ay** | virvid |
| Ay 12-18: **$500-5.000/ay** | virvid |

Monetizasyon eşiği: **1.000 abone + 12 ayda 4.000 geçerli izlenme saati**, veya **90 günde 10 milyon geçerli Shorts izlenmesi**.

### Bu neden %97 başarısız oluyor?

Üç sebep, üçü de bu projede doğrudan adreslendi:

1. **Yanlış niş** — düşük CPM'li kategoride izlenme kovalamak. → Niş seçimi veriyle yapıldı (`03`).
2. **Politika ihlali** — tam otomatik seri üretim, YPP'den çıkarılma. → `02-politika-riskleri.md`.
3. **Erken bırakma** — 3. ayda sonuç göremeyip vazgeçmek. → Yol haritasında aylık kilometre taşları ve net çıkış kriterleri (`06`).

---

## Özet

| Bulgu | Karar |
|---|---|
| ABD/İngiltere CPM'i Türkiye'nin 10-20 katı | Kanal dili **İngilizce** |
| Niş CPM farkı 10-20 kat | Yüksek CPM'li niş, izlenme değil |
| AI video 1 dk = $5-45 | AI video **yok**, ekran kaydı + ücretsiz stok |
| Açık kaynak TTS ticari kaliteyi yakaladı | **Kokoro TTS**, $0 |
| API kotası günde 6 yükleme | Tempo **günde ≤2 video** planlandı |
| Monetizasyon 6-12 ay | Yol haritası **18 aylık**, ara hedefli |

Sonraki: [02 — Politika Riskleri](02-politika-riskleri.md)
