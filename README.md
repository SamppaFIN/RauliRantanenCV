# Rauli Rantanen – meri-CV

Staattinen verkko-CV kolmella kielellä yhdellä sivulla. Julkaistaan GitHub Pagesiin (`.github/workflows/pages.yml`) jokaisesta `main`-haaran pushista.

- `index.html` – koko sivu. Suomenkielinen teksti on suoraan merkinnässä.
- `i18n.json` – englannin- ja ruotsinkieliset tekstit. Sivu vaihtaa kielen selaimessa lippunapeista; valinta muistetaan ja näkyy osoitteessa (`?lang=en`, `?lang=sv`).
- `en.html`, `sv.html` – vanhat osoitteet, ohjaavat `?lang=`-osoitteisiin.
- `assets/` – kuvat ja fontit (Figtree, Zilla Slab; SIL Open Font License, ks. `assets/fonts/OFL-*.txt`).
- `liitteet/` – ladattavat CV:t: PDF (sama ulkoasu kuin sivulla) ja Word (muokattava tekstiversio) kaikilla kielillä.
- `tools/` – skriptit.

Todistusten kopioita ei julkaista; ne pyydetään sähköpostilla.

## Muutosten tekeminen

1. Muokkaa `index.html` (suomi).
2. Lisää uudet tai muuttuneet tekstit käännöksineen tiedostoon `i18n.json` (`site.en`, `site.sv`; alt-tekstit ym. `attrs`).
3. Tarkista että kaikki on käännetty: `python3 tools/check_i18n.py`
4. Tee PDF:t uudelleen sivusta: `python3 tools/make_pdf.py` (tarvitsee `pip install playwright && playwright install chromium`).
   Mitä PDF:ään tulee ja miten sivut katkeavat, määräävät `index.html`:n `@media print` -säännöt.
5. Word-versiot (`tools/cv.js` tarvitsee npm-paketin `docx`):

```
node tools/cv.js liitteet/Rauli_Rantanen_CV.docx fi
node tools/cv.js liitteet/Rauli_Rantanen_CV_EN.docx en
node tools/cv.js liitteet/Rauli_Rantanen_CV_SV.docx sv
```
