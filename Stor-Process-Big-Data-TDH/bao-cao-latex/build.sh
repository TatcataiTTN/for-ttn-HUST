#!/bin/sh
# Chạy demo (sinh bảng và hình) rồi biên dịch báo cáo. Cần: python3 (numpy, pandas, matplotlib, scikit-learn),
# XeLaTeX, pygmentize (cho minted) trong PATH.
set -e
cd "$(dirname "$0")"
export PATH="/opt/anaconda3/bin:$PATH"
(cd demo && python3 run_all.py && python3 experiments.py)
for i in 1 2 3; do xelatex -shell-escape -interaction=nonstopmode main.tex >/tmp/xelatex_run.log || true; done
grep -E "^!|Undefined|Missing character" main.log | head -20 || true
echo "Xong: main.pdf"
