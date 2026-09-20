# Evden Dropshipping Başlangıç Sistemi

Sıfırdan, evden, bilgisayar başında dropshipping kurma rehberi.
**AutoDS** ile ürün bulup **Shopify**'a eklemek, **sosyal medyadan** satmak.

Hedef pazar **ABD/Avrupa**, işletme merkezi **Türkiye**.
Hiç bilgi gerektirmez — her şey sıfırdan anlatılır.

---

## Nereden başlamalı

Dokümanları **sırayla** oku. Her biri bir öncekinin kararına dayanıyor.

| # | Doküman | İçerik |
|---|---------|--------|
| **00** | [Başla Burada](docs/00-basla-burada.md) | **İlk bunu oku.** İş nasıl para kazanır, sen ne yapacaksın |
| **01** | [Bütçe Ne Kadar](docs/01-butce-ne-kadar.md) | **Tam rakam.** 4 aşama, 3 senaryo, başa baş hesabı |
| 02 | [Dropshipping Nedir](docs/02-dropshipping-nedir.md) | Para akışı, AutoDS ne yapar — ve **ne yapmaz** |
| 03 | [Ürün Seçimi](docs/03-urun-secimi.md) | Kazanan ürünün 6 şartı, puanlama aracı, satılmayacaklar |
| 04 | [Rakip Analizi](docs/04-rakip-analizi.md) | Rakibini **bedava** röntgenleme |
| 05 | [Shopify Kurulumu](docs/05-shopify-kurulumu.md) | Mağaza açma, **$1 promosyonu** dahil |
| 06 | [AutoDS Kurulumu](docs/06-autods-kurulumu.md) | Bağlama, ürün ekleme, otomasyon |
| 07 | [Ödeme ve Şirket](docs/07-odeme-ve-sirket.md) | ⚠️ İşin en pahalı kapısı — dürüst anlatım |
| 08 | [Sosyal Medya ve Reklam](docs/08-sosyal-medya-ve-reklam.md) | Önce bedava TikTok, sonra ücretli reklam |
| 09 | [İlk 30 Gün](docs/09-ilk-30-gun.md) | Gün gün takvim, her gün tek görev |

**Az vaktin varsa:** [00](docs/00-basla-burada.md) → [01](docs/01-butce-ne-kadar.md) → [09](docs/09-ilk-30-gun.md)

---

## Sonuç, tek bakışta

| Karar | Sonuç |
|---|---|
| **Hedef pazar** | **ABD / Avrupa** — Türkiye'ye AutoDS ile satış gümrük nedeniyle kapalı |
| **Araç seti** | Shopify + AutoDS + TikTok |
| **Araç maliyeti** | ~**$100** (ilk 3 ay) |
| **Reklam** | $300 minimum · önce **bedava** TikTok organik |
| **Şirket** | ⚠️ Zorunlu · ~39-45K TL (3 ay) · Bağ-Kur'suz ~10-15K TL |
| **En güçlü hamle** | **SGK'lı bir iş** → Bağ-Kur düşer → **~29.232 TL** tasarruf |
| **İlk satış hedefi** | 30 gün |
| **Başa baş hedefi** | 6. ay |

---

## ⚠️ Bilmezsen para kaybettiren 3 gerçek

**1. Türkiye'ye AutoDS ile satış yapılamıyor.**
6 Şubat 2026'da gümrük muafiyeti 0 €'ya indi, basitleştirilmiş beyan kaldırıldı.
Türk müşteri her paket için **noterden gümrük müşavirine vekalet** vermek zorunda.
Çözüm: ABD/Avrupa'ya sat — ürün Çin'den doğrudan müşteriye gider, Türkiye'ye uğramaz.

**2. PayPal, Stripe ve Shopify Payments Türkiye'de yok.**
iyzico/PayTR kullanacaksın — **ve hepsi şirket istiyor.** Shopify ayrıca **%2**
işlem ücreti kesiyor. Gerçek ödeme maliyetin ~%3,79.

**3. Bağ-Kur tek başına 3 ayda 29.232 TL.**
Genç girişimci **prim muafiyeti 1 Ocak 2026'da kaldırıldı.**
(Gelir vergisi istisnası — 3 yıl, 400.000 TL — **hâlâ geçerli**, kaçırma.)

---

## Araçlar

### Ürün puanlama
Ürün fikrini gir, satılır mı söylesin. Tablolar `data/urun-kriterleri.yaml`'dan üretilir.

```bash
pip install pyyaml

python3 eticaret/scripts/urun-puanla.py           # tabloyu dokümana yaz
python3 eticaret/scripts/urun-puanla.py --print   # sadece ekrana bas
python3 eticaret/scripts/urun-puanla.py --check   # doküman veriyle uyumlu mu
```

**Önceliğin farklıysa** — örneğin kâr marjı görsellikten önemliyse —
`data/urun-kriterleri.yaml` içindeki `weights` bloğunu düzenle ve scripti çalıştır.
Sıralama kendini yeniden hesaplar.

### Kâr hesaplama
Gerçekten kâr ediyor musun, başa baş kaç sipariş — hepsini hesaplar.

```bash
# Reklam maliyetini bilmiyorsan, üst sınırı söyler:
python3 eticaret/scripts/kar-hesapla.py --alis 4.5 --satis 24.9

# Tam senaryo:
python3 eticaret/scripts/kar-hesapla.py --alis 4.5 --satis 24.9 --reklam 8 \
    --sabit-usd 40 --sabit-tl 11500 --kur 42
```

---

## Şablonlar

| Şablon | Ne için |
|---|---|
| [Açılış kontrol listesi](sablonlar/magaza-acilis-kontrol-listesi.md) | Yayına almadan önce 30 madde |
| [Müşteri mesajları](sablonlar/musteri-mesaj-sablonlari.md) | Kargo gecikti, iade, hasar — hazır cevaplar |
| [Reklam metinleri](sablonlar/reklam-metni-sablonlari.md) | Video senaryoları, başlıklar, ürün sayfası |

---

## Sayılar denetlenebilir

`docs/03-urun-secimi.md` içindeki tablolar elle yazılmadı —
`data/urun-kriterleri.yaml`'dan üretildi. `--check` ile doğrulanabilir.

Her sayısal iddianın kaynağı `data/kaynaklar.yaml` içinde, araştırma tarihiyle
birlikte (**20 Eylül 2026**).

⚠️ **Gümrük kuralları, platform fiyatları ve reklam maliyetleri hızlı değişir —
6 ayda bir yeniden doğrula.**

---

## Bu rehberin kapsamı dışında

| İstenen | Durum | Neden |
|---|---|---|
| Mağazayı açmak, şirketi kurmak | ❌ | Senin e-postan, kartın, kimliğin ve ıslak imzanla olmalı |
| Garantili kazanan ürün listesi | ❌ | Öyle bir şey yok — **avlanmayı** öğrettim, balık vermedim |
| Reklamları yönetmek | ❌ | Reklam hesabı senin adına, senin kartınla |
| 25.000 TL'ye tam yasal kurulum | ⚠️ | Matematiksel olarak sığmıyor — [01'de](docs/01-butce-ne-kadar.md) 3 çözüm yolu var |
| Kâr garantisi | ❌ | Kimse veremez. Ama riski en aza indiren yolu yazdım |

Son satır bu rehberin en önemli tasarım kararı: **sana ürün listesi değil,
ürün bulma yöntemi verildi.** Listeler 6 ayda eskiyor; yöntem eskimiyor.
