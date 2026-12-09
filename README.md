# IT-handboek en procesanalyse

Twee Python-workflows voor een IT-team. De servicedesk zoekt het antwoord op een vraag in vier fictieve handleidingen. De procesanalyse zet een korte beschrijving van handmatig werk om in een eerste verbeterplan.

## Servicedesk

Een nieuwe medewerker vraagt hoe ver van tevoren een laptop moet worden aangevraagd. De zoekfunctie weegt overeenkomende woorden en kiest de best passende passage. Bij de laptopvraag krijg je bron `IT-01` terug, met de aanvraagtermijn van vijf werkdagen. Bij een vraag over de openingstijden van de kantine verschijnt een conceptticket dat een medewerker kan overnemen.

Vanuit de projectmap kun je beide gevallen proberen met Python 3.10 of hoger.

```bash
python3 portfolio.py rag "Hoe vraag ik een laptop aan?"
python3 portfolio.py rag "Hoe laat sluit de kantine?"
```

Standaard krijg je de oorspronkelijke passage te zien. Als je lokaal zowel `ANTHROPIC_API_KEY` als `CLAUDE_MODEL` instelt, formuleert Claude een antwoord op basis van die passage. De uitvoer bevat ook de bron en het tokenverbruik van de aanroep. Het zoeken zelf gebeurt lokaal op woordoverlap. Bij een vraag als “Hoeveel kost een laptop?” kan de zoekfunctie daardoor wel het juiste onderwerp vinden terwijl de prijs in de handleiding ontbreekt.

## Procesanalyse

```bash
python3 portfolio.py pipeline "Na elk verkoopgesprek typt een medewerker de gegevens over in een offerte."
```

Met Claude bekijken drie rollen de aanvraag tegelijk. De eerste zoekt de handmatige stap, de tweede bepaalt welke gegevens gecontroleerd moeten worden en de derde stelt voor hoe een medewerker de nieuwe werkwijze kan uitproberen. Een vierde modelaanroep verwerkt hun bevindingen in één conceptplan. Als een specialistische aanroep mislukt, krijgt de aanvraag de status `needs_review`. Zonder modelconfiguratie toont hetzelfde commando vaste voorbeeldteksten.

## Testen en broncontrole

```bash
python3 -m unittest -v
python3 portfolio.py eval
python3 portfolio.py browser "Waar installeer ik de VPN?"
```

De evaluatie controleert voor vier bekende vragen de bronkeuze en voor twee vragen buiten het handboek de doorverwijzing. Het browsercommando leest de geselecteerde passage uit het meegeleverde HTML-handboek. Voor uitlezen via Chromium installeer je Playwright met `python3 -m pip install playwright` en `python3 -m playwright install chromium`. Voeg vervolgens `--live` toe aan het browsercommando.

De lokale workflows zijn getest. Een volledige uitvoering met de Claude-API en een uitvoering met Chromium staan nog open.
