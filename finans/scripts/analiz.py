#!/usr/bin/env python3
"""Kişisel finans raporunu finans/data/profil.yaml'dan üretir.

Rapordaki hiçbir sayı elle yazılmaz. Profil dosyasını güncelle, scripti
çalıştır — 10 bölümlük rapor yeniden hesaplanır.

Kullanım:
    python3 finans/scripts/analiz.py           # raporu dosyaya yaz + ekrana bas
    python3 finans/scripts/analiz.py --print   # sadece ekrana bas
    python3 finans/scripts/analiz.py --eksik   # hangi veriler eksik, onu listele

Tasarım kuralı: eksik veri tahmin EDİLMEZ. Bir girdi yoksa ona dayanan bölüm
"EKSİK VERİ" olarak işaretlenir. Uydurulmuş bir sayı, yanlış bir karardır.
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass, field
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML gerekli:  pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
PROFIL = ROOT / "data" / "profil.yaml"
ORNEK = ROOT / "data" / "profil.ornek.yaml"
RAPOR = ROOT / "raporlar" / "rapor.md"

HAFTA_AY = 52 / 12  # yılda 52 hafta / 12 ay — "4 hafta" kabulü yılda 4 hafta kaybettirir

PERIYOT_CARPANI = {
    "aylik": 1.0,
    "haftalik": HAFTA_AY,
    "yillik": 1 / 12,
    "gunluk": 365 / 12,
}


class VeriHatasi(Exception):
    """profil.yaml şemaya uymuyor — sessizce yanlış hesaplamaktansa dur."""


# ---------------------------------------------------------------------------
# Biçimlendirme
# ---------------------------------------------------------------------------

def fmt(x: float | None, birim: str = "", basamak: int = 0) -> str:
    """Türkçe sayı biçimi: 1.234.567,89"""
    if x is None:
        return "—"
    s = f"{x:,.{basamak}f}".replace(",", "\x00").replace(".", ",").replace("\x00", ".")
    return f"{s} {birim}".strip()


def ondalik(x: float | None, basamak: int = 1) -> str:
    """Ondalık ayırıcı virgül: 1.9 → 1,9"""
    if x is None:
        return "—"
    return f"{x:.{basamak}f}".replace(".", ",")


def yuzde(x: float | None, basamak: int = 1) -> str:
    """Türkçe yazımda işaret yüzde imininin önüne gelir: -%0,2"""
    if x is None:
        return "—"
    isaret = "-" if x < 0 else ""
    return f"{isaret}%{abs(x) * 100:.{basamak}f}".replace(".", ",")


def bayrak(iyi: bool) -> str:
    return "✅" if iyi else "⚠️"


# ---------------------------------------------------------------------------
# Yükleme ve doğrulama
# ---------------------------------------------------------------------------

@dataclass
class Profil:
    ham: dict
    eksikler: list[str] = field(default_factory=list)

    def al(self, yol: str, zorunlu: bool = False, etiket: str = "") -> object:
        """Noktalı yolla değer oku; yoksa (ve zorunluysa) eksik listesine yaz."""
        dugum: object = self.ham
        for parca in yol.split("."):
            if not isinstance(dugum, dict):
                dugum = None
                break
            dugum = dugum.get(parca)
        if dugum in (None, "", [], {}) and zorunlu:
            self.eksikler.append(etiket or yol)
            return None
        return dugum

    # -- para birimi ------------------------------------------------------
    @property
    def birim(self) -> str:
        return self.ham.get("profil", {}).get("para_birimi") or "?"

    @property
    def kurlar(self) -> dict:
        return (self.ham.get("varsayimlar", {}) or {}).get("kurlar") or {}

    def tutar(self, kalem: dict) -> float:
        """Kalemin tutarını ana para birimine çevir."""
        ham = kalem.get("tutar")
        if ham is None:
            raise VeriHatasi(f"'{kalem.get('ad', '?')}' kaleminde tutar yok")
        pb = kalem.get("para_birimi")
        if not pb or pb == self.birim:
            return float(ham)
        kur = self.kurlar.get(pb)
        if kur is None:
            raise VeriHatasi(
                f"'{kalem.get('ad', '?')}' {pb} cinsinden ama "
                f"varsayimlar.kurlar altında {pb} kuru tanımlı değil"
            )
        return float(ham) * float(kur)

    def aylik(self, kalem: dict) -> float:
        """Kalemi aylık tutara indirge. Tek seferlik kalemler akışa girmez."""
        periyot = kalem.get("periyot", "aylik")
        if periyot == "tek_seferlik":
            return 0.0
        if periyot not in PERIYOT_CARPANI:
            raise VeriHatasi(
                f"'{kalem.get('ad', '?')}' kaleminde geçersiz periyot: {periyot!r}. "
                f"Geçerli: {', '.join(PERIYOT_CARPANI)}, tek_seferlik"
            )
        return self.tutar(kalem) * PERIYOT_CARPANI[periyot]

    def net_aylik_gelir_kalemi(self, kalem: dict) -> float:
        """Brüt gelirse vergiyi düş."""
        brut = self.aylik(kalem)
        if kalem.get("tur") == "brut":
            oran = kalem.get("vergi_orani")
            if oran is None:
                oran = self.al("varsayimlar.gelir_vergisi_dilimi")
            if oran is None:
                raise VeriHatasi(
                    f"'{kalem.get('ad', '?')}' brüt girilmiş ama vergi oranı yok "
                    f"(kalemde `vergi_orani` ya da varsayimlar.gelir_vergisi_dilimi)"
                )
            return brut * (1 - float(oran))
        return brut


def yukle(yol: Path = PROFIL) -> Profil:
    if not yol.exists():
        sys.exit(
            f"{yol} bulunamadı.\n\n"
            f"Gerçek veri dosyası depoya girmez (depo herkese açık). Şablondan üret:\n"
            f"    cp {ORNEK.relative_to(ROOT.parent)} {PROFIL.relative_to(ROOT.parent)}\n"
            f"sonra kendi rakamlarınla doldur."
        )
    with yol.open(encoding="utf-8") as fh:
        return Profil(yaml.safe_load(fh) or {})


# ---------------------------------------------------------------------------
# Finansal matematik
# ---------------------------------------------------------------------------

def aylik_oran(yillik: float) -> float:
    """Yıllık efektif oranı aylık bileşiğe çevir: (1+r)^(1/12) - 1.

    r/12 kestirmesi yüksek faizde ciddi sapar: %42 yıllık için r/12 = %3,50,
    doğrusu %2,97. Yıl sonunda fark tek haneli yüzde puan değil, kat kat.
    """
    return (1 + yillik) ** (1 / 12) - 1


def gelecek_deger(anapara: float, aylik_katki: float, yillik_getiri: float, ay: int) -> float:
    """Bileşik büyüme + düzenli katkı (dönem sonu ödemeli anüite).

    FV = P(1+i)^n + PMT · ((1+i)^n − 1) / i
    """
    i = aylik_oran(yillik_getiri)
    if abs(i) < 1e-12:
        return anapara + aylik_katki * ay
    buyume = (1 + i) ** ay
    return anapara * buyume + aylik_katki * (buyume - 1) / i


def reel_oran(nominal: float, enflasyon: float) -> float:
    """Fisher: (1+n)/(1+e) − 1. n − e kestirmesi yüksek enflasyonda yanıltır."""
    return (1 + nominal) / (1 + enflasyon) - 1


def kalan_ay_hesapla(anapara: float, yillik_faiz: float, taksit: float) -> float | None:
    """Sabit taksitle borcun kaç ayda biteceği.

    n = −ln(1 − i·P/PMT) / ln(1+i);  taksit faizi karşılamıyorsa borç kapanmaz.
    """
    i = aylik_oran(yillik_faiz)
    if i <= 0:
        return anapara / taksit if taksit > 0 else None
    if taksit <= anapara * i:
        return None  # taksit aylık faizi bile karşılamıyor — borç büyüyor
    import math
    return -math.log(1 - i * anapara / taksit) / math.log(1 + i)


# ---------------------------------------------------------------------------
# Hesaplama
# ---------------------------------------------------------------------------

def hesapla(p: Profil) -> dict:
    s: dict = {"eksikler": [], "uyarilar": [], "notlar": []}

    v = p.ham.get("varsayimlar") or {}
    siniflar = v.get("varlik_siniflari") or {}
    esik = v.get("esikler") or {}
    s["esik"] = esik
    s["birim"] = p.birim

    enf = v.get("enflasyon_yillik")
    s["enflasyon"] = enf
    s["mevduat_faizi"] = v.get("mevduat_faizi_yillik")

    # -- gelir ------------------------------------------------------------
    gelirler = p.ham.get("gelir") or []
    s["gelir_kalemleri"] = [
        {"ad": g.get("ad", "?"), "aylik": p.net_aylik_gelir_kalemi(g),
         "duzenli": g.get("duzenli", True)}
        for g in gelirler
    ]
    s["aylik_net_gelir"] = sum(g["aylik"] for g in s["gelir_kalemleri"])
    s["duzenli_gelir"] = sum(g["aylik"] for g in s["gelir_kalemleri"] if g["duzenli"])
    s["haftalik_net_gelir"] = s["aylik_net_gelir"] / HAFTA_AY if s["aylik_net_gelir"] else 0.0
    if not gelirler:
        s["eksikler"].append("gelir kalemleri")

    # -- gider ------------------------------------------------------------
    gid = p.ham.get("giderler") or {}
    kalemler = []
    for tip in ("sabit", "degisken"):
        for g in gid.get(tip) or []:
            kalemler.append({
                "ad": g.get("ad", "?"),
                "tip": tip,
                "kategori": g.get("kategori", "diger"),
                "zorunlu": bool(g.get("zorunlu", True)),
                "aylik": p.aylik(g),
            })
    s["gider_kalemleri"] = kalemler
    s["sabit_gider"] = sum(k["aylik"] for k in kalemler if k["tip"] == "sabit")
    s["degisken_gider"] = sum(k["aylik"] for k in kalemler if k["tip"] == "degisken")
    s["toplam_gider"] = s["sabit_gider"] + s["degisken_gider"]
    s["zorunlu_gider"] = sum(k["aylik"] for k in kalemler if k["zorunlu"])
    s["kisilabilir_gider"] = sum(k["aylik"] for k in kalemler if not k["zorunlu"])
    if not kalemler:
        s["eksikler"].append("gider kalemleri")

    kat: dict[str, float] = {}
    for k in kalemler:
        kat[k["kategori"]] = kat.get(k["kategori"], 0.0) + k["aylik"]
    s["kategoriler"] = dict(sorted(kat.items(), key=lambda kv: -kv[1]))

    # -- borç -------------------------------------------------------------
    borclar = []
    for b in p.ham.get("borclar") or []:
        anapara = float(b.get("kalan_anapara") or 0)
        faiz = float(b.get("yillik_faiz") or 0)
        taksit = float(b.get("aylik_taksit") or 0)
        borclar.append({
            "ad": b.get("ad", "?"),
            "tur": b.get("tur", "?"),
            "anapara": anapara,
            "faiz": faiz,
            "taksit": taksit,
            "aylik_faiz_maliyeti": anapara * aylik_oran(faiz),
            "kalan_ay": b.get("kalan_ay") or kalan_ay_hesapla(anapara, faiz, taksit),
        })
    borclar.sort(key=lambda b: -b["faiz"])  # çığ (avalanche) sırası
    s["borclar"] = borclar
    s["toplam_borc"] = sum(b["anapara"] for b in borclar)
    s["aylik_taksit"] = sum(b["taksit"] for b in borclar)
    s["aylik_faiz_yuku"] = sum(b["aylik_faiz_maliyeti"] for b in borclar)

    # -- nakit akışı ------------------------------------------------------
    if s["aylik_net_gelir"]:
        s["nakit_akisi"] = s["aylik_net_gelir"] - s["toplam_gider"] - s["aylik_taksit"]
        s["tasarruf_orani"] = s["nakit_akisi"] / s["aylik_net_gelir"]
        s["dti"] = s["aylik_taksit"] / s["aylik_net_gelir"]
    else:
        s["nakit_akisi"] = s["tasarruf_orani"] = s["dti"] = None

    s["tasarruf_hedefi"] = p.al("profil.aylik_tasarruf_hedefi")

    # -- varlıklar --------------------------------------------------------
    varliklar = []
    for a in p.ham.get("varliklar") or []:
        sinif = a.get("sinif")
        if sinif not in siniflar:
            raise VeriHatasi(
                f"'{a.get('ad', '?')}' varlığının sınıfı {sinif!r}, "
                f"varsayimlar.varlik_siniflari altında tanımlı değil. "
                f"Tanımlı sınıflar: {', '.join(siniflar)}"
            )
        par = siniflar[sinif]
        yatirim_disi = bool(a.get("yatirim_disi", False)) or (
            sinif == "gayrimenkul" and a.get("gelir_getiriyor") is False
        )
        varliklar.append({
            "ad": a.get("ad", "?"),
            "sinif": sinif,
            "tutar": p.tutar(a),
            "risk": par.get("risk"),
            "likit": bool(par.get("likit")),
            "getiri": par.get("getiri"),
            "oynaklik": par.get("oynaklik"),
            "yatirim_disi": yatirim_disi,
        })
    s["varliklar"] = varliklar
    s["toplam_varlik"] = sum(a["tutar"] for a in varliklar)
    s["net_deger"] = s["toplam_varlik"] - s["toplam_borc"]
    if not varliklar:
        s["eksikler"].append("varlıklar")

    portfoy = [a for a in varliklar if not a["yatirim_disi"]]
    s["portfoy_buyuklugu"] = sum(a["tutar"] for a in portfoy)

    dagilim: dict[str, float] = {}
    for a in portfoy:
        dagilim[a["sinif"]] = dagilim.get(a["sinif"], 0.0) + a["tutar"]
    s["dagilim"] = dict(sorted(dagilim.items(), key=lambda kv: -kv[1]))

    P = s["portfoy_buyuklugu"]
    if P > 0:
        agirlik = {k: v_ / P for k, v_ in dagilim.items()}
        s["agirlik"] = agirlik
        s["portfoy_getiri"] = sum(w * siniflar[k]["getiri"] for k, w in agirlik.items())
        # Oynaklık: korelasyon = 1 kabul edilir (ağırlıklı ortalama). Bu ÜST
        # sınırdır; gerçek portföyde çeşitlendirme bunu düşürür. Riski olduğundan
        # düşük göstermemek için bilinçli olarak muhafazakâr taraf seçildi.
        s["portfoy_oynaklik"] = sum(w * siniflar[k]["oynaklik"] for k, w in agirlik.items())
        s["portfoy_risk_puani"] = sum(w * siniflar[k]["risk"] for k, w in agirlik.items())
        s["hhi"] = sum(w ** 2 for w in agirlik.values())
        s["etkin_sinif_sayisi"] = 1 / s["hhi"]
        s["likit_pay"] = sum(
            a["tutar"] for a in portfoy if a["likit"]
        ) / P
        s["en_buyuk_sinif"] = max(agirlik.items(), key=lambda kv: kv[1])
        if enf is not None:
            s["portfoy_reel_getiri"] = reel_oran(s["portfoy_getiri"], enf)
    else:
        for k in ("agirlik", "portfoy_getiri", "portfoy_oynaklik", "portfoy_risk_puani",
                  "hhi", "etkin_sinif_sayisi", "likit_pay", "en_buyuk_sinif",
                  "portfoy_reel_getiri"):
            s[k] = None

    # -- acil durum fonu --------------------------------------------------
    adf = (p.ham.get("acil_durum_fonu") or {}).get("tutar")
    s["acil_fon"] = adf
    zorunlu_toplam = s["zorunlu_gider"] + s["aylik_taksit"]
    s["zorunlu_toplam"] = zorunlu_toplam
    s["acil_fon_ay"] = (adf / zorunlu_toplam) if (adf and zorunlu_toplam > 0) else None
    if adf is None:
        s["eksikler"].append("acil durum fonu tutarı")

    # -- risk profili uyumu ----------------------------------------------
    s["risk_seviyesi"] = p.al("profil.risk_seviyesi")
    if s["risk_seviyesi"] and s["portfoy_risk_puani"] is not None:
        s["risk_farki"] = s["portfoy_risk_puani"] - float(s["risk_seviyesi"])
    else:
        s["risk_farki"] = None

    # -- projeksiyon ------------------------------------------------------
    katki = s["nakit_akisi"] if s["nakit_akisi"] and s["nakit_akisi"] > 0 else 0.0
    if s["portfoy_getiri"] is not None:
        s["projeksiyon"] = []
        for yil in (1, 5, 10, 20):
            nominal = gelecek_deger(P, katki, s["portfoy_getiri"], yil * 12)
            satir = {"yil": yil, "nominal": nominal, "yatirilan": P + katki * yil * 12}
            if enf is not None:
                satir["reel"] = gelecek_deger(P, katki, reel_oran(s["portfoy_getiri"], enf), yil * 12)
            s["projeksiyon"].append(satir)

        # 1 yıllık senaryo bandı (normal dağılım varsayımı — kuyruk riskini
        # olduğundan hafif gösterir; kripto ve girişimde bilhassa)
        mu, sd = s["portfoy_getiri"], s["portfoy_oynaklik"]
        s["senaryo"] = {
            "en_iyi": mu + 2 * sd,
            "iyi": mu + sd,
            "beklenen": mu,
            "kotu": mu - sd,
            "en_kotu": max(mu - 2 * sd, -1.0),
        }

    # -- kısılabilir harcamanın 10 yıllık maliyeti ------------------------
    if s["kisilabilir_gider"] > 0 and s["portfoy_getiri"] is not None:
        s["kisilabilir_10y"] = gelecek_deger(0, s["kisilabilir_gider"], s["portfoy_getiri"], 120)

    s["girdi_yolu"] = "finans/data/profil.yaml"
    s["uyarilar"] = uyarilar_uret(s)
    return s


def uyarilar_uret(s: dict) -> list[dict]:
    """Eşik tabanlı kırmızı bayraklar. Her biri sayıyla gerekçelendirilir."""
    e = s["esik"]
    u: list[dict] = []

    if s["acil_fon_ay"] is not None:
        alt = e.get("acil_fon_ay_min", 6)
        if s["acil_fon_ay"] < alt:
            acik = alt * s["zorunlu_toplam"] - s["acil_fon"]
            u.append({
                "seviye": "yuksek" if s["acil_fon_ay"] < 3 else "orta",
                "baslik": "Acil durum fonu yetersiz",
                "detay": f"{ondalik(s['acil_fon_ay'])} aylık kapsam var, eşik {alt} ay. "
                         f"Açık: {fmt(acik, s['birim'])}.",
            })

    if s["dti"] is not None and s["dti"] > e.get("dti_max", 0.36):
        u.append({
            "seviye": "yuksek",
            "baslik": "Borç yükü yüksek",
            "detay": f"Taksit/gelir oranı {yuzde(s['dti'])}, eşik {yuzde(e.get('dti_max', 0.36))}. "
                     f"Yeni kredi kapasitesi yok.",
        })

    kart_esik = e.get("kart_faiz_uyari", 0.30)
    for b in s["borclar"]:
        if b["faiz"] > kart_esik:
            u.append({
                "seviye": "yuksek",
                "baslik": f"Yüksek faizli borç: {b['ad']}",
                "detay": f"Yıllık {yuzde(b['faiz'])} faiz, aylık faiz maliyeti "
                         f"{fmt(b['aylik_faiz_maliyeti'], s['birim'])}. "
                         f"Bu orandan yüksek garantili getiri yok — yatırımdan önce bu kapanır.",
            })
        if b["kalan_ay"] is None:
            u.append({
                "seviye": "yuksek",
                "baslik": f"Kapanmayan borç: {b['ad']}",
                "detay": "Aylık taksit, aylık faizi karşılamıyor. Borç her ay büyüyor.",
            })

    if s["tasarruf_orani"] is not None:
        alt = e.get("tasarruf_orani_min", 0.20)
        if s["tasarruf_orani"] < alt:
            u.append({
                "seviye": "yuksek" if s["tasarruf_orani"] < 0 else "orta",
                "baslik": "Tasarruf oranı düşük",
                "detay": f"{yuzde(s['tasarruf_orani'])}, eşik {yuzde(alt)}. "
                         + ("Nakit akışı NEGATİF — her ay varlık eriyor."
                            if s["tasarruf_orani"] < 0 else ""),
            })

    if s["en_buyuk_sinif"]:
        sinif, pay = s["en_buyuk_sinif"]
        ust = e.get("tek_varlik_max_pay", 0.40)
        if pay > ust:
            u.append({
                "seviye": "orta",
                "baslik": f"Yoğunlaşma riski: {sinif}",
                "detay": f"Portföyün {yuzde(pay)} payı tek sınıfta, eşik {yuzde(ust)}. "
                         f"Etkin çeşitlendirme {ondalik(s['etkin_sinif_sayisi'])} sınıfa denk.",
            })

    if s["likit_pay"] is not None:
        alt = e.get("likidite_min_pay", 0.15)
        if s["likit_pay"] < alt:
            u.append({
                "seviye": "orta",
                "baslik": "Likidite düşük",
                "detay": f"Portföyün likit payı {yuzde(s['likit_pay'])}, eşik {yuzde(alt)}. "
                         f"Acil nakit ihtiyacında zararına satış riski.",
            })

    if s["risk_farki"] is not None and abs(s["risk_farki"]) >= 2:
        yon = "üzerinde" if s["risk_farki"] > 0 else "altında"
        u.append({
            "seviye": "orta",
            "baslik": f"Portföy risk profilinin {yon}",
            "detay": f"Portföy risk puanı {ondalik(s['portfoy_risk_puani'])}/10, "
                     f"beyan ettiğin risk seviyesi {s['risk_seviyesi']}/10.",
        })

    if s.get("portfoy_reel_getiri") is not None and s["portfoy_reel_getiri"] < 0:
        u.append({
            "seviye": "yuksek",
            "baslik": "Portföyün reel getirisi negatif",
            "detay": f"Nominal {yuzde(s['portfoy_getiri'])}, enflasyon "
                     f"{yuzde(s['enflasyon'])} → reel {yuzde(s['portfoy_reel_getiri'])}. "
                     f"Portföy nominalde büyürken alım gücü kaybediyor.",
        })

    sira = {"yuksek": 0, "orta": 1, "dusuk": 2}
    u.sort(key=lambda x: sira.get(x["seviye"], 3))
    return u


# ---------------------------------------------------------------------------
# Rapor
# ---------------------------------------------------------------------------

def rapor_uret(p: Profil, s: dict) -> str:
    b = s["birim"]
    o: list[str] = []
    ek = o.append

    tarih = (p.ham.get("varsayimlar") or {}).get("guncelleme_tarihi") or "tarih girilmemiş"
    ek("# Finansal Rapor\n")
    ek(f"> Üretim: `finans/scripts/analiz.py` · Girdi: `{s['girdi_yolu']}` "
       f"· Varsayım tarihi: {tarih}\n")

    if s["eksikler"]:
        ek("> **Eksik veri:** " + ", ".join(s["eksikler"]) +
           ". Bu kalemlere dayanan bölümler hesaplanmadı.\n")

    # 1 --------------------------------------------------------------------
    ek("## 1. Finansal Durum Özeti\n")
    ek("| Kalem | Tutar |")
    ek("|---|---:|")
    ek(f"| Toplam varlık | {fmt(s['toplam_varlik'], b)} |")
    ek(f"| Toplam borç | {fmt(-s['toplam_borc'], b)} |")
    ek(f"| **Net değer** | **{fmt(s['net_deger'], b)}** |")
    ek(f"| Yatırılabilir portföy | {fmt(s['portfoy_buyuklugu'], b)} |")
    ek(f"| Aylık net gelir | {fmt(s['aylik_net_gelir'], b)} |")
    ek(f"| Haftalık net gelir | {fmt(s['haftalik_net_gelir'], b)} |")
    ek(f"| Aylık toplam gider | {fmt(s['toplam_gider'], b)} |")
    ek(f"| Aylık borç taksiti | {fmt(s['aylik_taksit'], b)} |")
    ek(f"| **Aylık nakit akışı** | **{fmt(s['nakit_akisi'], b)}** |")
    ek("")

    # 2 --------------------------------------------------------------------
    ek("## 2. Gelir-Gider Analizi\n")
    if s["gelir_kalemleri"]:
        ek("**Gelir**\n")
        ek("| Kaynak | Aylık | Pay | Düzenli |")
        ek("|---|---:|---:|:--:|")
        for g in s["gelir_kalemleri"]:
            pay = g["aylik"] / s["aylik_net_gelir"] if s["aylik_net_gelir"] else 0
            ek(f"| {g['ad']} | {fmt(g['aylik'], b)} | {yuzde(pay)} | "
               f"{'evet' if g['duzenli'] else 'hayır'} |")
        ek("")
        if s["aylik_net_gelir"]:
            tek_kaynak = max(g["aylik"] for g in s["gelir_kalemleri"]) / s["aylik_net_gelir"]
            ek(f"Gelir yoğunlaşması: en büyük kaynak toplam gelirin {yuzde(tek_kaynak)} payına sahip. "
               f"{'Tek kaynak riski yüksek — bu kaynak kesilirse nakit akışı çöker.' if tek_kaynak > 0.8 else ''}\n")

    if s["kategoriler"]:
        ek("**Gider — kategoriye göre**\n")
        ek("| Kategori | Aylık | Gelire oran | Gidere oran |")
        ek("|---|---:|---:|---:|")
        for k, tut in s["kategoriler"].items():
            gel = tut / s["aylik_net_gelir"] if s["aylik_net_gelir"] else None
            ek(f"| {k} | {fmt(tut, b)} | {yuzde(gel)} | {yuzde(tut / s['toplam_gider'])} |")
        ek(f"| **Toplam** | **{fmt(s['toplam_gider'], b)}** | "
           f"**{yuzde(s['toplam_gider'] / s['aylik_net_gelir']) if s['aylik_net_gelir'] else '—'}** | 100,0% |")
        ek("")
        ek(f"Sabit gider {fmt(s['sabit_gider'], b)} · Değişken gider {fmt(s['degisken_gider'], b)} "
           f"· Zorunlu {fmt(s['zorunlu_gider'], b)} · **Kısılabilir {fmt(s['kisilabilir_gider'], b)}**\n")
        if s.get("kisilabilir_10y"):
            ek(f"> Kısılabilir harcamanın tamamı bugünkü portföy getirisiyle yatırılsaydı, "
               f"10 yılda **{fmt(s['kisilabilir_10y'], b)}** olurdu. Bu, o harcamaların "
               f"gerçek fiyatı — sadece aylık {fmt(s['kisilabilir_gider'], b)} değil.\n")

        gereksiz = sorted(
            (k for k in s["gider_kalemleri"] if not k["zorunlu"]),
            key=lambda k: -k["aylik"],
        )
        if gereksiz:
            ek("**Kısılabilir kalemler (büyükten küçüğe)**\n")
            ek("| Kalem | Aylık | Yıllık |")
            ek("|---|---:|---:|")
            for k in gereksiz[:10]:
                ek(f"| {k['ad']} | {fmt(k['aylik'], b)} | {fmt(k['aylik'] * 12, b)} |")
            ek("")

    # 3 --------------------------------------------------------------------
    ek("## 3. Tasarruf Durumu\n")
    if s["tasarruf_orani"] is not None:
        hedef = s["tasarruf_hedefi"]
        ek("| Ölçüt | Değer | Eşik | Durum |")
        ek("|---|---:|---:|:--:|")
        alt = s["esik"].get("tasarruf_orani_min", 0.20)
        ek(f"| Tasarruf oranı | {yuzde(s['tasarruf_orani'])} | {yuzde(alt)} | "
           f"{bayrak(s['tasarruf_orani'] >= alt)} |")
        ek(f"| Aylık tasarruf | {fmt(s['nakit_akisi'], b)} | "
           f"{fmt(hedef, b) if hedef else '—'} | "
           f"{bayrak(hedef is not None and s['nakit_akisi'] >= hedef) if hedef else '—'} |")
        if hedef:
            fark = s["nakit_akisi"] - float(hedef)
            ek(f"| Hedefe fark | {fmt(fark, b)} | | |")
        ek("")
        ek(f"Hesap: {fmt(s['aylik_net_gelir'], b)} gelir − {fmt(s['toplam_gider'], b)} gider "
           f"− {fmt(s['aylik_taksit'], b)} taksit = **{fmt(s['nakit_akisi'], b)}**\n")
        if s["acil_fon_ay"] is not None:
            ek(f"Acil durum fonu: {fmt(s['acil_fon'], b)} = zorunlu giderin "
               f"**{ondalik(s['acil_fon_ay'])} ayı** (zorunlu gider + taksit = "
               f"{fmt(s['zorunlu_toplam'], b)}/ay)\n")
    else:
        ek("EKSİK VERİ — gelir girilmeden tasarruf oranı hesaplanamaz.\n")

    # 4 --------------------------------------------------------------------
    ek("## 4. Risk Analizi\n")
    ek("| Ölçüt | Değer | Eşik | Durum |")
    ek("|---|---:|---:|:--:|")
    e = s["esik"]
    if s["acil_fon_ay"] is not None:
        ek(f"| Acil fon kapsamı | {ondalik(s['acil_fon_ay'])} ay | {e.get('acil_fon_ay_min', 6)} ay | "
           f"{bayrak(s['acil_fon_ay'] >= e.get('acil_fon_ay_min', 6))} |")
    if s["dti"] is not None:
        ek(f"| Borç/gelir (DTI) | {yuzde(s['dti'])} | {yuzde(e.get('dti_max', 0.36))} | "
           f"{bayrak(s['dti'] <= e.get('dti_max', 0.36))} |")
    if s["likit_pay"] is not None:
        ek(f"| Likit varlık payı | {yuzde(s['likit_pay'])} | {yuzde(e.get('likidite_min_pay', 0.15))} | "
           f"{bayrak(s['likit_pay'] >= e.get('likidite_min_pay', 0.15))} |")
    if s["portfoy_risk_puani"] is not None:
        ek(f"| Portföy risk puanı | {ondalik(s['portfoy_risk_puani'])}/10 | "
           f"{s['risk_seviyesi'] or '—'}/10 | "
           f"{bayrak(abs(s['risk_farki']) < 2) if s['risk_farki'] is not None else '—'} |")
    if s["hhi"] is not None:
        ek(f"| Yoğunlaşma (HHI) | {ondalik(s['hhi'], 3)} | <0,250 | {bayrak(s['hhi'] < 0.25)} |")
        ek(f"| Etkin sınıf sayısı | {ondalik(s['etkin_sinif_sayisi'])} | ≥4 | "
           f"{bayrak(s['etkin_sinif_sayisi'] >= 4)} |")
    if s["aylik_faiz_yuku"]:
        ek(f"| Aylık faiz yükü | {fmt(s['aylik_faiz_yuku'], b)} | — | ⚠️ |")
    ek("")

    if s["borclar"]:
        ek("**Borçlar — faize göre sıralı (çığ yöntemi ödeme sırası)**\n")
        ek("| # | Borç | Kalan | Yıllık faiz | Taksit | Kalan ay | Aylık faiz maliyeti |")
        ek("|---|---|---:|---:|---:|---:|---:|")
        for i, bd in enumerate(s["borclar"], 1):
            ka = f"{ondalik(bd['kalan_ay'])} ay" if bd["kalan_ay"] else "**kapanmıyor**"
            ek(f"| {i} | {bd['ad']} | {fmt(bd['anapara'], b)} | {yuzde(bd['faiz'])} | "
               f"{fmt(bd['taksit'], b)} | {ka} | {fmt(bd['aylik_faiz_maliyeti'], b)} |")
        ek("")
        ek("> Çığ yöntemi: en yüksek faizli borca fazla ödeme yapılır. Matematiksel olarak "
           "en az toplam faiz burada ödenir; kartopu (en küçük bakiyeden başlama) yöntemi "
           "psikolojik olarak kolaydır ama daha pahalıdır.\n")

    # 5 --------------------------------------------------------------------
    ek("## 5. Portföy Analizi\n")
    if s["agirlik"]:
        ek("| Varlık sınıfı | Tutar | Pay | Risk | Likit | Beklenen getiri | Oynaklık |")
        ek("|---|---:|---:|:--:|:--:|---:|---:|")
        sin = (p.ham.get("varsayimlar") or {}).get("varlik_siniflari", {})
        for k, tut in s["dagilim"].items():
            par = sin[k]
            ek(f"| {k} | {fmt(tut, b)} | {yuzde(s['agirlik'][k])} | {par['risk']}/10 | "
               f"{'evet' if par['likit'] else 'hayır'} | {yuzde(par['getiri'])} | "
               f"{yuzde(par['oynaklik'])} |")
        ek(f"| **Portföy** | **{fmt(s['portfoy_buyuklugu'], b)}** | 100,0% | "
           f"**{ondalik(s['portfoy_risk_puani'])}/10** | {yuzde(s['likit_pay'])} | "
           f"**{yuzde(s['portfoy_getiri'])}** | **{yuzde(s['portfoy_oynaklik'])}** |")
        ek("")
        if s.get("portfoy_reel_getiri") is not None:
            ek(f"Reel beklenen getiri (enflasyon {yuzde(s['enflasyon'])} sonrası): "
               f"**{yuzde(s['portfoy_reel_getiri'])}**  \n"
               f"Hesap: (1 + {ondalik(s['portfoy_getiri'], 4)}) / (1 + {ondalik(s['enflasyon'], 4)}) − 1\n")
        if s["mevduat_faizi"] is not None:
            fark = s["portfoy_getiri"] - s["mevduat_faizi"]
            ek(f"Risksiz çıpaya göre: mevduat {yuzde(s['mevduat_faizi'])} · "
               f"portföy {yuzde(s['portfoy_getiri'])} → **{yuzde(fark)} risk primi**. "
               + ("Portföy, risksiz getiriyi aşmıyor — taşınan risk karşılıksız.\n"
                  if fark <= 0 else "\n"))

        if s.get("senaryo"):
            sc = s["senaryo"]
            ek("**1 yıllık senaryolar** (normal dağılım varsayımı, korelasyon = 1)\n")
            ek("| Senaryo | Getiri | Portföy değeri | Fark |")
            ek("|---|---:|---:|---:|")
            for ad, key in (("En iyi (+2σ)", "en_iyi"), ("İyi (+1σ)", "iyi"),
                            ("Beklenen", "beklenen"), ("Kötü (−1σ)", "kotu"),
                            ("En kötü (−2σ)", "en_kotu")):
                deg = s["portfoy_buyuklugu"] * (1 + sc[key])
                ek(f"| {ad} | {yuzde(sc[key])} | {fmt(deg, b)} | "
                   f"{fmt(deg - s['portfoy_buyuklugu'], b)} |")
            ek("")
            ek("> Bu aralık bir tahmindir, taahhüt değil. Normal dağılım varsayımı kuyruk "
               "riskini olduğundan **hafif** gösterir: kripto ve girişim varlıklarında "
               "gerçek düşüşler −2σ'nın altına iner. Korelasyon = 1 kabulü ise oynaklığı "
               "olduğundan **yüksek** gösterir. İki sapma ters yönlüdür.\n")
    else:
        ek("EKSİK VERİ — varlık girilmeden portföy analizi yapılamaz.\n")

    # 6 --------------------------------------------------------------------
    ek("## 6. Yatırım Fırsatları\n")
    firsat: list[str] = []
    if s["borclar"] and s["portfoy_getiri"] is not None:
        en_pahali = s["borclar"][0]
        if en_pahali["faiz"] > s["portfoy_getiri"]:
            firsat.append(
                f"**Borç kapatmak en yüksek getirili 'yatırım'.** `{en_pahali['ad']}` "
                f"yıllık {yuzde(en_pahali['faiz'])} faizli; portföyün beklenen getirisi "
                f"{yuzde(s['portfoy_getiri'])}. Bu borcu kapatmak, {yuzde(en_pahali['faiz'])} "
                f"**garantili ve vergisiz** getiriye denk — piyasada garantili karşılığı yok."
            )
    if s["acil_fon_ay"] is not None and s["acil_fon_ay"] < s["esik"].get("acil_fon_ay_min", 6):
        firsat.append(
            "**Acil fon tamamlanmadan yeni riskli pozisyon açılmamalı.** Fon yoksa, "
            "kötü bir ayda pozisyon en kötü fiyattan satılır — asıl kayıp buradan çıkar."
        )
    if s["likit_pay"] is not None and s["likit_pay"] < s["esik"].get("likidite_min_pay", 0.15):
        firsat.append("**Likidite artırımı** — yeni para likit sınıflara yönlendirilmeli.")
    if s["en_buyuk_sinif"] and s["en_buyuk_sinif"][1] > s["esik"].get("tek_varlik_max_pay", 0.40):
        sinif, pay = s["en_buyuk_sinif"]
        hedef_pay = s["esik"].get("tek_varlik_max_pay", 0.40)
        fazla = (pay - hedef_pay) * s["portfoy_buyuklugu"]
        firsat.append(
            f"**Yeniden dengeleme:** `{sinif}` payı {yuzde(pay)} → hedef {yuzde(hedef_pay)}. "
            f"Fazlalık {fmt(fazla, b)}. Satmak yerine yeni katkıları diğer sınıflara "
            f"yönlendirmek vergi ve işlem maliyeti açısından genelde daha ucuzdur."
        )
    if firsat:
        for f in firsat:
            ek(f"- {f}")
    else:
        ek("Kural tabanlı motor bu profilde otomatik fırsat işareti üretmedi. "
           "Varlık bazlı öneriler ayrı analiz gerektirir — bu bölüm piyasa tahmini yapmaz.")
    ek("")
    ek("> Bu bölüm yalnızca **profil verisinden türetilebilen** fırsatları listeler. "
       "Belirli bir hisse/kripto önerisi güncel piyasa verisi ister ve bu script onu "
       "üretmez — uydurmaktansa boş bırakır.\n")

    # 7 --------------------------------------------------------------------
    ek("## 7. Kaçınılması Gereken Riskler\n")
    if s["uyarilar"]:
        ek("| Seviye | Bulgu | Gerekçe |")
        ek("|---|---|---|")
        for u in s["uyarilar"]:
            simge = {"yuksek": "🔴", "orta": "🟡", "dusuk": "🔵"}.get(u["seviye"], "⚪")
            ek(f"| {simge} {u['seviye']} | {u['baslik']} | {u['detay']} |")
    else:
        ek("Tanımlı eşiklerin hiçbiri aşılmadı.")
    ek("")

    # 8 --------------------------------------------------------------------
    ek("## 8. Önümüzdeki 30 Gün Planı\n")
    plan30 = []
    yuksek = [u for u in s["uyarilar"] if u["seviye"] == "yuksek"]
    for u in yuksek[:3]:
        plan30.append(f"{u['baslik']} — {u['detay']}")
    if s["nakit_akisi"] and s["nakit_akisi"] > 0:
        plan30.append(
            f"{fmt(s['nakit_akisi'], b)} nakit fazlasını gelir gelmez ayır (maaş günü "
            f"otomatik talimat). Ay sonunda kalanı biriktirmek istatistiksel olarak "
            f"çalışmaz — önce öde kuralı."
        )
    if s["kisilabilir_gider"] > 0:
        plan30.append(
            f"Kısılabilir {fmt(s['kisilabilir_gider'], b)}/ay içinden en büyük 3 kalemi "
            f"gözden geçir; %30 kısılırsa aylık {fmt(s['kisilabilir_gider'] * 0.3, b)} serbest kalır."
        )
    plan30.append("Tüm harcamaları 30 gün kategorili kaydet — değişken gider tahminleri "
                  "genellikle gerçeğin altında kalır, ölçmeden kısılamaz.")
    for i, x in enumerate(plan30, 1):
        ek(f"{i}. {x}")
    ek("")

    # 9 --------------------------------------------------------------------
    ek("## 9. Önümüzdeki 1 Yıl Planı\n")
    if s.get("projeksiyon"):
        katki = s["nakit_akisi"] if s["nakit_akisi"] and s["nakit_akisi"] > 0 else 0
        ek(f"Varsayım: başlangıç {fmt(s['portfoy_buyuklugu'], b)}, aylık katkı "
           f"{fmt(katki, b)}, yıllık nominal getiri {yuzde(s['portfoy_getiri'])}"
           + (f", enflasyon {yuzde(s['enflasyon'])}" if s["enflasyon"] is not None else "") + "\n")
        ek("| Yıl | Yatırılan | Nominal değer | Bugünkü alım gücü | Nominal kazanç |")
        ek("|---:|---:|---:|---:|---:|")
        for pr in s["projeksiyon"]:
            ek(f"| {pr['yil']} | {fmt(pr['yatirilan'], b)} | {fmt(pr['nominal'], b)} | "
               f"{fmt(pr.get('reel'), b)} | {fmt(pr['nominal'] - pr['yatirilan'], b)} |")
        ek("")
        ek("> \"Bugünkü alım gücü\" sütunu enflasyondan arındırılmıştır ve asıl bakılması "
           "gereken sütundur. Nominal büyüme, alım gücü artmadan da mümkündür.\n")
        ek("> Uzun vadeli satırlar (10-20 yıl) **tek bir sabit getiri varsayımının** "
           "uzatılmasıdır. Getiri, enflasyon ve katkı bu kadar uzun süre sabit kalmaz; "
           "bu satırlar tahmin değil, \"bugünkü tempo devam ederse\" ölçeğidir. Karar "
           "verirken 1 ve 5 yıllık satırlara bak.\n")
        ek("Formül: FV = P·(1+i)^n + PMT·((1+i)^n − 1)/i,  i = (1+yıllık)^(1/12) − 1\n")
    else:
        ek("EKSİK VERİ — portföy ve nakit akışı girilmeden projeksiyon yapılamaz.\n")

    hedef = (p.ham.get("profil") or {}).get("yatirim_hedefi")
    hedef_tarih = (p.ham.get("profil") or {}).get("hedef_tarihi")
    if hedef:
        ek(f"**Hedef:** {hedef}" + (f" · Tarih: {hedef_tarih}" if hedef_tarih else "") + "\n")

    # 10 -------------------------------------------------------------------
    ek("## 10. Atılacak Öncelikli 5 Adım\n")
    adimlar: list[str] = []
    if s["borclar"]:
        pahali = [bd for bd in s["borclar"] if bd["faiz"] > s["esik"].get("kart_faiz_uyari", 0.30)]
        if pahali:
            adimlar.append(
                f"`{pahali[0]['ad']}` borcunu kapat ({yuzde(pahali[0]['faiz'])} faiz, "
                f"{fmt(pahali[0]['anapara'], b)}). Bundan yüksek garantili getiri yok."
            )
    if s["acil_fon_ay"] is not None and s["acil_fon_ay"] < s["esik"].get("acil_fon_ay_min", 6):
        acik = s["esik"].get("acil_fon_ay_min", 6) * s["zorunlu_toplam"] - s["acil_fon"]
        adimlar.append(f"Acil fonu {fmt(acik, b)} artırarak "
                       f"{s['esik'].get('acil_fon_ay_min', 6)} aya tamamla (likit, vadesiz erişilebilir).")
    if s["tasarruf_orani"] is not None and s["tasarruf_orani"] < s["esik"].get("tasarruf_orani_min", 0.20):
        gerek = s["esik"].get("tasarruf_orani_min", 0.20) * s["aylik_net_gelir"] - s["nakit_akisi"]
        adimlar.append(f"Tasarruf oranını {yuzde(s['esik'].get('tasarruf_orani_min', 0.20))} "
                       f"seviyesine çıkar: aylık {fmt(gerek, b)} ek kısıntı ya da gelir gerekiyor.")
    if s["en_buyuk_sinif"] and s["en_buyuk_sinif"][1] > s["esik"].get("tek_varlik_max_pay", 0.40):
        adimlar.append(f"`{s['en_buyuk_sinif'][0]}` yoğunlaşmasını yeni katkılarla seyrelt.")
    adimlar.append("Harcamaları 30 gün ölç, sonra `profil.yaml`'ı gerçek verilerle güncelle — "
                   "bu rapordaki her sayının kalitesi girdinin kalitesi kadardır.")
    adimlar.append("Varsayımları (enflasyon, faiz, beklenen getiri) 3 ayda bir yeniden doğrula.")
    for i, a in enumerate(adimlar[:5], 1):
        ek(f"{i}. {a}")
    ek("")

    ek("---\n")
    ek("**Sorumluluk sınırı:** Bu rapor, girilen verilerden ve `profil.yaml` içindeki "
       "varsayımlardan üretilmiş bir hesaplamadır. Beklenen getiri ve oynaklık değerleri "
       "girdi parametresidir, piyasa öngörüsü değildir. Hiçbir sonuç garantili kazanç "
       "anlamına gelmez. Vergi ve hukuki konularda nihai kaynak yetkili muhasebeci/müşavirdir.")
    return "\n".join(o)


# ---------------------------------------------------------------------------

def eksik_listesi(p: Profil) -> list[str]:
    """Rapor için gereken ama girilmemiş alanlar."""
    gerekli = [
        ("profil.yas", "yaş"),
        ("profil.ulke", "ülke"),
        ("profil.para_birimi", "para birimi"),
        ("profil.risk_seviyesi", "risk seviyesi (1-10)"),
        ("profil.yatirim_hedefi", "yatırım hedefi"),
        ("profil.aylik_tasarruf_hedefi", "aylık tasarruf hedefi"),
        ("gelir", "gelir kalemleri"),
        ("giderler.sabit", "sabit giderler"),
        ("giderler.degisken", "değişken giderler"),
        ("varliklar", "varlıklar"),
        ("acil_durum_fonu.tutar", "acil durum fonu"),
        ("varsayimlar.enflasyon_yillik", "enflasyon varsayımı"),
        ("varsayimlar.mevduat_faizi_yillik", "mevduat faizi varsayımı"),
    ]
    p.eksikler = []
    for yol, etiket in gerekli:
        p.al(yol, zorunlu=True, etiket=etiket)
    return p.eksikler


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--print", dest="sadece_yaz", action="store_true",
                    help="dosyaya yazma, sadece ekrana bas")
    ap.add_argument("--eksik", action="store_true", help="eksik veri listesini göster")
    ap.add_argument("--profil", type=Path, default=PROFIL, help="profil dosyası yolu")
    a = ap.parse_args()

    p = yukle(a.profil)

    if a.eksik:
        eksik = eksik_listesi(p)
        if not eksik:
            print("Tüm zorunlu alanlar dolu.")
            return 0
        print(f"{len(eksik)} alan eksik:\n")
        for x in eksik:
            print(f"  - {x}")
        return 1

    try:
        s = hesapla(p)
    except VeriHatasi as exc:
        print(f"VERİ HATASI: {exc}", file=sys.stderr)
        return 2

    s["eksikler"] = eksik_listesi(p)
    try:
        s["girdi_yolu"] = str(a.profil.resolve().relative_to(ROOT.parent))
    except ValueError:
        s["girdi_yolu"] = str(a.profil)
    metin = rapor_uret(p, s)

    if not a.sadece_yaz:
        RAPOR.parent.mkdir(parents=True, exist_ok=True)
        RAPOR.write_text(metin + "\n", encoding="utf-8")
        print(f"Rapor yazıldı: {RAPOR.relative_to(ROOT.parent)}\n", file=sys.stderr)
    print(metin)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
