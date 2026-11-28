# Vraag

Welke archeologische rijksmonumenten zijn er in de gemeente Houten?

## Verwachte modellering

Gemeente:
- resolve "Houten" via OWMS
- gebruik gemeente-URI
- gebruik heeftGemeente

Monumenttype:
- gebruik heeftMonumentAard
- gebruik SKOS label "archeologisch"

Niet gebruiken:
- locatienaam stringmatch
- functie "archeologie"

## Verwachte uitkomst

18 archeologische rijksmonumenten (geteld 2026-11-28 met `monumenten_in_gemeente(gemeente="Houten", monument_aard="archeologisch")`; eerdere versies van dit document noemden 6, dat aantal is niet meer actueel).

## Bekende fouten

- archeologie behandelen als functie
- zoeken op locatienaam
- omschrijving gebruiken als filter