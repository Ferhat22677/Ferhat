# Yöntem — hangi sayı nasıl hesaplanıyor

Rapordaki her sayının formülü burada. Katılmadığın bir varsayım varsa
`data/profil.yaml` içinde değiştir; rapor kendini yeniden hesaplar.

---

## 1. Periyot normalizasyonu

Her gelir ve gider kalemi aylık tutara indirgenir:

| Periyot | Çarpan |
|---|---|
| aylık | 1 |
| haftalık | **52 / 12 = 4,3333** |
| yıllık | 1 / 12 |
| günlük | 365 / 12 |
| tek seferlik | 0 (akışa girmez, ayrı izlenir) |

**Neden 4 değil de 4,3333:** Haftalık geliri 4 ile çarpmak yılda 4 haftayı
yok sayar — 4.000/hafta kazanan biri için yılda 16.000 fark eder. Aynı hata
haftalık giderlerde bütçeyi olduğundan iyi gösterir.

## 2. Net gelir

Brüt girilen kalemlerden vergi düşülür:

```
net = brüt × (1 − vergi_oranı)
```

Kalemde `vergi_orani` yoksa `varsayimlar.gelir_vergisi_dilimi` kullanılır;
o da yoksa script **hata verir**. Vergisiz varsaymak geliri şişirir.

> Bu, marjinal oranla yapılan bir **yaklaşıklamadır**. Türkiye'de gelir vergisi
> dilimlidir ve yıl içinde dilim atlandıkça net gelir düşer; serbest meslekte
> ayrıca KDV, geçici vergi ve gider indirimi devreye girer. Kesin rakam için
> mali müşavir gerekir — bu satır planlama içindir, beyanname için değil.

## 3. Nakit akışı ve tasarruf oranı

```
nakit akışı   = net gelir − toplam gider − borç taksitleri
tasarruf oranı = nakit akışı / net gelir
```

Borç taksiti gidere ayrıca eklenmez; iki kez sayılmasın diye ayrı kalemdir.

## 4. Aylık bileşik oran

```
i = (1 + yıllık)^(1/12) − 1
```

**`yıllık / 12` kullanılmaz.** %42 yıllık faiz için:

| Yöntem | Aylık oran | 12 ayda bileşik |
|---|---|---|
| `r/12` (yanlış) | %3,500 | %51,1 |
| `(1+r)^(1/12)−1` | %2,965 | %42,0 |

Yüksek faiz ortamında bu fark, borç ve getiri hesaplarının tamamını bozar.

## 5. Gelecek değer (bileşik + düzenli katkı)

Dönem sonu ödemeli anüite:

```
FV = P·(1+i)^n + PMT · ((1+i)^n − 1) / i
```

`P` başlangıç portföyü, `PMT` aylık katkı, `n` ay sayısı.
`i = 0` durumunda formül tanımsızdır; script bu hâli ayrı ele alır (`P + PMT·n`).

## 6. Reel getiri (Fisher)

```
reel = (1 + nominal) / (1 + enflasyon) − 1
```

`nominal − enflasyon` kestirmesi düşük enflasyonda idare eder, yüksekte etmez:
nominal %50, enflasyon %40 → kaba çıkarma %10 der, doğrusu **%7,14**. Fark, on
yıllık projeksiyonda kat kat büyür.

## 7. Borcun kapanma süresi

Sabit taksitle:

```
n = −ln(1 − i·P / PMT) / ln(1 + i)
```

`PMT ≤ P·i` ise logaritmanın içi sıfır veya negatif olur — taksit aylık faizi
bile karşılamıyor demektir. Bu durumda script `None` döner ve raporda
**"kapanmıyor"** yazar. Bu, matematiksel bir kenar durumu değil, gerçek bir
tuzaktır: asgari ödemeyle kredi kartı borcu böyle büyür.

## 8. Portföy metrikleri

`w_i` = i sınıfının portföy içindeki ağırlığı.

| Metrik | Formül | Not |
|---|---|---|
| Beklenen getiri | `Σ wᵢ · getiriᵢ` | Ağırlıklı ortalama |
| Risk puanı | `Σ wᵢ · riskᵢ` | 1-10 ölçeği |
| Oynaklık | `Σ wᵢ · oynaklıkᵢ` | **korelasyon = 1 kabulü** |
| Yoğunlaşma (HHI) | `Σ wᵢ²` | 1 = tek varlık, 0'a yakın = dağınık |
| Etkin sınıf sayısı | `1 / HHI` | HHI'nin okunabilir hâli |
| Likit pay | likit varlıklar / portföy | |

**Korelasyon = 1 kabulü neden:** Gerçek portföyde sınıflar birlikte hareket
etmez; doğru formül kovaryans matrisi ister (`σ² = ΣΣ wᵢwⱼσᵢσⱼρᵢⱼ`). Güvenilir
bir ρ matrisi elimizde yok. İki seçenek vardı: ρ'yu uydurmak ya da ρ = 1 alıp
oynaklığı **üst sınırdan** göstermek. İkincisi seçildi — riski olduğundan düşük
göstermek, yüksek göstermekten daha pahalı bir hatadır.

**Oturulan konut portföye girmez.** Satılamaz, kirası yoktur, içinde yaşanır.
Net değere dahildir ama varlık dağılımı ve getiri hesabına girmez; girseydi
portföy "%80 gayrimenkul" görünür ve dağılım analizi anlamsızlaşırdı.
(`yatirim_disi: true` ile herhangi bir varlık aynı şekilde dışlanabilir.)

## 9. Senaryolar

1 yıllık aralık, normal dağılım varsayımıyla:

| Senaryo | Getiri |
|---|---|
| En iyi | `μ + 2σ` |
| İyi | `μ + σ` |
| Beklenen | `μ` |
| Kötü | `μ − σ` |
| En kötü | `μ − 2σ` (en fazla −%100) |

**İki bilinen sapma, ters yönlü:**

- Normal dağılım varsayımı **kuyruk riskini hafif gösterir**. Finansal getiriler
  normal dağılmaz; kalın kuyrukludur. Kripto tek bir yılda −%80 gördü — hiçbir
  −2σ bandı bunu yakalamaz.
- ρ = 1 kabulü **oynaklığı yüksek gösterir** (§8).

Yani bant, ne güven aralığıdır ne de taahhüt. Büyüklük sırası fikri verir.

## 10. Eşikler ve gerekçeleri

`varsayimlar.esikler` altındaki değerler. Hiçbiri doğa kanunu değil; hepsi
tartışmaya açık ve düzenlenebilir.

| Eşik | Varsayılan | Gerekçe |
|---|---|---|
| `acil_fon_ay_min` | 6 | Yaygın kabul 3-6 ay. Düzensiz gelirde 6+ ay; tek işverene bağlı, iş bulma süresi uzun sektörlerde daha da yukarı |
| `dti_max` | 0,36 | Bankaların kredi tahsisinde kullandığı klasik sınır. Üstü, yeni kredi kapasitesinin bittiği anlamına gelir |
| `kart_faiz_uyari` | 0,30 | Bu faizin üstündeki borcu kapatmak, aynı oranda **garantili ve vergisiz** getiri demektir; piyasada garantili karşılığı yoktur |
| `tasarruf_orani_min` | 0,20 | Servet birikiminin ana motoru getiri değil tasarruf oranıdır — özellikle ilk 10 yılda |
| `tek_varlik_max_pay` | 0,40 | Tek sınıfın portföyü belirlemesini engeller |
| `likidite_min_pay` | 0,15 | Acil nakit ihtiyacında zararına satışı önler |

**Ülkeye göre ayarlanmalı.** Yüksek enflasyonlu bir ekonomide 6 aylık nakit
tamponun kendisi eriyen bir varlıktır; fon o zaman vadeli mevduat gibi
faiz getiren ama likit bir yerde tutulur. Eşikler profil netleştikçe birlikte
kalibre edilir.

---

## Bu hesap makinesinin yapamadıkları

Dürüst sınırlar — bunları bilmeden çıktıya güvenmek yanlış olur:

| Yapamaz | Neden |
|---|---|
| Güncel piyasa fiyatı çekmek | Canlı veri bağlantısı yok. `getiri`/`oynaklik` değerleri **senin girdiğin varsayımlardır**, piyasa öngörüsü değil |
| Belirli hisse/kripto önermek | Güncel bilanço, fiyat ve değerleme verisi ister |
| Vergi beyannamesi hesaplamak | Dilimli tarife, istisnalar, mahsuplar — mali müşavir işi |
| Kesin getiri vaat etmek | Kimse yapamaz. Her sayı koşullu bir projeksiyondur |
| Korelasyonlu risk modeli | Güvenilir kovaryans verisi yok (§8) |
| Kendi kendine güncellenmek | Profil verisini sen güncellersin; script tahmin etmez |

Yaptığı şey: **girdiğin veriden tutarlı, tekrarlanabilir ve denetlenebilir
sonuç üretmek.** Girdi kötüyse çıktı da kötüdür — ama en azından nerede
kötü olduğu görünür.
