# 06 — 18 Aylık Yol Haritası

> Bu doküman hedefleri küçültmüyor — **takvime bağlıyor** ve her aşamaya
> "buraya kadar olmadıysa ne yapılır" kriteri koyuyor.

---

## Önce: hedeflerin dürüst çevirisi

Orijinal hedefler ve gerçekçi karşılıkları:

| Hedef | Gerçekçi takvim | Not |
|---|---|---|
| Monetizasyon (1.000 abone + 4.000 saat) | **Ay 6-12** | Tipik aralık |
| İlk anlamlı gelir ($500+/ay) | **Ay 12-18** | |
| 100.000 abone | **Ay 24-36** | Format tutarsa; garanti değil |
| 1.000.000 abone | **3-5 yıl** | Nişin üst yüzde 1'i |
| **10 milyon aylık görüntülenme** | ⚠️ **bkz. aşağıdaki not** | |

### 10M aylık izlenme hedefi neden yanlış metrik

Bu niş yüksek CPM'li ve **düşük hacimli**. 10M aylık izlenme B2B otomasyon içeriğinde gerçekçi değil — o rakam eğlence/tarih/jeopolitik nişlerinin ölçeği.

Ama **buna ihtiyacın yok.** Asıl hedef gelirse, matematik lehine çalışıyor:

```
Hedef: $10.000/ay toplam gelir

Reklam payı (toplamın ~%42'si)      = $4.167
Kodsuz otomasyon RPM'i               = $8.2
Gereken aylık izlenme = 4167 ÷ 8.2 × 1000 ≈ 508.000
```

**Ayda ~500 bin izlenme, 10 milyon değil.** 20 kat daha az izlenmeyle aynı para. Tarih nişinde ($2.4 RPM) aynı gelir için gerçekten ~1.7 milyon izlenme gerekirdi.

Bu, [01](01-pazar-analizi.md)'deki niş seçiminin somut karşılığı: **izlenme kovalamak yerine doğru izleyiciyi hedeflemek.**

Yol haritasındaki hedef bu yüzden "10M izlenme" değil, **"ayda 500K izlenme + çeşitlendirilmiş gelir"**.

---

## Faz 0 — Kurulum (Hafta 1-2)

| Görev | Çıktı |
|---|---|
| Kanalı aç, marka varlıklarını yükle | [04 §8 kontrol listesi](04-kanal-kurulum-paketi.md) tamam |
| Google Cloud projesi + YouTube Data API v3 | API anahtarı hazır |
| OBS kur, ekran kaydı akışını test et | 1 ham kayıt |
| Üretim hattını kur (Faz 2 kodu) | Uçtan uca 1 test videosu |
| İlk 3 videoyu üret | Yayına hazır |

**Kapı:** İlk 3 video hazır olmadan kanal açılmaz.

---

## Faz 1 — Format arayışı (Ay 1-3)

**Beklenti:** Çoğu video **100 izlenmenin altında** kalacak. Bu normal ve planlıdır.

| Ay | Video | Kümülatif abone | Odak |
|---|---|---|---|
| 1 | 9 | 20-60 | Üretim ritmini oturt |
| 2 | 9 | 60-180 | Hangi format tutuyor, ölç |
| 3 | 9 | 150-400 | Tutanı ikiye katla |

**Ay 3 sonunda ölçülecekler:**
- Hangi 3 video en yüksek **izlenme süresi yüzdesine** sahip? (izlenme sayısı değil — bu aşamada yanıltıcı)
- CTR ortalaması %3'ün üstünde mi?
- Ortalama izlenme süresi %40'ın üstünde mi?

### 🚪 Çıkış kriteri — Ay 3

| Durum | Karar |
|---|---|
| 27 video, **hiçbiri 300 izlenmeyi geçmedi** ve CTR < %2 | **Formatı değiştir** — niş doğru, sunum yanlış. Başlık ve thumbnail stratejisini elden geçir. |
| CTR > %4 ama izlenme süresi < %30 | Thumbnail çalışıyor, içerik tutmuyor. İlk 30 saniyeyi yeniden kur. |
| En az 3 video 1.000+ izlenme | ✅ Format bulundu. Faz 2'ye geç. |

---

## Faz 2 — Monetizasyon yarışı (Ay 4-9)

**Tek hedef:** 1.000 abone + 4.000 izlenme saati.

| Ay | Kümülatif abone | Kümülatif izlenme saati |
|---|---|---|
| 4 | 300-600 | 400-900 |
| 6 | 600-1.200 | 1.200-2.500 |
| 9 | 1.200-2.500 | 3.500-6.000 |

**Bu fazda yapılacaklar:**
- Tutan formatı ölçekle, tutmayanı **tamamen bırak** (istediğin "başarısız içerikleri otomatik ele" prensibi burada uygulanıyor)
- İzlenme saati için **uzun videoya** ağırlık ver — Shorts abone getirir ama izlenme saati getirmez
- Affiliate linklerini açıklamalara ekle (**monetizasyon beklemeden** — bu gelir YPP'den bağımsız)
- İlk sponsor teklifleri ~2.000 abonede gelmeye başlar

**Kritik:** Reklam geliri bu fazda **$0**. Ama affiliate geliri değil. Kodsuz otomasyon nişinde n8n/Make/Zapier komisyonları YPP'den önce akmaya başlayabilir — %97'lik başarısızlık istatistiğine karşı en güçlü savunma bu.

### 🚪 Çıkış kriteri — Ay 9

| Durum | Karar |
|---|---|
| < 500 abone ve < 1.500 saat | **Nişi değiştir.** [03](03-nis-analizi.md)'teki 3. sıraya (Excel/Sheets) geç — daha düşük tavan, çok daha sağlam zemin. |
| 500-1.000 abone, yükseliş trendi var | Devam, 3 ay daha ver |
| 1.000 abone + 4.000 saat ✅ | YPP başvurusu yap, Faz 3 |

---

## Faz 3 — Ölçekleme (Ay 10-18)

| Ay | Abone | Aylık izlenme | Aylık gelir |
|---|---|---|---|
| 12 | 3.000-6.000 | 40K-80K | $150-600 |
| 15 | 8.000-15.000 | 100K-200K | $500-1.500 |
| 18 | 15.000-30.000 | 200K-400K | $1.500-4.000 |

**Bu fazda açılacak gelir kanalları:**

| Kanal | Ne zaman | Not |
|---|---|---|
| Reklam | YPP onayı sonrası | Temel gelir |
| Affiliate | **Hemen** (Faz 2'den beri) | En erken gelir |
| Sponsor | ~5.000 abone | Video başı $200-800 |
| Dijital ürün | ~10.000 abone | Workflow şablon paketi — üretim maliyeti sıfır, videolar zaten üretiyor |

**Ay 15'te başlatılacak:** Türkçe ikinci kanal. Senaryo zaten yazılmış, sadece Kokoro ile Türkçe seslendirme + altyazı gerekiyor. CPM düşük ama **marjinal maliyeti neredeyse sıfır** — saf ek gelir.

### 🚪 Çıkış kriteri — Ay 18

| Durum | Karar |
|---|---|
| < $300/ay ve abone artışı durgun | Format veya niş değişimi; sistem çalışıyor, konu tutmuyor |
| $300-1.500/ay, istikrarlı büyüme | ✅ Devam, Faz 4 |
| > $1.500/ay | ✅ Bütçeyi büyümeye aktar ([05 §6](05-uretim-hatti.md)) |

---

## Faz 4 — 100K yolu (Ay 18+)

Bu noktadan sonra plan sabit değil, veriye göre şekillenir. Ana kaldıraçlar:

1. **Tempo artışı** — gelir varsa editör/araştırmacı tut, haftada 2 → 4 videoya çık
2. **İkinci kanal** — Türkçe klon veya komşu niş (B2B SaaS incelemeleri, [03](03-nis-analizi.md) 6. sıra)
3. **Dijital ürün ölçekleme** — şablon paketinden kursa
4. **Topluluk** — üyelik seviyeleri, izleyici başına gelirin en yükseği

Ayda ~500K izlenme + çeşitlendirilmiş gelir hedefi, tipik olarak **30.000-60.000 abone** bandında gerçekleşir. 100K abone bunun üstünde bir bonus — gelir hedefi ondan önce karşılanır.

---

## Aylık gözden geçirme ritüeli

Her ayın 1'inde, 30 dakika:

| Soru | Kaynak | Aksiyon eşiği |
|---|---|---|
| En iyi 3 video hangileri? | YouTube Analytics | Ortak paterni bul, tekrarla |
| En kötü 3 video hangileri? | YouTube Analytics | Ortak paterni bul, **bırak** |
| Ortalama CTR? | Analytics | < %3 → thumbnail stratejisi |
| Ortalama izlenme %? | Analytics | < %35 → ilk 30 saniye |
| Abone/izlenme oranı? | Analytics | < %0.5 → CTA zayıf |
| Gerçek RPM? | Analytics | Tahminleri **gerçek veriyle değiştir** |

Son satır önemli: [03](03-nis-analizi.md)'teki tüm gelir projeksiyonları sektör ortalamalarına dayalı tahmin. Kanal monetize olur olmaz `data/niches.yaml` içindeki `cpm_usd` değerini **kendi gerçek verinle** güncelle ve `scripts/score.py` çalıştır — projeksiyonlar kendini düzeltir.

---

## Özet takvim

```
Hafta 1-2   Kurulum, ilk 3 video
Ay 1-3      Format arayışı        · çoğu video <100 izlenme (normal)
Ay 4-9      Monetizasyon yarışı   · affiliate geliri başlar
Ay 10-12    YPP onayı             · ilk reklam geliri $150-600
Ay 12-18    Ölçekleme             · $500-4.000/ay, sponsor + ürün
Ay 15       Türkçe ikinci kanal   · marjinal maliyet ~0
Ay 18+      100K yolu             · gelir hedefi aboneden önce gelir
```

**En önemli tek şey:** Ay 1-3 arasında sonuç göremeyip bırakmamak. %97'lik başarısızlık oranının en büyük tek sebebi niş seçimi değil, **erken bırakma**. Çıkış kriterleri tam da bu yüzden var: ne zaman devam edeceğini ve ne zaman değiştireceğini duygusal olarak değil, veriyle karar veresin.

---

Önceki: [05 — Üretim Hattı](05-uretim-hatti.md) · [Başa dön](../README.md)
