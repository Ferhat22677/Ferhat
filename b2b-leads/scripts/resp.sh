#!/bin/bash
# Harici CSS dahil gercek responsive testi
for u in "$@"; do
  echo "=========================================="
  echo "SITE: $u"
  base=$(echo "$u" | sed -E 's#(https?://[^/]+).*#\1#')
  html=$(curl -sSL --max-time 25 -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64)" "$u" 2>/dev/null)
  [ -z "$html" ] && { echo "  ERISILEMEDI"; echo; continue; }
  vp=$(printf %s "$html" | grep -oi 'name=["'\'']*viewport' | wc -l)
  [ "$vp" -gt 0 ] && echo "  viewport meta : VAR" || echo "  viewport meta : ### YOK ###"
  mq=$(printf %s "$html" | grep -oc '@media')
  # harici css topla
  css_urls=$(printf %s "$html" | grep -oE '<link[^>]*rel=["'\'']*stylesheet[^>]*>' | grep -oE 'href=["'\''][^"'\'']+' | sed 's/href=["'\'']//' | head -6)
  total_mq=$mq
  for c in $css_urls; do
    case "$c" in
      http*) cu="$c" ;;
      //*)   cu="https:$c" ;;
      /*)    cu="$base$c" ;;
      *)     cu="$base/$c" ;;
    esac
    cmq=$(curl -sSL --max-time 15 -A "Mozilla/5.0" "$cu" 2>/dev/null | grep -oc '@media')
    total_mq=$((total_mq + cmq))
  done
  echo "  @media toplam : $total_mq  (inline: $mq, harici css: $((total_mq-mq)))"
  if [ "$vp" -eq 0 ]; then echo "  >> KARAR: MOBIL UYUMSUZ (viewport yok)"
  elif [ "$total_mq" -lt 3 ]; then echo "  >> KARAR: SUPHELI - responsive kurallari cok az"
  else echo "  >> KARAR: responsive görünüyor"; fi
  echo
done
