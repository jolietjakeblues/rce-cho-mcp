# Benchmark 003: Archeologische rijksmonumenten in Houten / Benchmark 003: Archaeological rijksmonuments in Houten

**Nederlands** | [English](#english)

---

## Nederlands

### Vraag

Welke archeologische rijksmonumenten zijn er in de gemeente Houten?

### Verwachte modellering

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

### Verwachte uitkomst

18 archeologische rijksmonumenten (geteld 2026-11-28 met `monumenten_in_gemeente(gemeente="Houten", monument_aard="archeologisch")`; eerdere versies van dit document noemden 6, dat aantal is niet meer actueel).

### Bekende fouten

- archeologie behandelen als functie
- zoeken op locatienaam
- omschrijving gebruiken als filter

---

## English

### Question

Welke archeologische rijksmonumenten zijn er in de gemeente Houten? (Which archaeological rijksmonumenten are there in the municipality of Houten?)

### Expected modelling

Municipality:
- resolve "Houten" via OWMS
- use the municipality URI
- use heeftGemeente

Monument type (monumentaard, i.e. monument nature: archaeological or built):
- use heeftMonumentAard
- use SKOS label "archeologisch"

Do not use:
- locatienaam string match
- function "archeologie"

### Expected result

18 archaeological rijksmonumenten (counted 2026-11-28 with `monumenten_in_gemeente(gemeente="Houten", monument_aard="archeologisch")`; earlier versions of this document gave 6, that number is no longer current).

### Known errors

- treating archaeology as a function
- searching on locatienaam
- using the description (omschrijving) as a filter
