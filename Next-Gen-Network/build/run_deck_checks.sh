#!/bin/bash
# Quét mọi deck của site bằng Chrome thật (cần server tại cổng 8761). Dùng: bash run_deck_checks.sh [thư mục ảnh chụp]
cd "$(dirname "$0")/.."; SHOTS="${1:-/tmp/ngn_shots}"
for d in vi/modules/[0-9]*/; do m=$(basename "$d"); [ "$m" = "99-tai-lieu-tham-khao" ] && continue
  echo "=== $m"; /opt/anaconda3/bin/python build/check_deck.py "$SHOTS/$m" "http://127.0.0.1:8761/vi/modules/$m/index.html" 2>&1 | grep -E "OVERFLOW|SMALL|EMPTY|BROKEN|FOOTER|slides with problems"
done
