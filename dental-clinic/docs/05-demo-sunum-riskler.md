# 05 — Demo, Sunum ve Riskler

> Bu belge **uygulama** belgesidir. Ne yapacağın, hangi sırayla ve nelere dikkat edeceğin.

---

## 1. Demo hazırlama planı (gün gün)

| Gün | İş | Çıktı |
|---|---|---|
| 1 | Tasarım sistemi: renk (1 ana + nötr gri), tipografi, boşluk ölçeği, buton/kart bileşenleri | Bileşen galerisi ekranı |
| 2 | Expo projesi + expo-router + NativeWind + navigasyon iskeleti | 5 sekme geziliyor |
| 3 | Supabase projesi (**Frankfurt bölgesi**), şema, RLS, seed verisi | DB hazır |
| 4-5 | Ana sayfa + Klinik/İletişim + harita/telefon/WhatsApp/sosyal medya | 2 ekran biter |
| 6-8 | Doktor listesi + profil + tedavi listesi + detay + galeri | 4 ekran biter |
| 9-13 | **Randevu akışı**: takvim → müsait saatler → form → onay → Randevularım → iptal | Ana akış çalışıyor |
| 14 | AI asistanı (senaryolu + öneri çipleri) | |
| 15-16 | Admin sayfası (Realtime randevu listesi) | Canlı gösterim hazır |
| 17-18 | **Cila:** boş durumlar, yükleniyor iskeletleri, hata ekranları, geçiş animasyonları, haptic | Uygulama "bitmiş" hissi verir |
| 19 | Gerçekçi demo verisi: 4 doktor, 8 tedavi, 12 yorum, 15 fotoğraf, 10 SSS | |
| 20 | **Sunum provası** — en az 3 kez, kendi telefonundan, internetsiz senaryo dahil | Sunum hazır |

### Cila (17-18. gün) atlanacak iş değildir

Demoyu "öğrenci projesi"nden "profesyonel ürün"e taşıyan tek şey buradaki ~12 saattir.

Müşteri senin mimarini görmez. **Boş listede ne yazdığını**, butona basınca ne olduğunu, internet gidince ne gösterdiğini görür. Bütçen daralırsa bir tedavi sayfasını kes, cilayı kesme.

---

## 2. Doğrulama — demo "hazır" sayılma kriterleri

Sunumdan önce bu listenin tamamı ✅ olmalı:

- [ ] Gerçek iPhone **ve** gerçek Android cihazda çalışıyor (simülatörde değil)
- [ ] Randevu akışı baştan sona **3 farklı doktorla** hatasız tamamlanıyor
- [ ] Alınan randevu Supabase'de görünüyor **ve** admin panelinde canlı düşüyor
- [ ] Aynı slot ikinci kez seçilemiyor (`EXCLUDE` kısıtı çalışıyor)
- [ ] Randevu iptali çalışıyor ve slot tekrar açılıyor
- [ ] Uçak modunda uygulama **çökmüyor**, anlamlı hata mesajı veriyor
- [ ] Her ekranda boş durum ve yükleniyor iskeleti var
- [ ] AI asistanı 25 senaryo sorusuna doğru, senaryo dışı soruya kibar cevap veriyor
- [ ] WhatsApp / telefon / yol tarifi butonları gerçekten açılıyor (test numarasına)
- [ ] Küçük telefonda (iPhone SE) ve büyük telefonda düzen bozulmuyor
- [ ] Hiçbir ekranda "Lorem ipsum" veya yer tutucu metin yok
- [ ] Tüm doktor isimleri açıkça kurgu, "DEMO" rozeti görünür
- [ ] Repo'da hiçbir anahtar yok (`git log -p | grep -i "key\|secret"` temiz)
- [ ] Supabase projesi uyandırılmış (Free katman 7 gün inaktivitede durur)
- [ ] Sunum en az 3 kez prova edildi, 8 dakikayı aşmıyor

---

## 3. Müşteriye sunum planı (8 dakika)

### Öncesi — hazırlık

- Uygulamayı **kendi telefonuna** yükle (Expo Go veya dev build)
- İnternet garantisi yok → kritik veriyi önbelleğe al, telefon hotspot'unu hazırda tut
- Laptop'ta admin paneli **açık** dursun
- Telefonu "Rahatsız Etme" moduna al, bildirimleri kapat
- Supabase projesinin uyanık olduğunu **bir gün önce** kontrol et

### Akış

| Dk | Bölüm | Ne yapacaksın |
|---|---|---|
| **0-1** | **Problem** | "Sekreteriniz günde kaç telefon alıyor? Ayda kaç hasta randevusuna gelmiyor? Instagram'dan fiyat soranların kaçı hastaya dönüşüyor?" — **Konuşma. Sordur ve dinle.** Rakamlarını not al. |
| **1-2** | **Çözüm** | "Bu üç sorunun tek cevabı var." Uygulamayı aç, **telefonu ona ver, o dokunsun.** |
| **2-4** | **Randevu akışı** | Kendisi randevu alsın. Sen konuşma, sadece yönlendir. Randevu onaylandığı anda → **laptop ekranına dön: randevu panelde belirdi.** Burada sus, etkiyi bırak. |
| **4-5** | **Doktor + tedavi sayfaları** | "Buradaki her bilgiyi siz değiştireceksiniz." Doktor profilini ve bir tedavi detayını göster. |
| **5-6** | **AI asistanı** | Öneri çipine bas: "İmplant nedir?" Hemen ardından: *"Ve dikkat edin — teşhis koymuyor, hekiminize yönlendiriyor. Bu bilinçli bir tasarım kararı."* **Bu cümle profesyonelliğini kanıtlar.** |
| **6-7** | **WhatsApp + harita + iletişim** | Tek dokunuşla WhatsApp, tek dokunuşla yol tarifi. "Hastanız kliniğe ulaşmak için Google'da aramayacak." |
| **7-8** | **Yol haritası ve kapanış** | "Gördüğünüz her şey çalışıyor ama demo verisiyle. Onay verirseniz sıradaki adımlar: gerçek içerik, üyelik, hatırlatma bildirimleri, App Store yayını." Sonra **sus ve sor:** *"Bu, hayalinizdeki uygulama mı? Neyi farklı isterdiniz?"* |

### Sunum kuralları

- **Teknoloji adı geçirme.** "Supabase", "React Native", "Postgres" — hiçbiri. Müşteri fayda satın alır, altyapı değil.
- **"Yapabilirim" deme, "yapılmadı" de.** Eksikleri sen söyle; o bulursa güven kaybedersin.
- **Ekran görüntüsü veya video gösterme** — canlı uygulama göster. Aradaki fark, satışın kendisi.
- Toplantıdan **onay** ile değil, **not** ile çık: neyi beğendi, neyi istemedi, hangi rakamları verdi.
- **Fiyatı ilk toplantıda verme.** *"Kapsamı netleştirip 2 gün içinde yazılı teklif göndereyim"* de. Onun beğendiği özelliklere göre fiyatlarsın — beğenmediklerini fiyattan düşersin, bu da indirim gibi görünür.

---

## 4. Riskler ve çözümleri

| # | Risk | Olasılık | Etki | Çözüm |
|---|---|---|---|---|
| 1 | **Kapsam kayması** — "şunu da ekleyelim" | 🔴 Çok yüksek | 🔴 | Sözleşmede yazılı kapsam listesi ([01 §5](01-urun-ve-ozellikler.md#5-demomvp-kapsamı--kesin-sınır)). Her ek talep → yazılı ek teklif. **En büyük para kaybın burada olur.** |
| 2 | **Müşteri içerik göndermiyor** (foto, metin, doktor bilgisi) | 🔴 Çok yüksek | 🟠 | Sözleşmede içerik teslim tarihi + gecikmede takvimin donacağı maddesi. Yer tutucularla devam et, bekleme. |
| 3 | **App Store reddi** — sağlık uygulaması, gizlilik, hesap silme | 🟠 Yüksek | 🟠 | Guideline 1.4.1 (tıbbi tavsiye), 5.1.1(v) (hesap silme), 5.1.2 (veri). İlk redde hazırlıklı ol, takvime 2-4 hafta pay bırak. |
| 4 | **Apple/Google hesabı kimin adına?** D-U-N-S süreci | 🟠 | 🟠 | **Klinik adına** açılmalı (uygulama onların markası). D-U-N-S başvurusunu **1. gün** başlat. |
| 5 | Müşteri ödemiyor / kayboluyor | 🟡 | 🔴 | %40 peşin, %30 MVP, %30 yayın. **Ödeme gelmeden mağazaya yayınlama.** |
| 6 | Fiyatı düşük tutup zarar etme (ilk müşteri sendromu) | 🔴 | 🟠 | [04 §5](04-maliyet-sure-fiyatlandirma.md#5-fiyatlandırma-önerisi). **Demo ücretsiz, gerisi asla değil.** |
| 7 | Randevu çakışması / çift rezervasyon | 🟡 | 🔴 | Postgres `EXCLUDE` kısıtı ([02 §3](02-teknik-mimari.md#kritik-kısıt--çift-rezervasyon-önleme)). Klinikte güveni bir anda bitiren hatadır. |
| 8 | KVKK ihlali / veri sızıntısı | 🟡 | 🔴 | RLS, veri minimizasyonu, Veri İşleyen Sözleşmesi ile sorumluluk sınırı ([03](03-guvenlik-kvkk.md)). |
| 9 | Supabase Free katmanı 7 gün inaktivitede duruyor | 🟠 | 🟡 | Demo dönemi boyunca haftada bir aç; **sunumdan önceki gün mutlaka kontrol et.** |
| 10 | Uygulama yayınlanır ama kimse indirmez | 🟠 | 🟠 | Klinikte QR kod, SMS ile link, "uygulamadan randevuya %10 indirim". **Bunu sen öner** — müşteri düşünmez, sonra "işe yaramadı" der. |
| 11 | Sunum sırasında internet yok | 🟡 | 🔴 | Önbellek + hotspot + son çare olarak ekran kaydı videosu (yalnızca acil durum). |
| 12 | Bakım anlaşması olmadan projenin bitmesi | 🔴 | 🟠 | Bakımı sözleşmenin ayrılmaz parçası yap, opsiyon değil. |
| 13 | Müşteri kaynak kodu istiyor | 🟡 | 🟡 | Sözleşmede fikri mülkiyet maddesi: tam ödeme sonrası devir **veya** kullanım lisansı. SaaS hedefin varsa lisansı seç. **Önceden karar ver.** |

---

## 5. İLK OLARAK NE YAPMALIYIM?

### 🔴 BU HAFTA — kod yazmadan önce

**1. Müşteriyle 45 dakikalık keşif toplantısı yap.** Şu 8 soruyu sor ve **yaz**:

1. Günde kaç telefon alıyorsunuz? Kaçı randevu için?
2. Ayda kaç hasta randevusuna gelmiyor?
3. Kaç doktor var, kim hangi tedaviyi yapıyor?
4. Randevuları şu an nasıl tutuyorsunuz? (defter / Excel / klinik yazılımı)
5. **Mevcut bir klinik yönetim yazılımınız var mı?** → *Varsa entegrasyon = +2 ay, fiyat 2 katı*
6. Yurt dışından hasta geliyor mu? → *Evet ise çok dil Faz B'ye taşınır*
7. Instagram/WhatsApp'ı kim yönetiyor?
8. Bu uygulamadan 6 ay sonra ne bekliyorsunuz? → *Ölçülebilir bir cevap iste*

**2. İçerik listesini yazılı gönder**, teslim tarihi belirle: doktor fotoğrafı + CV, klinik fotoğrafları, logo (vektörel), tedavi metinleri, adres/telefon/sosyal medya hesapları.

**3. Sözleşme taslağı hazırla:** kapsam listesi, ödeme planı, içerik gecikme maddesi, fikri mülkiyet, KVKK sorumluluk sınırı (sen veri işleyensin), bakım.

**4. D-U-N-S numarası başvurusunu başlat** (klinik adına, ücretsiz, 1-2 hafta). Şimdi başlatmazsan yayın 2 hafta gecikir.

### 🟠 1. HAFTA — Temel

5. Tasarım sistemini kur — **kod yazmadan önce 3 ekranın görselini çiz**
6. Expo projesi + expo-router + NativeWind iskeleti
7. Supabase projesi (**Frankfurt/AB bölgesi**) + şema + RLS + seed verisi

### 🟡 2-4. HAFTA — Demo

8. §1'deki gün gün planı uygula: ekranlar → randevu akışı → AI → admin → cila → demo verisi → **3 kez prova**
9. §2'deki doğrulama listesinin tamamını ✅ yap

### 🟢 4. HAFTA SONU — Sunum

10. Müşteri sunumu (§3'teki 8 dakikalık akış)
11. Geri bildirimi yaz — **fiyatı toplantıda verme**
12. 2 gün içinde yazılı teklif gönder ([04 §5](04-maliyet-sure-fiyatlandirma.md#5-fiyatlandırma-önerisi))
13. Sözleşme imzası + peşinat → **ancak ondan sonra** MVP'ye başla

---

## Belge sonu

← [04 — Maliyet, Süre ve Fiyatlandırma](04-maliyet-sure-fiyatlandirma.md) · [Başa dön](../README.md)
