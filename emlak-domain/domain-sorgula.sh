#!/usr/bin/env bash
#
# domain-sorgula.sh — bir marka adını tüm uzantılarda sorgular.
#
#   ./domain-sorgula.sh uzunogluemlak
#   ./domain-sorgula.sh uzunogluemlak --hizli    # sadece .com ve .com.tr
#
# Yöntem, uzantıya göre değişir; çünkü hepsi aynı şekilde sorgulanmıyor:
#
#   .com / .net  → rdap.verisign.com          KESİN. 404 = müsait, 200 = alınmış.
#   diğer gTLD   → rdap.org (bootstrap)       KESİN, ama hız limiti var.
#   .tr / .com.tr→ DNS NS kaydı               SİNYAL — kesin değil, aşağıya bak.
#   subdomain    → HTTP durum kodu            .netlify.app gibi platformlar
#                                             wildcard DNS kullandığı için
#                                             DNS sorgusu hepsini "var" gösterir.
#
# .tr UYARISI: nic.tr / TRABİS herkese açık RDAP yayınlamıyor. Bu script
# yalnızca "DNS'te NS kaydı var mı" diye bakar. Kayıtlı ama henüz DNS'e
# bağlanmamış bir alan adı burada "boşta" görünür. Para ödemeden önce mutlaka
# https://www.trabis.gov.tr/whois adresinden teyit et.
#
# Gereksinim: curl, python3.  Ek kurulum yok.

set -uo pipefail

ISIM="${1:-}"
MOD="${2:-}"

if [[ -z "$ISIM" ]]; then
  echo "Kullanım: $0 <marka-adı> [--hizli]"
  echo "Örnek:    $0 uzunogluemlak"
  exit 1
fi

# Türkçe karakterleri alan adı biçimine indir (ğ→g, ı→i, ş→s ...).
ISIM=$(printf '%s' "$ISIM" | python3 -c '
import sys, unicodedata
s = sys.stdin.read().strip().lower()
tr = str.maketrans("ğüşıöç", "gusioc")
s = s.translate(tr)
s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
print("".join(c for c in s if c.isalnum() or c == "-"))
')

ZAMAN=$(date -u '+%Y-%m-%d %H:%M UTC')
YESIL=$'\033[32m'; KIRMIZI=$'\033[31m'; SARI=$'\033[33m'; SIFIR=$'\033[0m'
[[ -t 1 ]] || { YESIL=""; KIRMIZI=""; SARI=""; SIFIR=""; }

yaz() { printf '  %-34s %s\n' "$1" "$2"; }

# --- Kesin sorgu: RDAP -------------------------------------------------------
rdap() {
  local d="$1" uzanti="${1##*.}" kod
  case "$uzanti" in
    com|net) kod=$(curl -s  -m 25 -o /dev/null -w '%{http_code}' \
                    "https://rdap.verisign.com/$uzanti/v1/domain/$d") ;;
    *)       kod=$(curl -sL -m 25 -o /dev/null -w '%{http_code}' \
                    "https://rdap.org/domain/$d") ;;
  esac
  case "$kod" in
    404) yaz "$d" "${YESIL}MÜSAİT${SIFIR}" ;;
    200) yaz "$d" "${KIRMIZI}ALINMIŞ${SIFIR}" ;;
    429) yaz "$d" "${SARI}hız limiti — tekrar dene${SIFIR}" ;;
    *)   yaz "$d" "${SARI}belirsiz (HTTP $kod)${SIFIR}" ;;
  esac
}

# --- Sinyal sorgu: DNS (.tr için) --------------------------------------------
dns() {
  local d="$1"
  curl -s -m 20 "https://dns.google/resolve?name=$d&type=NS" \
  | python3 -c '
import sys, json
try:
    j = json.load(sys.stdin)
except Exception:
    print("belirsiz"); raise SystemExit
if j.get("Status") == 0 and j.get("Answer"):
    print("kayitli")
elif j.get("Status") == 3:
    print("bosta")
else:
    print("belirsiz")
' 2>/dev/null | {
    read -r sonuc
    case "${sonuc:-belirsiz}" in
      kayitli) yaz "$d" "${KIRMIZI}KAYITLI${SIFIR} (NS kaydı var)" ;;
      bosta)   yaz "$d" "${YESIL}BOŞTA GÖRÜNÜYOR${SIFIR} — TRABİS'ten teyit et" ;;
      *)       yaz "$d" "${SARI}belirsiz${SIFIR}" ;;
    esac
  }
}

# --- Subdomain platformları: HTTP --------------------------------------------
http() {
  local d="$1" kod
  kod=$(curl -sL -m 20 -o /dev/null -w '%{http_code}' "https://$d")
  case "$kod" in
    404|000) yaz "$d" "${YESIL}BOŞTA${SIFIR} (HTTP $kod)" ;;
    200)     yaz "$d" "${KIRMIZI}KULLANIMDA${SIFIR}" ;;
    *)       yaz "$d" "${SARI}belirsiz (HTTP $kod)${SIFIR}" ;;
  esac
}

echo
echo "  ═══ $ISIM — alan adı sorgusu ═══"
echo "  $ZAMAN"
echo

echo "  ── Uluslararası uzantılar (RDAP — kesin sonuç) ──"
if [[ "$MOD" == "--hizli" ]]; then
  rdap "$ISIM.com"
else
  for u in com net org co xyz online site shop; do rdap "$ISIM.$u"; done
fi

echo
echo "  ── Türkiye uzantıları (DNS sinyali — kesin DEĞİL) ──"
if [[ "$MOD" == "--hizli" ]]; then
  dns "$ISIM.com.tr"
else
  for u in com.tr tr net.tr web.tr; do dns "$ISIM.$u"; done
fi

if [[ "$MOD" != "--hizli" ]]; then
  echo
  echo "  ── Ücretsiz subdomain platformları (HTTP) ──"
  for p in pages.dev netlify.app github.io web.app; do http "$ISIM.$p"; done
fi

echo
echo "  Not: .tr sonuçları sinyaldir. Ödemeden önce:"
echo "       https://www.trabis.gov.tr/whois"
echo
