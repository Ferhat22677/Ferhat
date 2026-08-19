#!/bin/bash
for d in "$@"; do
  echo "=============================================="
  echo "SITE: $d"
  t0=$(date +%s%N)
  html=$(curl -sSL --max-time 25 -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64)" "$d" 2>/dev/null)
  t1=$(date +%s%N); ms=$(( (t1-t0)/1000000 ))
  [ -z "$html" ] && { echo "  ERISILEMEDI"; echo; continue; }
  echo "  Yanit: ${ms}ms | Boyut: $(printf %s "$html" | wc -c)B"
  printf %s "$html" | grep -qi '<meta[^>]*name=["'\'']*viewport' && echo "  Viewport: VAR" || echo "  Viewport: ### YOK - MOBIL UYUMSUZ ###"
  printf %s "$html" | grep -qi 'jquery-1\.\|jquery/1\.\|jquery.min.js?ver=1\.' && echo "  ### jQuery 1.x ###"
  printf %s "$html" | grep -qi 'shockwave-flash\|\.swf' && echo "  ### FLASH ###"
  printf %s "$html" | grep -qi '<table[^>]*width=\|<font \|bgcolor=' && echo "  ### Eski HTML tablo/font ###"
  g=$(printf %s "$html" | grep -io 'content="[^"]*"[^>]*name=["'\'']*generator\|name=["'\'']*generator["'\'']*[^>]*content="[^"]*"' | head -1); [ -n "$g" ] && echo "  Generator: $g"
  y=$(printf %s "$html" | grep -o '©[^<]\{0,50\}\|[Cc]opyright[^<]\{0,50\}' | grep -o '20[0-2][0-9]' | sort -u | tr '\n' ' '); [ -n "$y" ] && echo "  Telif: $y"
  printf %s "$html" | grep -qiE 'termin|reservier|tisch buchen|opentable|quandoo|resmio|bookatable' && echo "  Online rezervasyon: VAR" || echo "  ### Online rezervasyon: YOK ###"
  # e-posta: ana sayfa + impressum
  em=$(printf %s "$html" | grep -oE '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}' | grep -viE 'sentry|wixpress|example|\.png|\.jpg' | sort -u)
  for p in impressum impressum/ impressum.php impressum.html kontakt; do
    [ -n "$em" ] && break
    ih=$(curl -sSL --max-time 15 -A "Mozilla/5.0" "${d%/}/$p" 2>/dev/null)
    em=$(printf %s "$ih" | grep -oE '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}' | grep -viE 'sentry|wixpress|example|\.png|\.jpg' | sort -u)
  done
  [ -n "$em" ] && echo "  E-POSTA (Impressum/site): $(echo $em | head -c 200)" || echo "  E-posta: BULUNAMADI"
  echo
done
