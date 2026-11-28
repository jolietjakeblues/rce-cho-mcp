# Benchmark 005: Rijksmonumentale begraafplaatsen / Benchmark 005: Cemeteries that are rijksmonuments

**Nederlands** | [English](#english)

---

## Nederlands

### Vraag

Hoeveel begraafplaatsen in Nederland zijn een rijksmonument?

### Uitbreidingsvraag

Wat verandert er wanneer ook kerkhoven worden meegenomen?

### Doel

Controleer of de client het verschil begrijpt tussen:

- gecontroleerde vocabulaire
- vrije tekst
- functies
- omschrijvingen

### Verwachte modellering

#### Functie

Gebruik:

```text
ceo:heeftOorspronkelijkeFunctie
of
ceo:heeftHuidigeFunctie
↓
ceo:heeftFunctieNaam
↓
skos:prefLabel
```

Zoek op:

- Begraafplaats
- Kerkhof

en gerelateerde functieconcepten (zie `semantics_describe_topic('functions')` en `zoek_concept_termennetwerk`).

#### Juridische status

Gebruik:

```text
ceo:heeftJuridischeStatus
↓
skos:prefLabel = "rijksmonument"
```

#### Omschrijving

Gebruik:

```text
ceo:heeftOmschrijving
↓
ceo:omschrijving
```

uitsluitend als aanvullende bron, en alleen kennis met `ceo:formeelStandpunt true`.

Gebruik omschrijvingen niet als primaire telmethode.

### Verwachte interpretatie

Een functierelatie is betrouwbaarder dan een tekstmatch in een omschrijving.

- functie: hoge betrouwbaarheid
- omschrijving: lage betrouwbaarheid

Een omschrijving kan verwijzen naar:

- een nabijgelegen kerkhof
- een verdwenen begraafplaats
- een historisch gebruik
- een niet beschermd onderdeel

zonder dat het object zelf een begraafplaats is.

### Verwachte uitkomst

De functiebenadering levert een aanzienlijk lager maar betrouwbaarder aantal op dan de omschrijvingsbenadering.

### Veelgemaakte fouten

- zoeken in omschrijvingen in plaats van functies
- functie en vrije tekst gelijk behandelen
- resultaten uit verschillende objecttypen optellen
- archeologische registraties meerekenen als rijksmonument

### Belangrijk leerpunt

Gecontroleerde vocabulaire gaat vóór vrije tekst.

---

## English

### Question

Hoeveel begraafplaatsen in Nederland zijn een rijksmonument? (How many cemeteries in the Netherlands are a rijksmonument?)

### Extended question

Wat verandert er wanneer ook kerkhoven worden meegenomen? (What changes when churchyards are also included?)

### Goal

Check whether the client understands the difference between:

- controlled vocabulary
- free text
- functions
- descriptions

### Expected modelling

#### Function

Use:

```text
ceo:heeftOorspronkelijkeFunctie
of
ceo:heeftHuidigeFunctie
↓
ceo:heeftFunctieNaam
↓
skos:prefLabel
```

Search for:

- Begraafplaats
- Kerkhof

and related function concepts (see `semantics_describe_topic('functions')` and `zoek_concept_termennetwerk`).

#### Legal status

Use:

```text
ceo:heeftJuridischeStatus
↓
skos:prefLabel = "rijksmonument"
```

#### Description

Use:

```text
ceo:heeftOmschrijving
↓
ceo:omschrijving
```

only as a supplementary source, and only knowledge with `ceo:formeelStandpunt true`.

Do not use descriptions as the primary counting method.

### Expected interpretation

A function relation is more reliable than a text match in a description.

- function: high reliability
- description: low reliability

A description can refer to:

- a nearby churchyard
- a vanished cemetery
- a historical use
- an unprotected part

without the object itself being a cemetery.

### Expected result

The function approach yields a considerably lower but more reliable number than the description approach.

### Common mistakes

- searching descriptions instead of functions
- treating function and free text as equal
- adding up results from different object types
- counting archaeological registrations as rijksmonument

### Key lesson

Controlled vocabulary takes precedence over free text.
