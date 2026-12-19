#!/bin/sh
# Erstellt den Upload-Ordner "dist" – nur die Dateien, die live gebraucht werden.
cd "$(dirname "$0")" && rm -rf dist && mkdir -p dist
cp index.html 404.html dist/
for d in calendar contact pro imprint privacy-policy; do mkdir -p dist/$d && cp $d/index.html dist/$d/; done
mkdir -p dist/assets && cp -R assets/fonts assets/fonts.css assets/site.css assets/plain.css assets/termine.js assets/site.js dist/assets/
mkdir -p dist/assets/img && cp assets/img/favicon.png assets/img/og.jpg dist/assets/img/
for f in $(cat index.html 404.html */index.html assets/termine.js | grep -ohE '/assets/img/[A-Za-z0-9_./-]+\.(webp|jpg|png|ico)' | sort -u); do mkdir -p "dist$(dirname $f)"; cp ".$f" "dist$f"; done
# Cover- und Video-Bilder werden im Script zusammengesetzt
cp -R assets/img/covers assets/img/yt dist/assets/img/
# Versionsnummer an Script/CSS, damit Browser nach jedem Hochladen die neue Fassung laden
V=$(date +%Y%m%d%H%M%S)
find dist -name '*.html' -exec sed -i '' -E "s#(/assets/(termine\.js|site\.js|site\.css|plain\.css|fonts\.css))\"#\1?v=$V\"#g" {} +
# GitHub Pages: eigene Domain, kein Jekyll
echo "christianheidenbauer.com" > dist/CNAME
touch dist/.nojekyll
# Alte Squarespace-Adressen weiterleiten (Liste in _redirects)
grep -v '^#' _redirects | while read from to code; do
  [ -z "$from" ] && continue
  mkdir -p "dist$from"
  printf '<!doctype html><meta charset="utf-8"><title>Weiterleitung</title><link rel="canonical" href="https://christianheidenbauer.com%s"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=%s"><a href="%s">Weiter</a>\n' "$to" "$to" "$to" > "dist$from/index.html"
done
echo "dist erstellt: $(du -sh dist | cut -f1)"
