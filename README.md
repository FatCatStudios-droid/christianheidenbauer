# christianheidenbauer.com

Eigene statische Seite (seit 17.12.2026, vorher Squarespace). Gehostet auf GitHub Pages (Repo FatCatStudios-droid/christianheidenbauer, Branch gh-pages).
Domain bleibt bei Squarespace (nur DNS), Mail über Google Workspace (MX dort unverändert).

- Termine ändern: `assets/termine.js` (eine Liste für Startseite und Journal)
- Seiten: `index.html`, `calendar/`, `contact/`, `pro/`, `imprint/`, `privacy-policy/`, `404.html`, Weiterleitungen alter Adressen in `_redirects` (build.sh macht daraus kleine Weiterleitungsseiten)
- Veröffentlichen: `./deploy.sh` (baut `dist` und schiebt es auf den Branch gh-pages)
- `_quelle/` und `_migrate.py`: einmaliger Umzug von Squarespace, nicht mehr nötig
