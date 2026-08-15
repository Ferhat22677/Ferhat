#!/usr/bin/env python3
"""analiz.py içindeki finansal matematiğin doğrulaması.

Beklenen değerler elle türetilmiştir; scriptin çıktısından kopyalanmamıştır.
Yoksa test, hatayı hatanın kendisiyle doğrulamış olur.

Çalıştırma:  python3 finans/scripts/test_analiz.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from analiz import (  # noqa: E402
    HAFTA_AY,
    Profil,
    VeriHatasi,
    aylik_oran,
    fmt,
    gelecek_deger,
    hesapla,
    kalan_ay_hesapla,
    reel_oran,
    yuzde,
)

gecen = 0
kalan: list[str] = []


def esit(ad: str, bulunan: float, beklenen: float, tolerans: float = 1e-6) -> None:
    global gecen
    if abs(bulunan - beklenen) <= tolerans:
        gecen += 1
    else:
        kalan.append(f"{ad}: beklenen {beklenen!r}, bulunan {bulunan!r}")


def dogru(ad: str, kosul: bool) -> None:
    global gecen
    if kosul:
        gecen += 1
    else:
        kalan.append(ad)


# --- aylık oran ------------------------------------------------------------
# (1.42)^(1/12) − 1;  ln(1,42)=0,3506569 → /12 → e^0,0292214 = 1,0296534
esit("aylik_oran(%42)", aylik_oran(0.42), 0.0296534, 1e-6)
esit("aylik_oran(0)", aylik_oran(0.0), 0.0)
# 12 aylık bileşik, yıllık orana geri dönmeli
esit("aylik_oran tersinir", (1 + aylik_oran(0.55)) ** 12 - 1, 0.55, 1e-12)

# --- gelecek değer ---------------------------------------------------------
# Katkısız: 1000 anapara, %10 yıllık, 12 ay → tam 1100
esit("FV katkısız", gelecek_deger(1000, 0, 0.10, 12), 1100.0, 1e-9)
# Getirisiz: sadece katkıların toplamı
esit("FV getirisiz", gelecek_deger(500, 100, 0.0, 24), 500 + 2400)
# Anüite: PMT·((1+i)^n−1)/i,  i=(1,12)^(1/12)−1=0,00948879 → 1000·0,12/0,00948879
esit("FV anüite", gelecek_deger(0, 1000, 0.12, 12), 12646.5, 0.5)
# Sıfır ay → anapara değişmez
esit("FV sıfır ay", gelecek_deger(750, 100, 0.30, 0), 750.0)

# --- reel oran -------------------------------------------------------------
esit("reel: nominal = enflasyon", reel_oran(0.32, 0.32), 0.0, 1e-12)
esit("reel: 1,10/1,05", reel_oran(0.10, 0.05), 0.047619047, 1e-8)
# Kaba çıkarma (n−e) yüksek enflasyonda yanıltır: 0,50−0,40 = 0,10 ama doğrusu 0,0714
esit("reel: kaba çıkarmadan farklı", reel_oran(0.50, 0.40), 0.0714285714, 1e-8)

# --- borç kapanma süresi ---------------------------------------------------
esit("faizsiz borç", kalan_ay_hesapla(12000, 0.0, 1000), 12.0)
# 35.000 · %55 · 5.000 taksit:  i=0,0371965 → n = −ln(1−0,2603755)/ln(1,0371965)
esit("faizli borç", kalan_ay_hesapla(35000, 0.55, 5000), 8.259, 0.01)
# Taksit (1.000) aylık faizi (35.000·0,0371965 = 1.302) karşılamıyor → kapanmaz
dogru("kapanmayan borç None döner", kalan_ay_hesapla(35000, 0.55, 1000) is None)

# --- biçimlendirme ---------------------------------------------------------
dogru("binlik ayırıcı", fmt(1234567.0, "TRY") == "1.234.567 TRY")
dogru("ondalık virgül", fmt(1234.56, "", 2) == "1.234,56")
dogru("negatif yüzde", yuzde(-0.002) == "-%0,2")
dogru("boş değer", fmt(None) == "—")

# --- uçtan uca -------------------------------------------------------------
ORNEK = {
    "profil": {"para_birimi": "TRY", "risk_seviyesi": 6, "aylik_tasarruf_hedefi": 15000},
    "gelir": [
        {"ad": "Maaş", "tutar": 65000, "periyot": "aylik", "tur": "net"},
        {"ad": "Ek iş", "tutar": 4000, "periyot": "haftalik", "tur": "brut",
         "vergi_orani": 0.20},
        {"ad": "İkramiye", "tutar": 50000, "periyot": "tek_seferlik", "tur": "net"},
    ],
    "giderler": {
        "sabit": [{"ad": "Kira", "tutar": 18000, "periyot": "aylik",
                   "kategori": "barinma", "zorunlu": True}],
        "degisken": [{"ad": "Dışarıda yemek", "tutar": 6000, "periyot": "aylik",
                      "kategori": "gida", "zorunlu": False}],
    },
    "borclar": [{"ad": "Kart", "kalan_anapara": 35000, "yillik_faiz": 0.55,
                 "aylik_taksit": 5000}],
    "varliklar": [
        {"ad": "Mevduat", "sinif": "mevduat", "tutar": 150000},
        {"ad": "USD", "sinif": "doviz", "tutar": 1000, "para_birimi": "USD"},
        {"ad": "Ev", "sinif": "gayrimenkul", "tutar": 4000000, "gelir_getiriyor": False},
    ],
    "acil_durum_fonu": {"tutar": 46000},
    "varsayimlar": {
        "enflasyon_yillik": 0.32,
        "mevduat_faizi_yillik": 0.42,
        "kurlar": {"USD": 40.0},
        "varlik_siniflari": {
            "mevduat": {"risk": 2, "likit": True, "getiri": 0.42, "oynaklik": 0.02},
            "doviz": {"risk": 4, "likit": True, "getiri": 0.25, "oynaklik": 0.15},
            "gayrimenkul": {"risk": 5, "likit": False, "getiri": 0.28, "oynaklik": 0.15},
        },
        "esikler": {"acil_fon_ay_min": 6, "dti_max": 0.36, "kart_faiz_uyari": 0.30,
                    "tasarruf_orani_min": 0.20, "tek_varlik_max_pay": 0.40,
                    "likidite_min_pay": 0.15},
    },
}

s = hesapla(Profil(ORNEK))

# Gelir: 65.000 + 4.000·(52/12)·0,80 = 65.000 + 13.866,67.  Tek seferlik hariç.
esit("aylık net gelir", s["aylik_net_gelir"], 65000 + 4000 * HAFTA_AY * 0.80, 1e-6)
dogru("tek seferlik gelir akışa girmez", s["aylik_net_gelir"] < 80000)
esit("haftalık gelir", s["haftalik_net_gelir"], s["aylik_net_gelir"] / HAFTA_AY, 1e-9)

esit("toplam gider", s["toplam_gider"], 24000)
esit("zorunlu gider", s["zorunlu_gider"], 18000)
esit("kısılabilir gider", s["kisilabilir_gider"], 6000)

# 78.866,67 − 24.000 − 5.000
esit("nakit akışı", s["nakit_akisi"], 65000 + 4000 * HAFTA_AY * 0.80 - 24000 - 5000, 1e-6)
esit("tasarruf oranı", s["tasarruf_orani"], s["nakit_akisi"] / s["aylik_net_gelir"], 1e-12)
esit("DTI", s["dti"], 5000 / s["aylik_net_gelir"], 1e-12)

# Varlıklar: 150.000 + 1.000·40 + 4.000.000
esit("toplam varlık", s["toplam_varlik"], 150000 + 40000 + 4000000)
esit("döviz çevrimi", [a["tutar"] for a in s["varliklar"] if a["sinif"] == "doviz"][0], 40000)
esit("net değer", s["net_deger"], 4190000 - 35000)

# Oturulan konut yatırım portföyünün dışında
esit("portföy büyüklüğü", s["portfoy_buyuklugu"], 190000)
esit("mevduat ağırlığı", s["agirlik"]["mevduat"], 150000 / 190000, 1e-12)
# 0,7895·0,42 + 0,2105·0,25
esit("portföy getirisi", s["portfoy_getiri"],
     (150000 * 0.42 + 40000 * 0.25) / 190000, 1e-12)
esit("portföy risk puanı", s["portfoy_risk_puani"], (150000 * 2 + 40000 * 4) / 190000, 1e-12)
esit("likit pay", s["likit_pay"], 1.0, 1e-12)
esit("HHI", s["hhi"], (150000 / 190000) ** 2 + (40000 / 190000) ** 2, 1e-12)

# Acil fon: 46.000 / (18.000 zorunlu + 5.000 taksit) = 2,0 ay
esit("acil fon kapsamı", s["acil_fon_ay"], 2.0, 1e-9)

basliklar = {u["baslik"] for u in s["uyarilar"]}
dogru("acil fon uyarısı", "Acil durum fonu yetersiz" in basliklar)
dogru("yüksek faiz uyarısı", any("Yüksek faizli borç" in x for x in basliklar))
dogru("reel getiri uyarısı yok (0,3542 > 0,32)",
      "Portföyün reel getirisi negatif" not in basliklar)

# --- hata yolları ----------------------------------------------------------
try:
    hesapla(Profil({**ORNEK, "varliklar": [{"ad": "X", "sinif": "yokboyle", "tutar": 1}]}))
    kalan.append("tanımsız varlık sınıfı hata vermeli")
except VeriHatasi:
    gecen += 1

try:
    hesapla(Profil({**ORNEK, "gelir": [{"ad": "X", "tutar": 1, "periyot": "ayda_bir"}]}))
    kalan.append("geçersiz periyot hata vermeli")
except VeriHatasi:
    gecen += 1

try:
    hesapla(Profil({**ORNEK,
                    "varliklar": [{"ad": "X", "sinif": "doviz", "tutar": 1,
                                   "para_birimi": "GBP"}]}))
    kalan.append("tanımsız kur hata vermeli")
except VeriHatasi:
    gecen += 1


# ---------------------------------------------------------------------------
if kalan:
    print(f"{len(kalan)} test BAŞARISIZ ({gecen} geçti):\n")
    for k in kalan:
        print(f"  ✗ {k}")
    raise SystemExit(1)

print(f"{gecen} test geçti.")
