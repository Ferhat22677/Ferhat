#!/usr/bin/env python3
"""Ürün fikirlerini puanlar ve satılır mı söyler.

docs/03-urun-secimi.md içindeki tablo bu script tarafından yazılır; elle
düzenlenmez. Böylece her sayı ham girdiden yeniden hesaplanabilir.

Kullanım:
    python3 eticaret/scripts/urun-puanla.py            # tabloyu dokümana yaz
    python3 eticaret/scripts/urun-puanla.py --print    # sadece ekrana bas
    python3 eticaret/scripts/urun-puanla.py --check    # doküman güncel mi doğrula

Kendi ürün fikrini eklemek için data/urun-kriterleri.yaml içindeki
`urunler` listesine yeni bir madde yaz ve scripti çalıştır.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML gerekli:  pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "urun-kriterleri.yaml"
DOC = ROOT / "docs" / "03-urun-secimi.md"

START = "<!-- URUN_TABLO:START -->"
END = "<!-- URUN_TABLO:END -->"

# Elle verilen 1-10 puanlar. kar_marji bunlarda YOK; o fiyattan hesaplanır.
PUAN_ALANLARI = ("gorsellik", "problem_cozme", "kargo_kolayligi", "iade_riski", "rekabet")
ZORUNLU = ("id", "ad", "kategori", "alis_usd", "satis_usd", *PUAN_ALANLARI)


class DogrulamaHatasi(Exception):
    """urun-kriterleri.yaml şemaya uymuyor."""


def yukle() -> dict:
    with DATA.open(encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def dogrula(doc: dict) -> None:
    """Ham girdileri doğrula. Sessiz veri hatası, yanlış ürün seçimi demektir."""
    hatalar: list[str] = []

    agirliklar = doc.get("weights") or {}
    toplam = sum(agirliklar.values())
    if abs(toplam - 1.0) > 1e-9:
        hatalar.append(f"weights toplamı 1.0 olmalı, {toplam:.4f} bulundu")

    urunler = doc.get("urunler") or []
    if not urunler:
        hatalar.append("urunler listesi boş")

    gorulen: set[str] = set()
    for i, u in enumerate(urunler):
        etiket = u.get("id", f"#{i}")

        for anahtar in ZORUNLU:
            if anahtar not in u:
                hatalar.append(f"{etiket}: '{anahtar}' alanı eksik")

        if u.get("id") in gorulen:
            hatalar.append(f"{etiket}: id tekrar ediyor")
        gorulen.add(u.get("id"))

        for anahtar in PUAN_ALANLARI:
            v = u.get(anahtar)
            if v is not None and not (isinstance(v, int) and 1 <= v <= 10):
                hatalar.append(f"{etiket}: {anahtar} 1-10 arası tam sayı olmalı, {v!r} bulundu")

        alis, satis = u.get("alis_usd"), u.get("satis_usd")
        if alis is not None and alis <= 0:
            hatalar.append(f"{etiket}: alis_usd pozitif olmalı")
        if None not in (alis, satis) and satis <= alis:
            hatalar.append(f"{etiket}: satis_usd, alis_usd'den büyük olmalı")

    if hatalar:
        raise DogrulamaHatasi("\n".join(f"  - {e}" for e in hatalar))


def zenginlestir(doc: dict) -> list[dict]:
    """Kâr marjını fiyattan türet, puanla, sırala."""
    meta = doc["meta"]
    agirliklar = doc["weights"]
    min_kat = meta["min_kat"]

    satirlar = []
    for u in doc["urunler"]:
        kat = u["satis_usd"] / u["alis_usd"]

        # Kâr marjı puanı fiyattan türetilir, elle verilmez. Sebep: insan
        # kendi ürün fikrine iyimser puan verir; kat sayısı yalan söylemez.
        # min_kat (3x) = 5 puan, 6x ve üstü = 10 puan, 1x = 1 puan.
        if kat >= min_kat:
            kar_puan = min(10.0, 5.0 + 5.0 * (kat - min_kat) / min_kat)
        else:
            kar_puan = max(1.0, 1.0 + 4.0 * (kat - 1.0) / (min_kat - 1.0))

        boyutlar = {
            "gorsellik": float(u["gorsellik"]),
            "problem_cozme": float(u["problem_cozme"]),
            "kar_marji": kar_puan,
            "kargo_kolayligi": float(u["kargo_kolayligi"]),
            "iade_riski": float(u["iade_riski"]),
            "rekabet": float(u["rekabet"]),
        }
        skor = sum(agirliklar[k] * v for k, v in boyutlar.items())

        tatli_nokta = meta["tatli_nokta_min"] <= u["satis_usd"] <= meta["tatli_nokta_max"]

        satirlar.append({**u, "kat": kat, "kar_puan": kar_puan,
                         "skor": skor, "tatli_nokta": tatli_nokta})

    satirlar.sort(key=lambda r: r["skor"], reverse=True)
    return satirlar


def karar(satir: dict, min_kat: float) -> str:
    """Puanı tek kelimelik karara çevir. Okuyan kişi yorum yapmak zorunda kalmasın."""
    if satir["kat"] < min_kat:
        return "❌ Satma"
    if satir["skor"] >= 7.5:
        return "✅ Test et"
    if satir["skor"] >= 6.0:
        return "🟡 Belki"
    return "❌ Satma"


def olustur(doc: dict, satirlar: list[dict]) -> str:
    meta = doc["meta"]
    w = doc["weights"]
    min_kat = meta["min_kat"]

    cikti: list[str] = []

    cikti.append("### Ürün fikirleri, puan sırasına göre")
    cikti.append("")
    cikti.append(
        "| # | Ürün | Kategori | Alış | Satış | Kat | Skor | Karar |"
    )
    cikti.append("|---|------|----------|------|-------|-----|------|-------|")
    for i, r in enumerate(satirlar, 1):
        yildiz = " ⭐" if r["tatli_nokta"] else ""
        cikti.append(
            f"| {i} | **{r['ad']}** | {r['kategori']} | ${r['alis_usd']:.2f} "
            f"| ${r['satis_usd']:.2f}{yildiz} | {r['kat']:.1f}x | **{r['skor']:.2f}** "
            f"| {karar(r, min_kat)} |"
        )
    cikti.append("")
    cikti.append(
        f"> ⭐ = satış fiyatı tatlı noktada (${meta['tatli_nokta_min']}-"
        f"{meta['tatli_nokta_max']}) — en yüksek dönüşümün alındığı aralık."
    )
    cikti.append(
        f"> **Kat** = satış ÷ alış. {min_kat:.0f}x altı otomatik elenir: "
        "reklam masrafı kârı yer."
    )
    cikti.append("")

    cikti.append("### Puanların detayı")
    cikti.append("")
    cikti.append(
        "| # | Ürün | Görsellik | Problem çözme | Kâr marjı | Kargo | İade riski | Rekabet |"
    )
    cikti.append(
        "|---|------|-----------|---------------|-----------|-------|------------|---------|"
    )
    for i, r in enumerate(satirlar, 1):
        cikti.append(
            f"| {i} | {r['ad']} | {r['gorsellik']}/10 | {r['problem_cozme']}/10 "
            f"| {r['kar_puan']:.1f}/10 | {r['kargo_kolayligi']}/10 "
            f"| {r['iade_riski']}/10 | {r['rekabet']}/10 |"
        )
    cikti.append("")
    cikti.append(
        "> Tüm sütunlarda **yüksek iyidir**. *İade riski* 10 = iade gelmez, "
        "1 = iade yağar. *Rekabet* 10 = rakip yok, 1 = pazar doymuş."
    )
    cikti.append(
        "> **Kâr marjı puanı elle verilmez**, alış/satış fiyatından hesaplanır — "
        "insan kendi fikrine iyimser puan verir, kat sayısı yalan söylemez."
    )
    cikti.append("")

    cikti.append("### Puanın ağırlıkları")
    cikti.append("")
    cikti.append("| Boyut | Ağırlık | Neden bu ağırlık |")
    cikti.append("|-------|---------|------------------|")
    gerekce = {
        "gorsellik": "reklamın tamamı video; gösterilemeyen ürün satılamaz",
        "problem_cozme": "derde çözüm olmayan ürün bir kez satılır, tekrar satılmaz",
        "kar_marji": "3 kat yoksa reklam masrafı kârı yer",
        "kargo_kolayligi": "ağır/kırılgan ürün kargo ve hasar iadesiyle kârı bitirir",
        "iade_riski": "beden ve renk sorunu olan ürün para kaybettirir",
        "rekabet": "doymuş pazarda reklam maliyeti yeni satıcıyı ezer",
    }
    for k, v in sorted(w.items(), key=lambda kv: kv[1], reverse=True):
        cikti.append(f"| {k} | {v:.2f} | {gerekce.get(k, '')} |")
    cikti.append("")
    cikti.append(
        "Ağırlıklar `eticaret/data/urun-kriterleri.yaml` içinde. Önceliğin "
        "değişirse oradan düzenleyip `python3 eticaret/scripts/urun-puanla.py` "
        "çalıştır — tablo kendini günceller."
    )

    return "\n".join(cikti)


def yerlestir(metin: str, tablo: str) -> str:
    if START not in metin or END not in metin:
        raise DogrulamaHatasi(f"{DOC.name} içinde {START} / {END} işaretleri bulunamadı")
    bas = metin.split(START)[0]
    son = metin.split(END)[1]
    return f"{bas}{START}\n\n{tablo}\n\n{END}{son}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--check", action="store_true", help="doküman güncel mi doğrula")
    g.add_argument("--print", dest="goster", action="store_true", help="sadece ekrana bas")
    args = ap.parse_args()

    doc = yukle()
    try:
        dogrula(doc)
    except DogrulamaHatasi as e:
        print(f"HATA — {DATA.name} doğrulamadan geçmedi:\n{e}", file=sys.stderr)
        return 1

    satirlar = zenginlestir(doc)
    tablo = olustur(doc, satirlar)

    if args.goster:
        print(tablo)
        return 0

    mevcut = DOC.read_text(encoding="utf-8") if DOC.exists() else ""

    if args.check:
        if not mevcut:
            print(f"HATA — {DOC.name} yok.", file=sys.stderr)
            return 1
        try:
            beklenen = yerlestir(mevcut, tablo)
        except DogrulamaHatasi as e:
            print(f"HATA — {e}", file=sys.stderr)
            return 1
        if beklenen != mevcut:
            print(
                f"HATA — {DOC.name} içindeki tablo urun-kriterleri.yaml ile uyuşmuyor.\n"
                "Düzeltmek için: python3 eticaret/scripts/urun-puanla.py",
                file=sys.stderr,
            )
            return 1
        print(f"OK — {DOC.name} tablosu {DATA.name} ile birebir uyumlu "
              f"({len(satirlar)} ürün, ağırlık toplamı 1.00).")
        return 0

    try:
        DOC.write_text(yerlestir(mevcut, tablo), encoding="utf-8")
    except DogrulamaHatasi as e:
        print(f"HATA — {e}", file=sys.stderr)
        return 1
    print(f"{DOC.relative_to(ROOT.parent)} güncellendi ({len(satirlar)} ürün).")
    kazanan = satirlar[0]
    print(f"En yüksek puan: {kazanan['ad']} (skor {kazanan['skor']:.2f})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
