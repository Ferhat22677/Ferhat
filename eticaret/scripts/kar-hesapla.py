#!/usr/bin/env python3
"""Bir üründen gerçekten kâr eder misin, onu söyler.

Dropshipping'de en sık yapılan hata: "8 dolara alıp 29 dolara satıyorum,
21 dolar kâr" demek. Değil. Reklam, komisyon ve iade düşüldükten sonra
geriye ne kaldığını bu script hesaplar.

Kullanım:
    python3 eticaret/scripts/kar-hesapla.py --alis 8 --satis 29 --reklam 12

    # Aylık sabit giderini de kat, başa baş noktasını gör:
    python3 eticaret/scripts/kar-hesapla.py --alis 8 --satis 29 --reklam 12 \
        --sabit-usd 40 --sabit-tl 11500 --kur 42

    # Reklam maliyetini bilmiyorsan, kâr etmek için en fazla ne kadar
    # harcayabileceğini sorar:
    python3 eticaret/scripts/kar-hesapla.py --alis 8 --satis 29
"""

from __future__ import annotations

import argparse
import sys

# Varsayılanlar data/maliyet.yaml'daki araştırmayla aynı.
SHOPIFY_UCRET = 2.0   # % — Shopify Payments Türkiye'de yok, bu ücret HER ZAMAN var
POS_KOMISYON = 1.79   # % — PayTR ertesi gün ödeme
IADE_ORANI = 5.0      # % — dropshipping için ihtiyatlı varsayım


def para(v: float, birim: str = "$") -> str:
    return f"{birim}{v:,.2f}"


def main() -> int:
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    ap.add_argument("--alis", type=float, required=True,
                    help="Tedarikçiye ödediğin, kargo dahil (USD)")
    ap.add_argument("--satis", type=float, required=True,
                    help="Müşteriden aldığın, kargo dahil (USD)")
    ap.add_argument("--reklam", type=float, default=None,
                    help="Bir satış için harcadığın reklam parası (USD). "
                         "Vermezsen üst sınırı hesaplar.")
    ap.add_argument("--shopify-ucret", type=float, default=SHOPIFY_UCRET,
                    help=f"Shopify işlem ücreti %% (varsayılan {SHOPIFY_UCRET})")
    ap.add_argument("--pos", type=float, default=POS_KOMISYON,
                    help=f"Sanal POS komisyonu %% (varsayılan {POS_KOMISYON})")
    ap.add_argument("--iade", type=float, default=IADE_ORANI,
                    help=f"Beklenen iade oranı %% (varsayılan {IADE_ORANI})")
    ap.add_argument("--sabit-usd", type=float, default=0.0,
                    help="Aylık sabit gider, dolar (Shopify + AutoDS + domain)")
    ap.add_argument("--sabit-tl", type=float, default=0.0,
                    help="Aylık sabit gider, TL (Bağ-Kur + mali müşavir)")
    ap.add_argument("--kur", type=float, default=None,
                    help="1 USD kaç TL — --sabit-tl verdiysen gerekli")
    args = ap.parse_args()

    if args.alis <= 0 or args.satis <= 0:
        print("HATA — alış ve satış pozitif olmalı.", file=sys.stderr)
        return 1
    if args.sabit_tl and not args.kur:
        print("HATA — --sabit-tl verdiysen --kur da vermelisin.", file=sys.stderr)
        return 1

    satis, alis = args.satis, args.alis

    # Kesintiler satış fiyatı üzerinden. İade, iade edilen siparişte ürün
    # maliyetinin de battığı varsayımıyla ortalamaya yayılır.
    shopify = satis * args.shopify_ucret / 100
    pos = satis * args.pos / 100
    iade = (satis + alis) * args.iade / 100

    sabit_giderler = shopify + pos + iade
    brut = satis - alis - sabit_giderler

    print()
    print("=" * 58)
    print("  BİR SİPARİŞTE NE OLUYOR")
    print("=" * 58)
    print(f"  Müşteriden gelen              {para(satis):>12}")
    print(f"  Tedarikçiye giden            -{para(alis):>12}")
    print(f"  Shopify ücreti (%{args.shopify_ucret})         -{para(shopify):>12}")
    print(f"  POS komisyonu (%{args.pos})         -{para(pos):>12}")
    print(f"  İade payı (%{args.iade})             -{para(iade):>12}")
    print("  " + "-" * 44)
    print(f"  REKLAMDAN ÖNCE KALAN          {para(brut):>12}")
    print()

    if brut <= 0:
        print("  ❌ Bu ürün daha reklam vermeden zarar ediyor.")
        print("     Alış fiyatını düşür ya da satış fiyatını yükselt.")
        print()
        return 1

    if args.reklam is None:
        print(f"  ➜ Reklam bütçen bunun ALTINDA kalmalı:  {para(brut)}")
        print(f"    Yani 1 satış için en fazla {para(brut)} reklam harcayabilirsin.")
        print(f"    Gerçekte hedefin bunun yarısı olmalı: {para(brut / 2)}")
        print()
        print("  💡 Reklam maliyetini öğrenince --reklam ile tekrar çalıştır.")
        print()
        return 0

    net = brut - args.reklam
    marj = net / satis * 100
    roas = satis / args.reklam if args.reklam > 0 else float("inf")

    print(f"  Reklam (1 satış başına)      -{para(args.reklam):>12}")
    print("  " + "=" * 44)
    print(f"  CEBİNE KALAN                  {para(net):>12}")
    print()
    print(f"  Kâr marjı:  %{marj:.1f}")
    print(f"  ROAS:       {roas:.2f}x   (reklama verdiğin 1 doların getirdiği)")
    print()

    if net <= 0:
        print("  ❌ ZARAR. Her satışta para kaybediyorsun.")
        print("     Reklam maliyetini düşür ya da bu üründen vazgeç.")
    elif marj < 15:
        print("  🟡 İNCE BUZ. Kâr var ama çok az — tek bir aksilik zarara çevirir.")
        print("     Hedef: %20 üstü marj.")
    else:
        print("  ✅ SAĞLIKLI. Bu ürün ölçeklenebilir.")
    print()

    # Sabit giderler verildiyse başa baş noktası.
    aylik_sabit_usd = args.sabit_usd + (args.sabit_tl / args.kur if args.kur else 0.0)
    if aylik_sabit_usd > 0 and net > 0:
        gereken = aylik_sabit_usd / net
        print("=" * 58)
        print("  BAŞA BAŞ NOKTASI")
        print("=" * 58)
        print(f"  Aylık sabit giderin:          {para(aylik_sabit_usd):>12}")
        if args.sabit_tl:
            print(f"    (içinde {para(args.sabit_tl, '₺')} TL gider, kur {args.kur})")
        print(f"  Sipariş başına net kâr:       {para(net):>12}")
        print()
        print(f"  ➜ AYDA {gereken:.0f} SİPARİŞ satarsan başa baş gelirsin.")
        print(f"    Günde yaklaşık {gereken / 30:.1f} sipariş.")
        print()
        if gereken / 30 > 5:
            print("  ⚠️  Günde 5'ten fazla sipariş, yeni başlayan için zor bir hedef.")
            print("     Sabit giderini düşürmenin yolunu ara.")
            print()

    return 0


if __name__ == "__main__":
    sys.exit(main())
