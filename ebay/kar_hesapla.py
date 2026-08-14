#!/usr/bin/env python3
"""eBay satışında net kârı hesaplar ve AL/GEÇ kararı verir.

Sahada barkodu okuttun, Terapeak'te "Sold" fiyatını gördün — bu script o
sayıları alıp cebine kaç dolar kaldığını söyler.

Kullanım:
    python3 ebay/kar_hesapla.py --alis 150 --satis 34.99 --kargo 10 --kur 42
    python3 ebay/kar_hesapla.py --alis 12 --alis-birim usd --satis 39 --kargo 11
    python3 ebay/kar_hesapla.py --satis 34.99 --kargo 10 --basabas   # kaça almalıyım?

Varsayılan komisyonlar (Ağustos 2026): FVF %13,6 + %3 kur çevrim +
sipariş başı $0,30/$0,40. Kategorin farklıysa --fvf ile geç.
"""

from __future__ import annotations

import argparse
import sys

# --- Ağustos 2026 eBay komisyonları -----------------------------------------
FVF_VARSAYILAN = 13.6       # %  — çoğu kategori (aralık: 12,7-15,3)
KUR_UCRETI = 3.0            # %  — uluslararası satışta döviz çevrim ücreti
SABIT_UCRET_DUSUK = 0.30    # $  — sipariş toplamı $10 ve altı
SABIT_UCRET_YUKSEK = 0.40   # $  — sipariş toplamı $10 üstü
SABIT_UCRET_ESIGI = 10.00   # $

# --- Karar eşikleri (ebay/README.md §3 "Kırmızı çizgiler") ------------------
ESIK_ROI = 60.0             # %
ESIK_NET = 8.00             # $


def sabit_ucret(siparis_toplami: float) -> float:
    """eBay'in sipariş başına aldığı sabit ücret."""
    return SABIT_UCRET_DUSUK if siparis_toplami <= SABIT_UCRET_ESIGI else SABIT_UCRET_YUKSEK


def hesapla(alis_usd: float, satis: float, alici_kargo: float,
            kargo_maliyeti: float, fvf: float) -> dict:
    """Tek bir satışın net kârını çıkarır. Tüm tutarlar USD."""
    tahsilat = satis + alici_kargo          # alıcının ödediği toplam
    oran = (fvf + KUR_UCRETI) / 100

    komisyon = tahsilat * fvf / 100
    kur = tahsilat * KUR_UCRETI / 100
    sabit = sabit_ucret(tahsilat)

    net = tahsilat - komisyon - kur - sabit - kargo_maliyeti - alis_usd
    yatirim = alis_usd + kargo_maliyeti

    # net = 0 olduğu satış fiyatı
    basabas = (sabit + kargo_maliyeti + alis_usd) / (1 - oran) - alici_kargo
    # net = 0 olduğu alış fiyatı (bu satış fiyatında en fazla kaça alınmalı)
    max_alis = tahsilat * (1 - oran) - sabit - kargo_maliyeti

    return {
        "tahsilat": tahsilat,
        "komisyon": komisyon,
        "kur": kur,
        "sabit": sabit,
        "kargo": kargo_maliyeti,
        "alis": alis_usd,
        "net": net,
        "roi": (net / yatirim * 100) if yatirim > 0 else 0.0,
        "marj": (net / tahsilat * 100) if tahsilat > 0 else 0.0,
        "basabas": basabas,
        "max_alis": max_alis,
    }


def karar(net: float, roi: float) -> tuple[str, str]:
    """AL / SINIRDA / GEÇ."""
    if net >= ESIK_NET and roi >= ESIK_ROI:
        return "AL", "Eşiklerin üstünde — bu ürünü al."
    if net >= ESIK_NET / 2 and roi >= ESIK_ROI / 2:
        return "SINIRDA", "Kâr var ama ince. Sadece hızlı satıldığını biliyorsan al."
    return "GEÇ", "İade veya gecikme bu işi zarara çevirir. Bırak."


def yazdir(s: dict, kur_orani: float | None) -> None:
    g = lambda x: f"{x:>9.2f}"

    print()
    print("  KALEM                        USD")
    print("  " + "-" * 34)
    print(f"  Alıcıdan tahsilat        {g(s['tahsilat'])}")
    print(f"  eBay komisyonu           {g(-s['komisyon'])}")
    print(f"  Kur çevrim ücreti (%3)   {g(-s['kur'])}")
    print(f"  Sipariş sabit ücreti     {g(-s['sabit'])}")
    print(f"  Kargo maliyeti           {g(-s['kargo'])}")
    print(f"  Ürün alış maliyeti       {g(-s['alis'])}")
    print("  " + "-" * 34)
    print(f"  NET KÂR                  {g(s['net'])}", end="")
    if kur_orani:
        print(f"   ({s['net'] * kur_orani:,.0f} TL)")
    else:
        print()
    print()
    print(f"  ROI  (yatırıma göre) : %{s['roi']:.1f}   (eşik: %{ESIK_ROI:.0f})")
    print(f"  Marj (ciroya göre)   : %{s['marj']:.1f}")
    print(f"  Başabaş satış fiyatı : ${s['basabas']:.2f}")
    print(f"  Bu fiyatta max alış  : ${s['max_alis']:.2f}", end="")
    if kur_orani:
        print(f"  ({s['max_alis'] * kur_orani:,.0f} TL)")
    else:
        print()

    etiket, aciklama = karar(s["net"], s["roi"])
    print()
    print(f"  >>> {etiket} — {aciklama}")
    print()


def main() -> int:
    p = argparse.ArgumentParser(
        description="eBay net kâr hesaplayıcı (Türkiye'den satış)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Eşikler ve gerekçeleri: ebay/README.md",
    )
    p.add_argument("--alis", type=float, default=0.0,
                   help="ürünün sana maliyeti (varsayılan birim: TL)")
    p.add_argument("--alis-birim", choices=["tl", "usd"], default="tl",
                   help="--alis hangi para biriminde (varsayılan: tl)")
    p.add_argument("--satis", type=float, required=True,
                   help="eBay'de gerçekleşen SOLD fiyatı, USD")
    p.add_argument("--alici-kargo", type=float, default=0.0,
                   help="alıcının ayrıca ödediği kargo, USD (komisyona dahildir)")
    p.add_argument("--kargo", type=float, required=True,
                   help="senin ödediğin gerçek kargo maliyeti, USD")
    p.add_argument("--kur", type=float, default=None,
                   help="USD/TRY kuru — TL alış fiyatı verdiysen gerekli")
    p.add_argument("--fvf", type=float, default=FVF_VARSAYILAN,
                   help=f"kategori komisyonu %%, varsayılan {FVF_VARSAYILAN}")
    p.add_argument("--basabas", action="store_true",
                   help="sadece 'bu ürüne en fazla kaç para veririm' sorusunu yanıtla")
    a = p.parse_args()

    if a.alis_birim == "tl" and a.alis > 0 and a.kur is None:
        return p.error("TL alış fiyatı verdin ama kuru vermedin. Örn: --kur 42")

    alis_usd = a.alis / a.kur if (a.alis_birim == "tl" and a.kur) else a.alis
    kur_orani = a.kur if a.alis_birim == "tl" else None

    s = hesapla(alis_usd, a.satis, a.alici_kargo, a.kargo, a.fvf)

    if a.basabas:
        # ROI eşiğini de sağlayan alış fiyatı, sadece başabaş olan değil
        hedefli = s["max_alis"] - ESIK_NET
        print(f"\n  Satış ${a.satis:.2f} · kargo ${a.kargo:.2f} için:")
        print(f"    başabaş alış  : ${s['max_alis']:.2f}"
              + (f"  ({s['max_alis'] * kur_orani:,.0f} TL)" if kur_orani else ""))
        print(f"    hedefli alış  : ${max(hedefli, 0):.2f}"
              + (f"  ({max(hedefli, 0) * kur_orani:,.0f} TL)" if kur_orani else "")
              + f"   (≥${ESIK_NET:.0f} net kâr için)\n")
        return 0

    yazdir(s, kur_orani)
    return 0


if __name__ == "__main__":
    sys.exit(main())
