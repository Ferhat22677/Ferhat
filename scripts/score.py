#!/usr/bin/env python3
"""Niş sıralamasını data/niches.yaml'dan üretir.

docs/03-nis-analizi.md içindeki tablolar bu script tarafından yazılır; elle
düzenlenmez. Böylece her sayı ham girdiden yeniden hesaplanabilir ve
denetlenebilir olur.

Kullanım:
    python3 scripts/score.py            # tabloları dokümana yaz
    python3 scripts/score.py --print    # sadece ekrana bas
    python3 scripts/score.py --check    # doküman güncel mi doğrula (CI/doğrulama)

Ağırlıkları değiştirmek için data/niches.yaml içindeki `weights` bloğunu
düzenleyip scripti yeniden çalıştırmak yeterli.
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
DATA = ROOT / "data" / "niches.yaml"
DOC = ROOT / "docs" / "03-nis-analizi.md"

START = "<!-- SCORE_TABLE:START -->"
END = "<!-- SCORE_TABLE:END -->"

SCORE_FIELDS = ("difficulty", "competition", "virality", "budget_fit", "policy_resilience")
COUNT_FIELDS = ("avg_views_m6", "avg_views_m18", "videos_per_month")
REQUIRED = ("id", "name", "name_tr", "cpm_usd", *SCORE_FIELDS, *COUNT_FIELDS)


class ValidationError(Exception):
    """niches.yaml şemaya uymuyor."""


def load() -> dict:
    with DATA.open(encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def validate(doc: dict) -> None:
    """Ham girdileri doğrula. Sessiz veri hatası, yanlış strateji demektir."""
    errors: list[str] = []

    weights = doc.get("weights") or {}
    total = sum(weights.values())
    if abs(total - 1.0) > 1e-9:
        errors.append(f"weights toplamı 1.0 olmalı, {total:.4f} bulundu")

    niches = doc.get("niches") or []
    if not niches:
        errors.append("niches listesi boş")

    seen: set[str] = set()
    for i, n in enumerate(niches):
        tag = n.get("id", f"#{i}")

        for key in REQUIRED:
            if key not in n:
                errors.append(f"{tag}: '{key}' alanı eksik")

        if n.get("id") in seen:
            errors.append(f"{tag}: id tekrar ediyor")
        seen.add(n.get("id"))

        for key in SCORE_FIELDS:
            v = n.get(key)
            if v is not None and not (isinstance(v, int) and 1 <= v <= 10):
                errors.append(f"{tag}: {key} 1-10 arası tam sayı olmalı, {v!r} bulundu")

        for key in COUNT_FIELDS:
            v = n.get(key)
            if v is not None and not (isinstance(v, int) and v > 0):
                errors.append(f"{tag}: {key} pozitif tam sayı olmalı, {v!r} bulundu")

        cpm = n.get("cpm_usd")
        if cpm is not None:
            if not (isinstance(cpm, list) and len(cpm) == 2):
                errors.append(f"{tag}: cpm_usd [min, max] biçiminde olmalı")
            elif cpm[0] > cpm[1]:
                errors.append(f"{tag}: cpm_usd min > max ({cpm[0]} > {cpm[1]})")

    if errors:
        raise ValidationError("\n".join(f"  - {e}" for e in errors))


def enrich(doc: dict) -> list[dict]:
    """Ham girdilerden türetilmiş metrikleri hesapla ve skora göre sırala."""
    meta = doc["meta"]
    weights = doc["weights"]
    niches = doc["niches"]

    # Önce parayı hesapla, sonra puanla. Kazanç puanını CPM'den türetmek
    # yanıltıcı olurdu: CPM bir girdi, sonuç değil. Yüksek CPM'li ama az
    # izlenen bir niş (ör. sigorta) gerçekte az para kazandırır. Bu yüzden
    # kazanç puanı, olgunlaşmış aylık gelir projeksiyonundan türetilir —
    # CPM, izlenme ve üretim temposunu birlikte içerir.
    staged = []
    for n in niches:
        mid = (n["cpm_usd"][0] + n["cpm_usd"][1]) / 2
        rpm = mid * meta["rpm_factor"]
        vpm = n["videos_per_month"]

        views_early = vpm * n["avg_views_m6"]
        views_mature = vpm * n["avg_views_m18"]

        ad_early = views_early / 1000 * rpm
        ad_mature = views_mature / 1000 * rpm
        total_mature = ad_mature * (1 + meta["non_ad_multiplier_m12_24"])

        staged.append(
            {
                **n,
                "cpm_mid": mid,
                "rpm": rpm,
                "views_early": views_early,
                "views_mature": views_mature,
                "rev_early": ad_early,
                "rev_mature": total_mature,
                "per_day": vpm / 30,
            }
        )

    revs = [s["rev_mature"] for s in staged]
    lo, hi = min(revs), max(revs)
    span = (hi - lo) or 1.0

    rows = []
    for n in staged:
        earning = 1 + 9 * (n["rev_mature"] - lo) / span

        dims = {
            "earning": earning,
            "opportunity": 11 - n["competition"],
            "virality": n["virality"],
            "budget_fit": n["budget_fit"],
            "policy_resilience": n["policy_resilience"],
            "ease": 11 - n["difficulty"],
        }
        score = sum(weights[k] * v for k, v in dims.items())

        rows.append({**n, "earning": earning, "score": score})

    rows.sort(key=lambda r: r["score"], reverse=True)
    return rows


def money(v: float) -> str:
    if v >= 1000:
        return f"${v/1000:.1f}K"
    return f"${v:.0f}"


def count(v: float) -> str:
    if v >= 1_000_000:
        return f"{v/1_000_000:.1f}M"
    if v >= 1000:
        return f"{v/1000:.0f}K"
    return f"{v:.0f}"


def render(doc: dict, rows: list[dict]) -> str:
    meta = doc["meta"]
    w = doc["weights"]

    out: list[str] = []

    out.append("### Sıralama")
    out.append("")
    out.append(
        "| # | Niş | Skor | Zorluk | Rekabet | Kazanç | Viral | Bütçe | Politika |"
    )
    out.append("|---|-----|------|--------|---------|--------|-------|-------|----------|")
    for i, r in enumerate(rows, 1):
        out.append(
            f"| {i} | **{r['name_tr']}** | **{r['score']:.2f}** | {r['difficulty']}/10 "
            f"| {r['competition']}/10 | {r['earning']:.1f}/10 | {r['virality']}/10 "
            f"| {r['budget_fit']}/10 | {r['policy_resilience']}/10 |"
        )

    out.append("")
    out.append(
        "> Zorluk ve Rekabet'te **düşük iyidir**; diğer tüm sütunlarda yüksek iyidir. "
        "Skor bu yön farkını zaten düzeltir."
    )
    out.append("")
    out.append("### İzlenme, üretim temposu ve gelir")
    out.append("")
    out.append(
        "| # | Niş | CPM | RPM | Video/ay | Günlük | Ort. izlenme (ay 6) "
        "| Ort. izlenme (ay 18) | Aylık gelir (ay 6-12) | Aylık gelir (ay 12-24) |"
    )
    out.append(
        "|---|-----|-----|-----|----------|--------|---------------------|"
        "----------------------|----------------------|------------------------|"
    )
    for i, r in enumerate(rows, 1):
        out.append(
            f"| {i} | {r['name_tr']} | ${r['cpm_usd'][0]}-{r['cpm_usd'][1]} "
            f"| ${r['rpm']:.1f} | {r['videos_per_month']} | {r['per_day']:.1f} "
            f"| {count(r['avg_views_m6'])} | {count(r['avg_views_m18'])} "
            f"| {money(r['rev_early'])} | **{money(r['rev_mature'])}** |"
        )

    out.append("")
    out.append("**Gelir sayıları nasıl hesaplandı**")
    out.append("")
    out.append(f"- `RPM = CPM × {meta['rpm_factor']}` — YouTube'un %45 payı ve monetize")
    out.append("  edilmeyen gösterimler düşülmüş muhafazakâr katsayı.")
    out.append("- `Aylık reklam geliri = (video/ay × ortalama izlenme) ÷ 1000 × RPM`")
    out.append(
        f"- Ay 12-24 sütunu ayrıca sponsor + affiliate + dijital ürün gelirini içerir "
        f"(reklam gelirinin **{meta['non_ad_multiplier_m12_24']}** katı kabul edildi)."
    )
    out.append("")
    out.append(
        "> **Ay 6-12 sütunu, monetizasyon eşiği (1.000 abone + 4.000 saat) GEÇİLDİKTEN "
        "sonrasını gösterir.** Eşiğe ulaşana kadar reklam geliri tam olarak **$0**'dır — "
        "tipik olarak ilk 6-12 ay. Bu sayıları takvimdeki 6. aya değil, "
        "monetizasyonun açıldığı aya yaz."
    )
    out.append("")
    out.append("### Skorun ağırlıkları")
    out.append("")
    out.append("| Boyut | Ağırlık | Neden bu ağırlık |")
    out.append("|-------|---------|------------------|")
    reasons = {
        "earning": "ay 12-24 gelir projeksiyonundan türetilir (CPM × izlenme × tempo)",
        "opportunity": "düşük rekabet, yeni kanalın tek gerçek avantajı",
        "virality": "büyüme hızı, ama tek başına gelir getirmez",
        "budget_fit": "$0-50 sert kısıt — karşılanamayan niş plan dışı",
        "policy_resilience": "kanalın hayatta kalma faktörü; sıfırlanırsa diğerleri anlamsız",
        "ease": "günde 15 dk onay modeline sığması gerek",
    }
    for k, v in sorted(w.items(), key=lambda kv: kv[1], reverse=True):
        out.append(f"| {k} | {v:.2f} | {reasons.get(k, '')} |")
    out.append("")
    out.append(
        "Ağırlıklar `data/niches.yaml` içinde. Önceliğin değişirse "
        "(örneğin virallik gelirden önemliyse) oradan düzenleyip "
        "`python3 scripts/score.py` çalıştır — tablolar kendini günceller."
    )

    return "\n".join(out)


def splice(doc_text: str, table: str) -> str:
    if START not in doc_text or END not in doc_text:
        raise ValidationError(
            f"{DOC.name} içinde {START} / {END} işaretleri bulunamadı"
        )
    head = doc_text.split(START)[0]
    tail = doc_text.split(END)[1]
    return f"{head}{START}\n\n{table}\n\n{END}{tail}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--check", action="store_true", help="doküman güncel mi doğrula")
    g.add_argument("--print", dest="show", action="store_true", help="sadece ekrana bas")
    args = ap.parse_args()

    doc = load()
    try:
        validate(doc)
    except ValidationError as e:
        print(f"HATA — {DATA.name} doğrulamadan geçmedi:\n{e}", file=sys.stderr)
        return 1

    rows = enrich(doc)
    table = render(doc, rows)

    if args.show:
        print(table)
        return 0

    current = DOC.read_text(encoding="utf-8") if DOC.exists() else ""

    if args.check:
        if not current:
            print(f"HATA — {DOC.name} yok.", file=sys.stderr)
            return 1
        try:
            expected = splice(current, table)
        except ValidationError as e:
            print(f"HATA — {e}", file=sys.stderr)
            return 1
        if expected != current:
            print(
                f"HATA — {DOC.name} içindeki tablo niches.yaml ile uyuşmuyor.\n"
                "Düzeltmek için: python3 scripts/score.py",
                file=sys.stderr,
            )
            return 1
        print(f"OK — {DOC.name} tablosu {DATA.name} ile birebir uyumlu "
              f"({len(rows)} niş, ağırlık toplamı 1.00).")
        return 0

    try:
        DOC.write_text(splice(current, table), encoding="utf-8")
    except ValidationError as e:
        print(f"HATA — {e}", file=sys.stderr)
        return 1
    print(f"{DOC.relative_to(ROOT)} güncellendi ({len(rows)} niş).")
    print(f"Kazanan: {rows[0]['name_tr']} (skor {rows[0]['score']:.2f})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
