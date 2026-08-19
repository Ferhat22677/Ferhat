#!/bin/bash
# Site kalite teshisi - ham HTML sinyalleri
grade() {
  url="$1"
  echo "=============================================="
  echo "URL: $url"
  t0=$(date +%s%N)
  html=$(curl -sSL --max-time 25 -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64)" "$url" 2>/dev/null)
  rc=$?
  t1=$(date +%s%N)
  ms=$(( (t1-t0)/1000000 ))
  if [ $rc -ne 0 ] || [ -z "$html" ]; then echo "  ERISILEMEDI (curl rc=$rc)"; echo; return; fi
  bytes=$(printf %s "$html" | wc -c)
  echo "  Yanit suresi : ${ms} ms"
  echo "  HTML boyutu  : ${bytes} bayt"
  # mobil uyumluluk
  if printf %s "$html" | grep -qi '<meta[^>]*name=["'\'']*viewport'; then
    echo "  Viewport     : VAR (mobil meta mevcut)"
  else
    echo "  Viewport     : ### YOK -> MOBIL UYUMSUZ ###"
  fi
  # platform
  gen=$(printf %s "$html" | grep -io '<meta[^>]*name=["'\'']*generator["'\'']*[^>]*>' | head -2)
  [ -n "$gen" ] && echo "  Generator    : $gen"
  for p in wordpress wix squarespace shopify jimdo webflow joomla typo3 drupal weebly; do
    if printf %s "$html" | grep -qi "$p"; then echo "  Platform ipucu: $p"; fi
  done
  # eski teknoloji
  printf %s "$html" | grep -qi 'shockwave-flash\|\.swf' && echo "  ### FLASH tespit edildi (olu teknoloji) ###"
  printf %s "$html" | grep -qi '<table[^>]*width=\|<font \|bgcolor=' && echo "  ### Eski HTML (table-layout/font/bgcolor) ###"
  printf %s "$html" | grep -qi 'jquery-1\.\|jquery/1\.' && echo "  ### jQuery 1.x (cok eski) ###"
  # telif yili
  yr=$(printf %s "$html" | grep -o '©[^<]\{0,40\}\|[Cc]opyright[^<]\{0,40\}' | grep -o '20[0-2][0-9]' | sort -u | tr '\n' ' ')
  [ -n "$yr" ] && echo "  Telif yili   : $yr"
  # responsive css
  mq=$(printf %s "$html" | grep -c 'media[^;{]*max-width\|media[^;{]*min-width')
  echo "  Inline media query sayisi: $mq"
  # e-posta
  em=$(printf %s "$html" | grep -oE '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}' | sort -u | head -5 | tr '\n' ' ')
  [ -n "$em" ] && echo "  E-POSTA      : $em" || echo "  E-posta      : sayfada yok (iletisim/impressum sayfasina bak)"
  # rezervasyon/eticaret sinyali
  printf %s "$html" | grep -qiE 'book now|booking|termin buchen|reservier|online.?shop|warenkorb|add to cart' && echo "  Rezervasyon/eticaret sinyali: VAR" || echo "  Rezervasyon/eticaret: yok"
  echo
}
for u in "$@"; do grade "$u"; done
