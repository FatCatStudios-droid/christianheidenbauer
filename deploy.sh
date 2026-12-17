#!/bin/sh
# Baut die Seite und veröffentlicht sie auf GitHub Pages (Branch gh-pages).
set -e
cd "$(dirname "$0")"
./build.sh
TMP=$(mktemp -d)
cp -R dist/. "$TMP/"
cd "$TMP"
git init -q -b gh-pages
git add -A
git -c user.name="Christian Heidenbauer" -c user.email="noreply@christianheidenbauer.com" commit -q -m "Seite veröffentlicht $(date '+%Y-%m-%d %H:%M')"
git push -q -f https://github.com/FatCatStudios-droid/christianheidenbauer.git gh-pages
cd - >/dev/null && rm -rf "$TMP"
echo "Veröffentlicht. In 1–2 Minuten live auf https://christianheidenbauer.com"
