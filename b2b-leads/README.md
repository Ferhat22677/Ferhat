# B2B Müşteri Bulma Sistemi — Avustralya & Almanya

Freelance web/mobil geliştirme hizmetleri için doğrulanmış potansiyel müşteri hattı.
**Araştırma tarihi: 19 Ağustos 2026.**

## Yöntem

Arama motoruna "web sitesi olmayan işletme" diye sormak işe yaramıyor — arama
motorları tam tersini yüzeye çıkarır. Bu yüzden hat ters kurgulandı:

```
dizinden aday havuzu  ->  her aday tek tek doğrulanır  ->  site ham HTML üzerinden ölçülür
(gelbeseiten.de,          (işletme gerçek mi,             (viewport, @media, jQuery
 localsearch.com.au)       hâlâ aktif mi)                  sürümü, yanıt süresi, telif yılı)
```

Dizinlerdeki "website yok" işareti **kanıt değil, sadece adaydır**. Berlin restoran
listesinde bu işaretle bir federal bakanlık ve muhtemelen sitesi olan ünlü bir
restoran çıktı. Her kayıt elle doğrulandı.

## Neden ölçüm, tahmin değil

`scripts/` altındaki üç script iddiaları sert veriye bağlar:

| Script | Ne yapar |
|---|---|
| `grade.sh` | Yanıt süresi, HTML boyutu, viewport, platform, Flash/jQuery 1.x, telif yılı, e-posta, rezervasyon sinyali |
| `resp.sh`  | **Harici CSS dosyalarını da indirip** gerçek `@media` sayısını çıkarır |
| `de.sh`    | Alman siteleri + Impressum sayfasından yasal zorunlu e-posta çıkarımı |

`resp.sh` kritik: ana sayfada 0 inline media query gören biri "mobil uyumsuz"
sanır. Harici CSS indirilince Berlin'deki üç salonun da responsive olduğu görüldü.
**Bu test olmasaydı üç işletmeye yanlış iddiayla e-posta gidecekti.**

Mobil uyumsuzluk iddiası bu yüzden yalnızca tek işletme için kullanıldı:
Der Goldene Hahn — sıfır viewport meta + 18 kez sabit `width: 800px`.

## İki hat

Veri setinde `hat` sütunu var, çünkü puanlama formülü ile e-posta erişilebilirliği
ters yönde çalışıyor:

- **Hat A — e-posta doğrulandı (6 işletme).** Sitesi var ama sorunlu. Gmail taslağı
  üretilebilir. Almanya'da Impressum (§5 TMG) yasal zorunluluk olduğu için e-posta
  bulma sorunu Alman tarafında tamamen çözülüyor.
- **Hat B — e-posta yok (11 işletme).** Sitesi hiç yok veya ölü. En yüksek skorlar
  burada, ama kamuya açık e-posta adresleri de yok. Bunlar telefon / Instagram DM /
  yerinde ziyaret hattı. Tahmini adres üretilmedi; hepsi `EMAIL NOT FOUND`.

Yapısal neden basit: **sitesi olmayan işletmenin yayınlanmış e-postası da yoktur.**
Puanlama formülü "web sitesi yok" için +25 verirken, tam da o işletmeleri
e-postayla erişilemez kılıyor.

## Dosyalar

| Dosya | İçerik |
|---|---|
| `data/leads.csv` | 17 doğrulanmış işletme, kanıt sütunuyla birlikte |
| `data/contacted.csv` | Mükerrer engelleme defteri — taslak oluşturulan her işletme buraya yazılır |
| `emails/` | Kişiselleştirilmiş taslaklar (Almanca/İngilizce) |
| `scripts/` | Ölçüm araçları |

## Uyum notu

- Almanya: soğuk B2B e-postası UWG §7 kapsamında sıkı düzenlenmiş; kamuya açık
  adres tek başına hukuki dayanak sayılmaz. Bu yüzden Alman tarafı **seçici**
  tutuldu, hacim değil.
- Avustralya: Spam Act 2003 — kamuya açık iş adresi + işletmenin faaliyetiyle
  ilgili teklif "inferred consent" sayılabilir; gönderen kimliği ve opt-out zorunlu.
- Her taslakta opt-out satırı var. Tahmini/üretilmiş e-posta adresi kullanılmadı.

## Dil kuralı (zorunlu)

Müşteriye giden **her şey** işletmenin kendi dilinde yazılır. İstisna yok.

| Ülke | E-posta dili | Hitap / kapanış |
|---|---|---|
| Almanya, Avusturya, İsviçre (DE) | Almanca | `Guten Tag,` … `Freundliche Grüße` |
| Avustralya, İngiltere | İngilizce | `Hello,` … `Kind regards,` |
| Hollanda | Hollandaca (veya İngilizce, kabul görüyor) | `Goedendag,` … `Met vriendelijke groet` |

Bu kural **imza bloğunu da kapsar.** Almanca bir mektubun altında Türkçe bir
etiket durması metnin şablondan üretildiğini ele verir ve güveni kırar.

**Yürürlükteki imza (Ferhat'ın kararı):** yalnızca `Ferhat`. Telefon numarası
yok. Alıcı doğrudan yanıtladığında mesaj zaten gönderen Gmail adresine düşüyor,
yani iletişim yolu açık.

```
Freundliche Grüße        Kind regards,
Ferhat                   Ferhat
```

Türkçe yalnızca **iç dokümanlarda** kullanılır: `README.md`, `leads.csv`,
`hat-B-arama-listesi.md` ve sohbetteki özetler. Bunlar Ferhat'ın kendi çalışma
materyali, müşteriye gitmez.

### Çıplak alan adı yazma

Gmail, gövdedeki çıplak alan adlarını (`ornek.com.au`) otomatik olarak
`https://www.google.com/url?q=...&source=gmail&ust=...` sarmalayıcısına çevirir.
Düz metin gövdede bu, uzun ve spam görünümlü bir bağlantı olarak okunur.

Bu yüzden gövdede alan adı yazmak yerine işletmeyi tarif et:
"Ihren Internetauftritt", "die Website Ihres Salons", "your website".
Sorunun konusu alan adının kendisiyse (bkz. AU-09 Merlot), adı tarif ederek geç:
"the merlotresidential address, not the current one".
