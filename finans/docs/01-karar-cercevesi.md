# Karar Çerçevesi

Her yatırım kararı bu çerçeveden geçer. Amaç kararı kolaylaştırmak değil,
**karardan önce yazıya dökmek** — sonradan "neden almıştım?" sorusuna cevap
verebilmek için.

---

## 1. Öncelik sırası — sıra atlanmaz

Yeni para eline geçtiğinde nereye gideceğini belirleyen sıra. Üstteki
tamamlanmadan alttakine geçilmez; gerekçesi her adımın yanında.

| # | Adım | Neden bu sırada |
|---|---|---|
| 1 | **1 aylık nakit tamponu** | Sıfır tamponla en küçük aksilik kredi kartına yazılır — %55 faizle |
| 2 | **Eşik üstü faizli borçlar** (`kart_faiz_uyari`) | %55 faizli borcu kapatmak = %55 garantili, vergisiz getiri. Piyasada garantili karşılığı yok |
| 3 | **İşveren katkılı emeklilik / BES devlet katkısı** | Anında %25-30 getiri. Bunu atlamak masadan para bırakmaktır |
| 4 | **Acil fon → hedef ay sayısı** (`acil_fon_ay_min`) | Fon yoksa, kötü bir ayda pozisyon en kötü fiyattan satılır. Asıl kayıp buradan çıkar, piyasadan değil |
| 5 | **Orta faizli borçlar** | Beklenen portföy getirisinin üstündeki her borç, yatırımdan önce gelir |
| 6 | **Çeşitlendirilmiş uzun vadeli portföy** | Asıl birikim burada olur |
| 7 | **Spekülatif pozisyonlar** (kripto, girişim, tekil hisse) | Tamamı sıfırlansa hayat planını bozmayacak büyüklükte |

**Sıradaki tek gerçek istisna:** 3. adım (işveren katkısı). Katkı hakkı o yıl
kullanılmazsa kaybolur; borç ise seni bekler. Bu yüzden yüksek faizli borç
öderken bile işveren katkısının tamamı alınır.

## 2. Her yatırım için 6 soru

Pozisyon açmadan **önce** yazılı olarak cevaplanır. Cevaplanamayan soru varsa
pozisyon açılmaz.

### 1) Neden alınmalı?
Tez tek cümlede kurulamıyorsa tez yoktur. "Yükseliyor" bir tez değildir;
"herkes alıyor" hiç değildir.

### 2) Neden alınmamalı?
**Karşı tezi sen yazacaksın.** Kendi pozisyonunun en güçlü karşı argümanını
kuramıyorsan, o varlığı yeterince tanımıyorsun demektir.

### 3) Şu an doğru zaman mı?
Dürüst cevap genelde "bilmiyorum"dur ve bu kabul edilebilir bir cevaptır.
Zamanlama bilinemiyorsa çözüm **kademeli alım** (maliyet ortalaması): tek
seferde girmek yerine aynı tutarı n aya bölmek. En yüksek beklenen getiriyi
vermez ama en kötü tek-gün riskini dağıtır.

### 4) Beklemek mantıklı mı?
Beklemenin de bir maliyeti var: nakit, enflasyon oranında **kesin** eriyor.
"Düşünce alırım" bir plan değildir — hangi fiyat, hangi tarih, ne kadar?
Yazılmayan bekleme kararı, karar değil ertelemedir.

### 5) Daha iyi alternatif var mı?
Karşılaştırma çıpası **risksiz getiri** (mevduat/tahvil). Beklenen getiri
mevduatın altındaysa taşınan risk karşılıksızdır — rapordaki "risk primi"
satırı tam olarak bunu ölçer.

### 6) Portföyüme uygun mu?
Üç kontrol: (a) bu sınıfın payı `tek_varlik_max_pay` eşiğini aşıyor mu,
(b) portföy risk puanı beyan ettiğin risk seviyesini aşıyor mu, (c) paraya
ihtiyacın olacak tarih ile varlığın ufku uyuşuyor mu.

## 3. Pozisyon açmadan önce yazılacak dört satır

```
Tez            : ...
Karşı tez      : ...
Zarar kesme    : Fiyat X'e inerse / tez şu olayla çürürse çıkarım
Kâr realizasyonu: Hedef Y'ye ulaşırsa payın Z kadarını satarım
```

Bu dört satır pozisyon **açılmadan** yazılır. Sonradan yazılan gerekçe,
gerekçe değil savunmadır.

## 4. Risk puanlama (1-10)

`profil.yaml` içindeki `varlik_siniflari.risk` alanı. Ölçek:

| Puan | Anlamı | Örnek |
|---|---|---|
| 1-2 | Nominal anapara kaybı beklenmez | Nakit, mevduat |
| 3-4 | Sınırlı dalgalanma | Tahvil, döviz |
| 5-6 | Belirgin dalgalanma, uzun vadede toparlanma beklenir | Altın, endeks fonu, gayrimenkul |
| 7-8 | Sert düşüşler olağan | Tekil hisse |
| 9-10 | Tamamen sıfırlanabilir | Kripto, girişim yatırımı |

**Risk = oynaklık değildir.** Oynaklık fiyatın ne kadar zıpladığıdır; risk
**paranı kalıcı olarak kaybetme** ihtimalidir. Endeks fonu oynaktır ama
çeşitlendirilmiş bir endeksin kalıcı sıfırlanması pratikte görülmemiştir.
Tek bir şirketin hissesi de oynaktır ve sıfırlanması sıradan bir olaydır.
İkisinin oynaklığı yakın olabilir; riski değildir.

## 5. Kullanılan yatırımcı prensipleri

Bunlar slogan olarak değil, **karar filtresi** olarak uygulanır:

| Prensip | Kaynak | Bu çerçevede karşılığı |
|---|---|---|
| Yetkinlik çemberi — anlamadığın şeye yatırım yapma | Buffett | Soru 1'de tez tek cümlede kurulamıyorsa pozisyon açılmaz |
| Sermaye kaybetme; birinci kuralı unutma | Buffett | Öncelik sırasında acil fon ve borç, getiriden önce gelir |
| Çeşitlendirme tek bedava öğle yemeğidir | Dalio | `tek_varlik_max_pay` ve HHI eşikleri |
| Tersine düşün — nasıl batarım? | Munger | Soru 2 zorunlu: karşı tezi sen yazarsın |
| Bildiğin işe yatır | Lynch | Sektör/şirket tanımıyorsan endeks fonu tekil hisseden üstündür |
| Tahmin değil, hazırlık | Dalio | Senaryolar tek nokta tahmini değil bant olarak sunulur |

**Bu prensiplerin de sınırı var.** Hepsi düşük enflasyonlu, derin sermaye
piyasası olan ABD bağlamında geliştirildi. %30+ enflasyonlu bir ekonomide
"uzun vadeli nakit tutma sabrı" tavsiyesi doğrudan uygulanamaz — nakdin
kendisi eriyen varlıktır. Prensip aktarılırken bağlam farkı her seferinde
kontrol edilir.

## 6. Otomatik uyarı kuralları

Rapor bu koşullarda kırmızı bayrak üretir (`analiz.py` → `uyarilar_uret`):

| Bayrak | Koşul |
|---|---|
| 🔴 Acil fon yetersiz | kapsam < `acil_fon_ay_min` |
| 🔴 Borç yükü yüksek | DTI > `dti_max` |
| 🔴 Yüksek faizli borç | faiz > `kart_faiz_uyari` |
| 🔴 Kapanmayan borç | taksit ≤ aylık faiz |
| 🔴 Tasarruf oranı düşük | oran < `tasarruf_orani_min` |
| 🔴 Reel getiri negatif | portföy getirisi < enflasyon |
| 🟡 Yoğunlaşma | tek sınıf payı > `tek_varlik_max_pay` |
| 🟡 Likidite düşük | likit pay < `likidite_min_pay` |
| 🟡 Risk uyumsuzluğu | \|portföy risk puanı − beyan edilen risk\| ≥ 2 |

Eşikler `profil.yaml` içinde; hepsi değiştirilebilir. Değiştirmek uyarıyı
susturur ama riski değiştirmez — eşiği gevşetirken gerekçesini yaz.
