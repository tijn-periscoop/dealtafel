# Dealtafel

Weekmenu-website die gerechten maakt van de supermarktaanbiedingen van deze week.

- `index.html`: de hele website (geen build nodig)
- `scripts/fetch_ah.py`: haalt de Albert Heijn-bonus op en schrijft `data/deals-ah.json`
- `.github/workflows/deals.yml`: draait het script elke maandag en donderdag automatisch

Zolang `data/deals-ah.json` er niet is, toont de site voorbeeldprijzen.

## Online zetten op GitHub Pages

1. Maak een nieuwe repository, bijvoorbeeld `dealtafel`, en upload alle bestanden uit deze map (ook de verborgen map `.github`).
2. **Settings → Pages**: kies bij Source "Deploy from a branch", branch `main`, map `/ (root)`.
3. **Settings → Actions → General → Workflow permissions**: kies "Read and write permissions" en sla op.
4. **Actions → AH-bonus ophalen → Run workflow**: dit haalt de bonus meteen op.
5. Na een minuut staat `data/deals-ah.json` in de repo en toont de site de echte AH-bonus.

## Lokaal testen

```
python3 scripts/fetch_ah.py --dump
python3 -m http.server 8000
```

Open daarna http://localhost:8000. Met `--dump` worden de ruwe antwoorden van AH ook bewaard in `data/raw/`, handig als er iets niet klopt.

## Goed om te weten

- Het script gebruikt de onofficiële API van de AH-app. Die kan zonder aankondiging veranderen. Gaat het mis, dan stopt het script met een foutmelding en blijft de vorige week staan.
- Check de gebruiksvoorwaarden van Albert Heijn voordat je de site openbaar maakt.
- Recepten koppelen aan bonusproducten gaat via zoekwoorden (`MATCH` in `index.html`). Komt een product niet goed door, pas dan daar het zoekwoord aan.
