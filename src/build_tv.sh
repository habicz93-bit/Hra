#!/bin/sh
# Sestaví samostatnou složku TV modulu do vystupy/06_tv_finale
set -e
cd "$(dirname "$0")/.."
D=vystupy/06_tv_finale
mkdir -p $D/img $D/fonts
cp tv/obrazovka.html tv/rezie.html tv/case719-core.js $D/
cp assets/portraits/*.svg $D/img/
cp assets/fonts/*.woff2 assets/fonts/fonts.css $D/fonts/
echo "TV modul připraven v $D"
