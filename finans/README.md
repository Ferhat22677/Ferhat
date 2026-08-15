# Kişisel Finans Sistemi

Gelir, gider, borç ve varlık verisinden **10 bölümlük finansal rapor** üreten
hesap altyapısı. Rapordaki hiçbir sayı elle yazılmaz — hepsi tek bir girdi
dosyasından hesaplanır ve yeniden üretilebilir.

```
finans/
  data/profil.ornek.yaml  şablon + şema (versiyonlanır)
  data/profil.yaml        ← senin gerçek verin. .gitignore'da, commit EDİLMEZ
  scripts/analiz.py       raporu üretir
  scripts/test_analiz.py  matematiğin doğrulaması (42 test)
  docs/00-yontem.md       hangi sayı hangi formülle — ve neyi yapamadığı
  docs/01-karar-cercevesi.md  yatırım kararı çerçevesi, öncelik sırası, 6 soru
  raporlar/rapor.md       üretilen çıktı (o da commit edilmez)
```

## ⚠️ Önce bunu oku — bu depo herkese açık

`Ferhat22677/Ferhat` **public** bir depodur. Maaş, borç, varlık ve banka bilgisi
buraya commit edilirse herkes tarafından görülebilir; git geçmişinden silmek de
kolay değildir. Bu yüzden:

- Gerçek veri **sadece** `finans/data/profil.yaml` içinde tutulur ve bu dosya
  `.gitignore` içindedir.
- Üretilen raporlar (`finans/raporlar/*.md`) de commit edilmez.
- Depoya giren tek şey **şablon, kod ve yöntem**dir — rakamlar değil.

Verinin depoda saklanmasını istiyorsan önce depoyu **private** yap; ancak o
zaman `.gitignore` satırları kaldırılabilir.

## Kullanım

```bash
pip install pyyaml

cp finans/data/profil.ornek.yaml finans/data/profil.yaml   # bir kez
# profil.yaml'ı kendi rakamlarınla doldur

python3 finans/scripts/analiz.py --eksik   # hangi veriler eksik
python3 finans/scripts/analiz.py           # raporu üret → finans/raporlar/rapor.md
python3 finans/scripts/test_analiz.py      # matematiği doğrula
```

Gelir, gider ya da varlık değiştiğinde `data/profil.yaml` güncellenir ve script
yeniden çalıştırılır. Rapor tamamen yeniden hesaplanır; kısmi güncelleme yok.

## Rapor içeriği

1. Finansal Durum Özeti · 2. Gelir-Gider Analizi · 3. Tasarruf Durumu ·
4. Risk Analizi · 5. Portföy Analizi · 6. Yatırım Fırsatları ·
7. Kaçınılması Gereken Riskler · 8. 30 Gün Planı · 9. 1 Yıl Planı ·
10. Öncelikli 5 Adım

Hesaplananlar: nakit akışı, tasarruf oranı, DTI, acil fon kapsamı, borç kapanma
süresi (çığ sırası), varlık dağılımı, portföy risk puanı, HHI yoğunlaşma,
likidite payı, beklenen getiri, reel getiri (Fisher), 1 yıllık senaryo bandı,
1/5/10/20 yıllık bileşik projeksiyon — nominal **ve** alım gücü cinsinden.

## Tasarım kuralları

**Eksik veri tahmin edilmez.** Bir girdi yoksa ona dayanan bölüm "EKSİK VERİ"
olarak işaretlenir. Uydurulmuş bir sayı, yanlış bir karardır.

**Şema hatası sessiz geçmez.** Tanımsız varlık sınıfı, geçersiz periyot ya da
eksik döviz kuru scripti durdurur. Sessizce yanlış hesaplamaktansa hata verir.

**Varsayımlar görünür ve düzenlenebilir.** Beklenen getiri, oynaklık, enflasyon
ve tüm uyarı eşikleri `profil.yaml` içinde — kodun içine gömülü değil. Bunlar
**girdi parametresidir, piyasa öngörüsü değildir.** Katılmadığın değeri
değiştirirsin, rapor kendini yeniden hesaplar.

**Riskte muhafazakâr taraf seçilir.** Portföy oynaklığı korelasyon = 1 kabulüyle
üst sınırdan hesaplanır. Gerekçesi: [00-yontem §8](docs/00-yontem.md).

## Bu sistemin yapamadıkları

| Yapamaz | Neden |
|---|---|
| Canlı fiyat / kur çekmek | Piyasa veri bağlantısı yok. Kurları ve beklenen getirileri sen girersin |
| Belirli hisse/kripto önermek | Güncel değerleme verisi ister; script bunu üretmez, uydurmaz |
| Her gün haber taramak | Bu depo bir script; kendi kendine çalışmaz. Günlük takip için zamanlanmış bir görev kurulması gerekir |
| Vergi beyannamesi hesaplamak | Dilimli tarife ve istisnalar mali müşavir işidir. Buradaki vergi satırı planlama amaçlı yaklaşıklamadır |
| Getiri garanti etmek | Her sayı koşullu bir projeksiyondur |

Ayrıntılı sınırlar: [00-yontem.md](docs/00-yontem.md#bu-hesap-makinesinin-yapamadıkları).

## Sorumluluk sınırı

Bu depo bir hesaplama aracıdır, yatırım danışmanlığı değildir. Üretilen
raporlar girilen veriden ve `profil.yaml` içindeki varsayımlardan türetilir;
hiçbir çıktı garantili kazanç anlamına gelmez. Vergi ve hukuki konularda nihai
kaynak yetkili mali müşavir/avukattır.
