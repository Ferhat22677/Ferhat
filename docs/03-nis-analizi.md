# 03 — 20 Kanal Fikri: Karşılaştırmalı Analiz

> Aşağıdaki tablolar **elle yazılmadı.** `data/niches.yaml` içindeki ham
> girdilerden `scripts/score.py` ile üretildi. Ağırlıkları değiştirip yeniden
> çalıştırarak sıralamayı kendi önceliklerine göre yeniden hesaplayabilirsin.

## Filtre

20 fikrin tamamı şu dört kısıttan geçti:

| Kısıt | Gerekçe |
|---|---|
| **İngilizce, ABD/İngiltere** | CPM 10-20 kat daha yüksek ([01](01-pazar-analizi.md)) |
| **Yüz göstermeden** | Talep edilen çalışma biçimi |
| **$0-50/ay** | AI video üretimi hariç; görsel kaynağı ücretsiz olmalı |
| **Günde ~15 dk insan onayı** | Politika uyumu için zorunlu ([02](02-politika-riskleri.md)) |

Bu filtreyi geçemeyen popüler fikirler en altta, **"Neden elendi"** bölümünde.

---

<!-- SCORE_TABLE:START -->

### Sıralama

| # | Niş | Skor | Zorluk | Rekabet | Kazanç | Viral | Bütçe | Politika |
|---|-----|------|--------|---------|--------|-------|-------|----------|
| 1 | **Kodsuz otomasyon kurulumları** | **8.62** | 4/10 | 5/10 | 10.0/10 | 6/10 | 10/10 | 10/10 |
| 2 | **AI araçlarının gerçek iş görevlerinde test edilmesi** | **7.95** | 4/10 | 8/10 | 9.5/10 | 7/10 | 10/10 | 9/10 |
| 3 | **İş için Excel ve Google Sheets** | **7.78** | 3/10 | 7/10 | 9.5/10 | 5/10 | 10/10 | 8/10 |
| 4 | **Uygulamalı siber güvenlik ve dijital gizlilik** | **7.54** | 5/10 | 6/10 | 7.0/10 | 7/10 | 10/10 | 9/10 |
| 5 | **Bağımsız girişimci vaka analizleri** | **6.73** | 6/10 | 5/10 | 4.3/10 | 7/10 | 9/10 | 9/10 |
| 6 | **B2B yazılım incelemeleri ve karşılaştırmaları** | **6.50** | 5/10 | 6/10 | 4.3/10 | 4/10 | 10/10 | 9/10 |
| 7 | **Verimlilik sistemleri ve not tutma** | **6.49** | 3/10 | 8/10 | 5.3/10 | 6/10 | 10/10 | 7/10 |
| 8 | **Proje tabanlı Python ve veri analizi** | **6.42** | 5/10 | 7/10 | 4.5/10 | 4/10 | 10/10 | 9/10 |
| 9 | **Sade dille ABD hukuku** | **6.23** | 7/10 | 4/10 | 4.9/10 | 6/10 | 8/10 | 7/10 |
| 10 | **ABD'de yeni başlayanlar için kişisel finans** | **6.16** | 7/10 | 9/10 | 8.4/10 | 6/10 | 8/10 | 6/10 |
| 11 | **Teknoloji kariyeri ve mülakat hazırlığı** | **6.12** | 4/10 | 6/10 | 2.7/10 | 5/10 | 10/10 | 8/10 |
| 12 | **Veriye dayalı borsa analizleri** | **6.10** | 7/10 | 9/10 | 9.0/10 | 6/10 | 8/10 | 5/10 |
| 13 | **ABD sigorta sistemi açıklamaları** | **5.90** | 5/10 | 3/10 | 2.1/10 | 3/10 | 9/10 | 8/10 |
| 14 | **Jeopolitik ve ekonomi açıklamaları** | **5.72** | 6/10 | 7/10 | 4.8/10 | 8/10 | 7/10 | 6/10 |
| 15 | **Kredi kartı puanları ve seyahat hack'leri** | **5.71** | 7/10 | 7/10 | 5.1/10 | 5/10 | 8/10 | 7/10 |
| 16 | **Motion graphics ile bilim anlatımı** | **5.60** | 7/10 | 7/10 | 5.4/10 | 8/10 | 5/10 | 7/10 |
| 17 | **Kanıta dayalı sağlık ve uzun yaşam** | **4.97** | 7/10 | 8/10 | 4.8/10 | 7/10 | 6/10 | 5/10 |
| 18 | **Kamu malı arşivlerden tarih belgeselleri** | **4.92** | 6/10 | 7/10 | 2.1/10 | 7/10 | 7/10 | 6/10 |
| 19 | **ABD gayrimenkul yatırımı** | **4.41** | 6/10 | 8/10 | 2.3/10 | 5/10 | 6/10 | 6/10 |
| 20 | **E-ticaret ve Amazon FBA analizi** | **3.99** | 5/10 | 9/10 | 1.0/10 | 5/10 | 8/10 | 4/10 |

> Zorluk ve Rekabet'te **düşük iyidir**; diğer tüm sütunlarda yüksek iyidir. Skor bu yön farkını zaten düzeltir.

### İzlenme, üretim temposu ve gelir

| # | Niş | CPM | RPM | Video/ay | Günlük | Ort. izlenme (ay 6) | Ort. izlenme (ay 18) | Aylık gelir (ay 6-12) | Aylık gelir (ay 12-24) |
|---|-----|-----|-----|----------|--------|---------------------|----------------------|----------------------|------------------------|
| 1 | Kodsuz otomasyon kurulumları | $15-32 | $8.2 | 20 | 0.7 | 700 | 14K | $115 | **$5.5K** |
| 2 | AI araçlarının gerçek iş görevlerinde test edilmesi | $12-30 | $7.3 | 20 | 0.7 | 800 | 15K | $118 | **$5.3K** |
| 3 | İş için Excel ve Google Sheets | $10-22 | $5.6 | 22 | 0.7 | 900 | 18K | $111 | **$5.3K** |
| 4 | Uygulamalı siber güvenlik ve dijital gizlilik | $12-28 | $7.0 | 18 | 0.6 | 700 | 14K | $88 | **$4.2K** |
| 5 | Bağımsız girişimci vaka analizleri | $12-28 | $7.0 | 14 | 0.5 | 600 | 13K | $59 | **$3.1K** |
| 6 | B2B yazılım incelemeleri ve karşılaştırmaları | $20-45 | $11.4 | 14 | 0.5 | 500 | 8K | $80 | **$3.1K** |
| 7 | Verimlilik sistemleri ve not tutma | $8-18 | $4.5 | 20 | 0.7 | 800 | 16K | $73 | **$3.5K** |
| 8 | Proje tabanlı Python ve veri analizi | $10-25 | $6.1 | 18 | 0.6 | 700 | 12K | $77 | **$3.2K** |
| 9 | Sade dille ABD hukuku | $15-40 | $9.6 | 12 | 0.4 | 500 | 12K | $58 | **$3.3K** |
| 10 | ABD'de yeni başlayanlar için kişisel finans | $15-45 | $10.5 | 16 | 0.5 | 500 | 12K | $84 | **$4.8K** |
| 11 | Teknoloji kariyeri ve mülakat hazırlığı | $10-22 | $5.6 | 16 | 0.5 | 600 | 11K | $54 | **$2.4K** |
| 12 | Veriye dayalı borsa analizleri | $15-40 | $9.6 | 20 | 0.7 | 500 | 11K | $96 | **$5.1K** |
| 13 | ABD sigorta sistemi açıklamaları | $20-50 | $12.2 | 12 | 0.4 | 300 | 6K | $44 | **$2.1K** |
| 14 | Jeopolitik ve ekonomi açıklamaları | $6-14 | $3.5 | 14 | 0.5 | 1K | 28K | $49 | **$3.3K** |
| 15 | Kredi kartı puanları ve seyahat hack'leri | $25-50 | $13.1 | 12 | 0.4 | 400 | 9K | $63 | **$3.4K** |
| 16 | Motion graphics ile bilim anlatımı | $8-20 | $4.9 | 12 | 0.4 | 900 | 25K | $53 | **$3.5K** |
| 17 | Kanıta dayalı sağlık ve uzun yaşam | $10-25 | $6.1 | 14 | 0.5 | 700 | 16K | $60 | **$3.3K** |
| 18 | Kamu malı arşivlerden tarih belgeselleri | $4-10 | $2.4 | 12 | 0.4 | 1K | 30K | $29 | **$2.1K** |
| 19 | ABD gayrimenkul yatırımı | $12-30 | $7.3 | 14 | 0.5 | 450 | 9K | $46 | **$2.2K** |
| 20 | E-ticaret ve Amazon FBA analizi | $10-25 | $6.1 | 16 | 0.5 | 400 | 7K | $39 | **$1.6K** |

**Gelir sayıları nasıl hesaplandı**

- `RPM = CPM × 0.35` — YouTube'un %45 payı ve monetize
  edilmeyen gösterimler düşülmüş muhafazakâr katsayı.
- `Aylık reklam geliri = (video/ay × ortalama izlenme) ÷ 1000 × RPM`
- Ay 12-24 sütunu ayrıca sponsor + affiliate + dijital ürün gelirini içerir (reklam gelirinin **1.4** katı kabul edildi).

> **Ay 6-12 sütunu, monetizasyon eşiği (1.000 abone + 4.000 saat) GEÇİLDİKTEN sonrasını gösterir.** Eşiğe ulaşana kadar reklam geliri tam olarak **$0**'dır — tipik olarak ilk 6-12 ay. Bu sayıları takvimdeki 6. aya değil, monetizasyonun açıldığı aya yaz.

### Skorun ağırlıkları

| Boyut | Ağırlık | Neden bu ağırlık |
|-------|---------|------------------|
| earning | 0.25 | ay 12-24 gelir projeksiyonundan türetilir (CPM × izlenme × tempo) |
| policy_resilience | 0.20 | kanalın hayatta kalma faktörü; sıfırlanırsa diğerleri anlamsız |
| budget_fit | 0.18 | $0-50 sert kısıt — karşılanamayan niş plan dışı |
| opportunity | 0.15 | düşük rekabet, yeni kanalın tek gerçek avantajı |
| virality | 0.12 | büyüme hızı, ama tek başına gelir getirmez |
| ease | 0.10 | günde 15 dk onay modeline sığması gerek |

Ağırlıklar `data/niches.yaml` içinde. Önceliğin değişirse (örneğin virallik gelirden önemliyse) oradan düzenleyip `python3 scripts/score.py` çalıştır — tablolar kendini günceller.

<!-- SCORE_TABLE:END -->

---

## İlk 5 nişin detaylı profili

### 🥇 1. No-Code Automation Builds — *Kodsuz otomasyon kurulumları*

**Skor 8.62 · CPM $15-32 · Ay 12-24 projeksiyonu ~$5.5K/ay**

**Konumlandırma.** Küçük işletmelerin ve solo girişimcilerin gerçek problemlerini n8n, Zapier, Make gibi araçlarla çözen, çalışan otomasyonlar kuruyorsun. Her video bir "önce/sonra": elle yapılan 3 saatlik iş, 20 dakikada kurulan bir akışa dönüşüyor.

**Neden 1. sırada.** Üç faktör aynı anda mükemmele yakın:

- **Bütçe uyumu 10/10** — görsel kaynağın ekran kaydı. Stok görüntü maliyeti tam olarak $0, üstelik sınırsız.
- **Politika dayanıklılığı 10/10** — listedeki tek 10. Her video kanıtlanabilir özgün bir yapım; "seri üretim şablon" suçlaması yapısal olarak mümkün değil, çünkü çalışan bir sistem inşa ediyorsun.
- **Rekabet 5/10** — teknoloji nişleri arasında en az doymuş olanı.

**Örnek ilk 5 video başlığı:**
1. `I Automated My Entire Client Onboarding in n8n (Full Build)`
2. `Zapier vs Make vs n8n: I Built the Same Workflow in All Three`
3. `This 4-Step Automation Saves Me 6 Hours Every Week`
4. `Automate Your Invoicing Without Writing a Single Line of Code`
5. `I Replaced a $400/Month SaaS Tool With a Free n8n Workflow`

**Gelir modeli.**
| Kanal | Katkı | Not |
|---|---|---|
| Reklam | ~%30 | CPM üst-orta bantta |
| Affiliate | ~%30 | n8n/Make/Zapier ve entegre SaaS'ler, yıllık abonelikte %20-30 komisyon |
| Sponsor | ~%25 | SaaS şirketleri bu izleyiciyi doğrudan hedefler |
| Dijital ürün | ~%15 | Hazır workflow şablon paketi — üretim maliyeti sıfır, video zaten şablonu üretiyor |

**İlk 30 video nasıl üretilir.** "Şu iş kolunda şu tekrarlayan görev" formülüyle bir ızgara çıkar: 6 iş kolu (ajans, e-ticaret, danışmanlık, emlak, freelance, küçük üretim) × 5 tekrarlayan görev (onboarding, faturalama, lead takibi, raporlama, stok/randevu) = 30 video. Her hücre bağımsız bir video, hiçbiri diğerinin şablonu değil.

**Riskler.** Araçların arayüzü değişince eski videolar eskir — evergreen değil, bakım ister. Ayrıca ilk videolarda gerçekten çalışan otomasyon kurmak 15 dakikadan uzun sürer; öğrenme eğrisi ilk 4-6 haftada zaman maliyetini geçici olarak yükseltir.

---

### 🥈 2. AI Tools Tested for Real Business Tasks — *AI araçlarının gerçek görevlerde testi*

**Skor 7.95 · CPM $12-30 · Ay 12-24 projeksiyonu ~$5.3K/ay**

**Konumlandırma.** "En iyi 10 AI aracı" listesi **değil**. Tek bir araca tek bir gerçek görev veriyorsun, sonucu ölçüyorsun, işe yarayıp yaramadığını söylüyorsun.

**Ayrım noktası kritik.** Bu nişteki liste videoları tam olarak YouTube'un AI slop olarak işaretlediği şey. Ayrışmanın tek yolu ölçülebilir sonuç: "bu araç 40 sayfalık sözleşmeyi 3 dakikada özetledi, 2 maddeyi kaçırdı, işte hangileri."

**Örnek başlıklar:**
1. `I Gave 5 AI Tools the Same Real Client Brief. Only 2 Survived.`
2. `Can AI Actually Replace a Junior Analyst? I Tested It for 30 Days`
3. `The AI Tool I Cancelled After One Week (And What I Use Instead)`
4. `I Ran My Whole Week Through AI. Here's the Honest Cost Breakdown.`
5. `AI Meeting Notes: 6 Tools Tested on the Same Recording`

**Gelir modeli.** Affiliate ağırlıklı (AI araçlarının çoğu %20-30 komisyon veriyor) + sponsor + reklam.

**Riskler.** **Rekabet 8/10** — listedeki en doymuş ikinci niş. Ayrıca araçlar çok hızlı değişiyor; 6 aylık video kullanılamaz hale gelebiliyor. Buna karşılık trend rüzgârı arkanda: arama hacmi hâlâ büyüyor.

---

### 🥉 3. Excel & Google Sheets for Work — *İş için Excel ve Sheets*

**Skor 7.78 · CPM $10-22 · Ay 12-24 projeksiyonu ~$5.3K/ay**

**Konumlandırma.** İş yerinde gerçekten karşılaşılan tablo problemlerini çözen kısa, net eğitimler.

**Neden bu kadar yukarıda.** CPM listenin orta bandında ama üç şey telafi ediyor: **zorluk 3/10** (en kolay ikinci niş), **evergreen arama trafiği** (3 yıl önceki video hâlâ izlenir — YouTube'da nadir), ve ayda 22 video ile en yüksek sürdürülebilir tempo.

**En düşük riskli başlangıç seçeneği.** Hızlı sonuç görmek ve sistemi test etmek isteyen için doğru tercih; tavanı diğerlerinden düşük ama zemini çok daha sağlam.

**Örnek başlıklar:**
1. `The Excel Formula That Replaced 3 Hours of My Week`
2. `XLOOKUP vs VLOOKUP: When Each One Actually Wins`
3. `Build a Live Dashboard in Google Sheets in 12 Minutes`
4. `Stop Using Pivot Tables Wrong — 4 Mistakes I See Every Week`
5. `Clean Any Messy Spreadsheet With This 5-Step Routine`

**Gelir modeli.** Reklam + şablon satışı (dijital ürün burada çok güçlü: her video zaten bir şablon üretiyor) + kurs.

**Riskler.** Rekabet 7/10 ve dev kanallar var. Ayrışma, "iş yerinde gerçek problem" çerçevesinde ve tempoda.

---

### 4. Practical Cybersecurity & Digital Privacy — *Siber güvenlik ve gizlilik*

**Skor 7.54 · CPM $12-28 · Ay 12-24 projeksiyonu ~$4.2K/ay**

**Konumlandırma.** Teknik olmayan insanlar için uygulanabilir güvenlik: hesap ele geçirme, veri sızıntıları, gizlilik ayarları, dolandırıcılık yöntemleri.

**Güçlü yanı.** **Viral 7/10** — haber döngüsüne bağlanabiliyor. Büyük bir veri sızıntısı olduğunda 24 saat içinde video çıkarabilirsen normalin 10 katı izlenme mümkün. Sponsor tarafı da agresif: VPN ve parola yöneticisi şirketleri bu izleyici için yüksek bütçe ayırıyor.

**Örnek başlıklar:**
1. `Your Password Manager Isn't the Problem. This Setting Is.`
2. `I Checked What 12 Popular Apps Actually Send Home`
3. `The Phishing Email That Fooled a Security Team`
4. `Lock Down Your Google Account in 9 Minutes`
5. `What Actually Happens When Your Data Leaks`

**Riskler.** Teknik doğruluk zorunlu — hatalı güvenlik tavsiyesi itibar açısından geri dönüşsüz. "Hacking" çağrışımlı başlıklardan uzak durulmalı; reklamveren dostu olmayan sınıflandırma riski var.

---

### 5. Indie Founder Teardowns & Revenue Case Studies — *Girişimci vaka analizleri*

**Skor 6.73 · CPM $12-28 · Ay 12-24 projeksiyonu ~$3.1K/ay**

**Konumlandırma.** Kamuya açık gelir verisi paylaşan küçük yazılım/ürün işletmelerinin nasıl para kazandığının veri temelli analizi.

**Güçlü yanı.** **Politika dayanıklılığı 9/10** ve taklit edilemezlik. Kendi veri setini çıkardığın için içerik yapısal olarak özgün; bir rakip aynı videoyu üretemez.

**Örnek başlıklar:**
1. `This One-Person SaaS Makes $40K/Month. I Broke Down How.`
2. `I Analyzed 50 Indie Products. The Pricing Pattern Was Obvious.`
3. `Why This $9/Month Tool Beat a Venture-Backed Competitor`
4. `The Distribution Channel Nobody Talks About (Data From 200 Launches)`
5. `He Built It in 6 Weeks. Here's the Actual Cost Breakdown.`

**Riskler.** Veri toplama emek yoğun — 15 dk/gün onay modeline en zor sığan seçenek. Zorluk 6/10.

---

## 6-20. sıra: kısa değerlendirme

| # | Niş | Neden bu sırada |
|---|---|---|
| 6 | **B2B yazılım incelemeleri** | CPM mükemmel ($20-45), bütçe uyumu tam, ama izlenme düşük (viral 4/10). Affiliate geliri reklamı gölgede bırakır — izlenme başına değer en yüksek gruplardan. Sabırlı bir oyun. |
| 7 | **Verimlilik sistemleri** | Zorluk 3/10 ile en kolay, şablon satışı güçlü. Ama **rekabet 8/10**: Notion/Obsidian nişi doymuş durumda. |
| 8 | **Python & veri analizi** | Evergreen, yüksek izleme süresi, kursa doğal geçiş. Viral 4/10 — büyüme yavaş, gelir istikrarlı. |
| 9 | **Sade dille ABD hukuku** | **Rekabet 4/10** ile listenin en açık ikinci alanı, CPM $15-40. Engel: hatalı bilgi ciddi sonuç doğurur, her videoda kaynak ve yasal uyarı şart. Zorluk 7/10. |
| 10 | **Kişisel finans (ABD)** | CPM $15-45 çok cazip ama **rekabet 9/10** ve YMYL. Yüzsüz kanal burada dezavantajlı: YouTube ve reklamverenler güvenilirlik sinyali arıyor. |
| 11 | **Teknoloji kariyeri & mülakat** | Kolay üretim, satın alma niyeti yüksek izleyici. CPM orta bant, gelir tavanı sınırlı. |
| 12 | **Borsa analizi** | CPM $15-40 ve kazanç puanı 9.0 — ama **politika dayanıklılığı 5/10**. Kategori AI üretimi içerikle doldu, toptan şüphe altında. Yüksek getiri / yüksek risk. |
| 13 | **ABD sigorta açıklamaları** | En ilginç kara at: **rekabet 3/10** (listenin en açığı) ve CPM $20-50 (en üstü). Ama viral 3/10 ve izlenme çok düşük → gerçek gelir projeksiyonu sadece ~$2.1K. Yüksek CPM tek başına para etmiyor. |
| 14 | **Jeopolitik & ekonomi** | Viral 8/10, izlenme yüksek (ay 18'de 28K/video) ama CPM $6-14. Hassas konu sınıflandırması reklam gelirini ayrıca kısabilir. |
| 15 | **Kredi kartı & puan** | Listenin **en yüksek CPM'i ($25-50)** ve kart başına $50-200 affiliate. Karşılığında zorluk 7/10, sürekli güncel kalma zorunluluğu, YMYL denetimi. |
| 16 | **Bilim anlatımı (motion graphics)** | Kategori medyan RPM'de birinci ($10.22) ve viral 8/10. Eleyen faktör bütçe değil **zaman**: **bütçe uyumu 5/10**, kaliteli animasyon 15 dk/gün onay modeline sığmaz. |
| 17 | **Sağlık & uzun yaşam** | Viral 7/10 ama **politika 5/10**: YMYL'in en sert ucu, tıbbi yanlış bilgi politikası ayrıca işliyor. Yüzsüz + AI sesli sağlık kanalı yüksek denetim riski. |
| 18 | **Arşiv tarih belgeselleri** | **En yüksek izlenme** (ay 18'de 30K/video) ama **en düşük CPM ($4-10)**. Ayrıca arşiv görüntüsünü özgün katkı olmadan dizmek doğrudan inauthentic content tanımına giriyor. |
| 19 | **ABD gayrimenkul** | CPM iyi ama **bütçe uyumu 6/10** — teknoloji dışı nişler arasında görsel tedariki bütçeyi zorlayan tek aday. Kaliteli mülk görüntüsü ücretsiz stokta yok. |
| 20 | **E-ticaret / Amazon FBA** | **Rekabet 9/10 + politika 4/10.** Kategori "get rich quick" içerikle dolduğu için hem izleyici güveni hem reklamveren ilgisi düşük. Analize referans noktası olarak dahil edildi. |

---

## Neden elendi — filtreyi geçemeyen popüler fikirler

Bu fikirler internette "2026'nın en iyi faceless kanal fikirleri" listelerinde sık görünüyor. Burada **yok**, çünkü senin dört kısıtından en az birini karşılamıyorlar.

| Fikir | Eleyen kısıt |
|---|---|
| **AI avatar / sanal sunucu kanalları** | Bütçe. Avatar + seslendirme aboneliği $50-200/ay'dan başlıyor. Ayrıca gerçekçi insan görüntüsü zorunlu AI beyanı kapsamına giriyor. |
| **Sinematik AI kısa film / "AI hikâye"** | Bütçe. 1 dakika = $5-45. 10 dk'lık tek video tüm aylık bütçeyi yakıyor. |
| **Reddit hikâye anlatımı (TTS + oyun görüntüsü)** | Politika. Başkasının metnini birebir seslendirmek + şablon görüntü = ihlal tanımının ders kitabı örneği. |
| **"Top 10" derleme kanalları** | Politika. Dönüştürülmemiş klip derlemesi. |
| **Sesli kitap / özet kanalları** | Telif + politika. Kitap metnini seslendirmek hem telif hem birebir-kopya ihlali. |
| **Yüksek prodüksiyon doğa/seyahat belgeseli** | Bütçe. Özgün çekim gerekiyor; ücretsiz stokla belgesel kalitesi tutmuyor. |
| **Meditasyon / lo-fi / uyku müziği** | Politika + gelir. Tekrarlayan içerik tanımına en yakın format; CPM taban seviyede. |
| **Oyun oynanış (gameplay)** | CPM. En düşük CPM kategorilerinden; ayrıca oynayan bir insan gerekiyor, otomasyona kapalı. |
| **Haber özeti kanalları** | Politika. Haber metnini yeniden seslendirmek dönüştürücü sayılmıyor. |
| **Türkçe içerik (her niş)** | Gelir. CPM ~$1 — aynı emek için 10-20 kat düşük getiri ([01](01-pazar-analizi.md)). |

---

## Öneri

**Kodsuz otomasyon kurulumları (No-Code Automation Builds).**

Skorda 1. sırada olmasının yanında, senin dört kısıtına aynı anda en iyi oturan seçenek:

| Kısıt | Nasıl karşılıyor |
|---|---|
| $0-50 bütçe | Ekran kaydı → görsel maliyeti **$0**, sınırsız |
| Politika riski | **10/10** — özgün katkı içeriğin kendisi, sonradan eklenen süs değil |
| 15 dk/gün | Otomasyonu zaten kuruyorsun; kayıt ek iş değil |
| Yüksek CPM | $15-32 üst-orta bant, sponsor ve affiliate tarafı çok güçlü |

Ayrıca gelir çeşitliliği en yüksek niş: reklam, affiliate, sponsor ve dijital ürün (workflow şablonları) — dördü de aktif, ve reklam geliri toplamın sadece ~%30'u. Bu, monetizasyon eşiğine ulaşmadan önce bile gelir üretebileceğin anlamına geliyor; %97'lik başarısızlık istatistiğine karşı en güçlü savunma bu.

**Alternatif senaryo.** Daha hızlı ve düşük riskli başlangıç istiyorsan **Excel & Google Sheets** (3. sıra): zorluk 3/10, evergreen arama trafiği, ayda 22 video sürdürülebilir. Tavanı daha düşük ama zemini çok daha sağlam — sistemi test etmek için ideal.

Kanal kurulum paketi bir sonraki dokümanda: [04 — Kanal Kurulum Paketi](04-kanal-kurulum-paketi.md)

---

Önceki: [02 — Politika Riskleri](02-politika-riskleri.md) · Sonraki: [04 — Kanal Kurulum Paketi](04-kanal-kurulum-paketi.md)
