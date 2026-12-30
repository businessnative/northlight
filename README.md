# Northlight – bemutató weboldal (vezetői és karriercoaching)

Statikus, 12 oldalas magyar weboldal egy **kitalált** coachingvállalkozásnak. A Northlight név, Vámos Gergely, az árak és az elérhetőségek kitaláltak; a fotók mesterséges intelligenciával készültek. Ezt a lábléc is kiírja (`SHOW_DEMO_NOTE` a `src/build.py`-ban).

## Felépítés
- `src/content.py` – minden szöveg (menü, programok, folyamat, GYIK, árak, cikk, bemutató-adatok)
- `src/build.py` – generátor: oldalak, ikonok, fej- és lábléc → `out/northlight/`
- `src/tokens.css` (színek, betűk, formák) · `src/base.css` (alapelemek) · `src/theme.css` (a Northlight-téma)
- `src/site.js` (menü, űrlap) · `src/motion.js` (scroll-reveal, ikonrajzolás, szavankénti kiemelés, lépésvonal, mágneses gomb)
- `src/fonts/` – Fraunces + Manrope (OFL, licenc mellette). A Fraunces álló „j” betűjét átrajzoltuk (egyenes szár, klasszikus ív, gömbvég) · `src/img/` – webp képek

## Parancsok
```
python3 src/build.py                     # build → out/northlight
python3 tools/check.py                   # H1, alt, linkek, horgonyok, tiltólista
CHROME=".../Google Chrome" python3 tools/audit.py "$PWD/out/northlight"          # kontraszt, menü, űrlap, GYIK, csökkentett mozgás
CHROME=".../Google Chrome" python3 tools/sticky_check.py "$PWD/out/northlight"   # ragadós blokkok
CHROME=".../Google Chrome" python3 tools/shot.py "$PWD/out/northlight" <mappa> 1440,390 index.html,rolam.html
```

## Szabályok
- Hover: szöveg és fotó nem mozdul, sor vagy szekció nem világosodik ki; csak vonal, skálajel, nyíl, címke és ikon reagál.
- `prefers-reduced-motion` mellett minden mozgás áll; JS nélkül is minden tartalom látszik.
- Az oldal `noindex`, a `robots.txt` mindent tilt, amíg bemutató.

## Megnyitás böngészőben

```bash
python3 -m http.server 4175 -d out/northlight     # http://localhost:4175
```

A böngészős ellenőrző szkriptekhez Playwright kell, `pip install playwright && playwright install chromium`. A build nélküle is fut.

## Építsd meg a sajátodat az AI-modelleddel

Töltsd le vagy klónozd a repót, nyisd meg a mappát az AI-fejlesztőeszközödben, és másold be ezt a kérést.

```text
Olvasd el a README.md és az AGENTS.md fájlt, és indítsd el a projektet.
Ebből szeretnék saját változatot. Előbb kérdezz ki, egyszerre egy kérdéssel.
Ezekre térj ki: a neved, kinek segítesz, a programjaid és az áraik, a munkamódszered, a fotóid és az elérhetőséged.
Utána cseréld le a mintaadatokat az enyémekre, és futtasd le az ellenőrzést.
Ne találj ki ügyfélvéleményt, eredményt vagy számot. Ami hiányzik, azt kérdezd meg.
A végén mutasd meg az oldalt böngészőben, számítógépes és mobilos méretben is.
```

Ezeket a fájlokat érdemes először átírni: `src/content.py`, `src/tokens.css`, `src/img/`.

## Licenc

A kód az MIT licenc szerint szabadon használható és módosítható, lásd a `LICENSE` fájlt. A betűkre és a stock fotókra a saját licencük vonatkozik.
