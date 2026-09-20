# Ferhat · Projeler

Bu repoda iki bağımsız proje var. Her biri kendi dokümanları, verisi ve
scriptleriyle ayrı çalışır.

| Proje | Ne | Durum |
|---|---|---|
| 🛒 **[E-Ticaret / Dropshipping](eticaret/README.md)** | AutoDS + Shopify ile evden dropshipping. ABD/Avrupa pazarı | Strateji ve kurulum rehberi hazır |
| 📹 **[YouTube Büyüme Sistemi](#-youtube-büyüme-sistemi)** | Yüz göstermeden İngilizce YouTube kanalı | Faz 1 (strateji) hazır |

---

## 🛒 E-Ticaret / Dropshipping

Sıfırdan, evden, bilgisayar başında dropshipping kurma rehberi. **AutoDS** ile
ürün bulup **Shopify**'a eklemek, **sosyal medyadan** satmak. Hedef pazar
ABD/Avrupa, işletme merkezi Türkiye. Hiç bilgi gerektirmez.

**→ [eticaret/README.md](eticaret/README.md)**

| Karar | Sonuç |
|---|---|
| Hedef pazar | **ABD / Avrupa** — Türkiye'ye AutoDS ile satış gümrük nedeniyle kapalı |
| Araç maliyeti | ~**$100** (ilk 3 ay) |
| Şirket | ⚠️ Zorunlu · ~39-45K TL (3 ay) · Bağ-Kur'suz ~10-15K TL |
| En güçlü hamle | **SGK'lı bir iş** → Bağ-Kur düşer → **~29.232 TL** tasarruf |
| İlk satış hedefi | 30 gün |

```bash
python3 eticaret/scripts/urun-puanla.py --print    # ürün fikirlerini puanla
python3 eticaret/scripts/kar-hesapla.py --alis 4.5 --satis 24.9 --reklam 8
```

---

## 📹 YouTube Büyüme Sistemi

Sıfırdan İngilizce (ABD/İngiltere hedefli), yüz göstermeden yönetilen bir YouTube kanalı kurma ve büyütme projesi. Bütçe **$0-50/ay**, günlük insan müdahalesi **~15 dakika**.

**Faz 1 (bu repo): strateji ve niş analizi.** Faz 2: üretim hattının kodu.

---

## Nereden başlamalı

Dokümanları **sırayla** oku — her biri bir öncekinin kararına dayanıyor.

| # | Doküman | İçerik |
|---|---|---|
| 01 | [Pazar Analizi](docs/01-pazar-analizi.md) | 2026 CPM/RPM verileri, dil seçimi, AI video maliyeti, API kotası |
| 02 | [Politika Riskleri](docs/02-politika-riskleri.md) | **En önemli belge.** Inauthentic content politikası, hayatta kalma kuralları |
| 03 | [Niş Analizi](docs/03-nis-analizi.md) | 20 kanal fikri, karşılaştırma tablosu, öneri |
| 04 | [Kanal Kurulum Paketi](docs/04-kanal-kurulum-paketi.md) | İsim, açıklama, SEO, ilk 30 video, açılış kontrol listesi |
| 05 | [Üretim Hattı](docs/05-uretim-hatti.md) | Araç zinciri, gerçek maliyet, günlük akış |
| 06 | [Yol Haritası](docs/06-yol-haritasi.md) | 18 aylık takvim, kilometre taşları, çıkış kriterleri |

**Az vaktin varsa:** [02](docs/02-politika-riskleri.md) → [03'ün öneri bölümü](docs/03-nis-analizi.md#öneri) → [04](docs/04-kanal-kurulum-paketi.md).

---

## Sonuç, tek bakışta

| Karar | Sonuç |
|---|---|
| **Dil / pazar** | İngilizce, ABD/İngiltere — CPM 10-20 kat daha yüksek |
| **Niş** | **No-Code Automation Builds** (skor 8.62/10) |
| **Kanal adı** | **The Glue Layer** |
| **Tempo** | Haftada 2 uzun video + 3 Shorts |
| **Aylık maliyet** | ~$5-15 (bütçenin çok altında) |
| **Monetizasyon** | Ay 6-12 |
| **Gelir hedefi** | $10K/ay ≈ ayda 500K izlenme (10M değil — bkz. [06](docs/06-yol-haritasi.md)) |

---

## Repo yapısı

```
docs/       01-06 numaralı strateji dokümanları
data/
  niches.yaml    20 nişin ham verisi — TEK doğruluk kaynağı
  sources.yaml   her sayısal iddianın kaynak URL'i
brand/      logo-icon.svg · logo.svg · banner.svg  (düzenlenebilir vektör)
scripts/
  score.py       sıralamayı niches.yaml'dan üretir
```

---

## Sayılar denetlenebilir

[03](docs/03-nis-analizi.md)'teki sıralama tabloları elle yazılmadı; `data/niches.yaml`'dan üretildi.

```bash
pip install pyyaml

python3 scripts/score.py           # tabloları yeniden üret
python3 scripts/score.py --check   # doküman veriyle uyumlu mu doğrula
python3 scripts/score.py --print   # sadece ekrana bas
```

**Önceliğin farklıysa** — örneğin gelirden çok viralliği önemsiyorsan — `data/niches.yaml` içindeki `weights` bloğunu düzenleyip scripti çalıştır. Sıralama kendini yeniden hesaplar.

Her sayısal iddianın kaynağı `data/sources.yaml` içinde, araştırma tarihiyle birlikte (7 Ağustos 2026). YouTube politikaları ve CPM'ler hızlı değişir — **6 ayda bir yeniden doğrula.**

---

## Marka varlıklarını kullanma

YouTube SVG kabul etmez, önce PNG'ye çevir:

```bash
pip install cairosvg

python3 -c "
import cairosvg
cairosvg.svg2png(url='brand/logo-icon.svg', write_to='avatar.png',
                 output_width=800, output_height=800)
cairosvg.svg2png(url='brand/banner.svg', write_to='banner.png',
                 output_width=2560, output_height=1440)
"
```

Detay ve güvenli alan kontrolü: [04 §7](docs/04-kanal-kurulum-paketi.md#7-marka-varlıkları).

---

## Bu fazın kapsamı dışında kalanlar

Dürüst olmak gerekirse, orijinal istekte olup burada **olmayan** şeyler:

| İstenen | Durum | Neden |
|---|---|---|
| Kanalı açmak, video yüklemek | ❌ | Geçici konteynerde çalışıyorum; oturum bitince yok oluyor. Kendi Google hesabınla senin yapman gerek |
| Günlük otomatik çalışma | ⏭ Faz 2 | Senin sunucunda + kendi OAuth kimlik bilgilerinle çalışmalı |
| AI video / animasyon / avatar | ❌ | $0-50 bütçeyle imkânsız — 1 dk Veo 3 ≈ $45 |
| Raster logo (PNG/JPG) | ⚠️ SVG olarak | Görüntü üretme aracım yok; SVG vektör, her boyutta keskin |
| Gerçek zamanlı rakip/trend analizi | ⏭ Faz 2 | YouTube API anahtarı gerekiyor |
| **%100 otomatik, sıfır müdahale** | ❌ **bilinçli olarak** | Kanalı demonetize eden şey tam olarak bu — [02](docs/02-politika-riskleri.md) |

Son satır projenin en önemli tasarım kararı. YouTube seri üretim, insan katkısı olmayan içeriği YPP'den çıkarıyor (uyarı → 90 gün askı → kalıcı çıkarma). Sistem üretimin %95'ini otomatikleştiriyor; kalan günlük 15 dakika, kanalın para kazanma hakkını koruyan şey.

---

## Faz 2 — sırada ne var

Niş onaylandıktan sonra kurulacak üretim hattı:

```
senaryo → seslendirme → montaj → altyazı → thumbnail → SEO
        → ONAY KUYRUĞU (senin 15 dakikan) → yükleme → rapor
```

Şartname: [05 §8](docs/05-uretim-hatti.md#8-faz-2de-yazılacaklar).
