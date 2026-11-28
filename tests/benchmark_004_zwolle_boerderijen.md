# Benchmark 004: Rijksmonumentale boerderijen in Zwolle / Benchmark 004: Farms that are rijksmonuments in Zwolle

**Nederlands** | [English](#english)

---

## Nederlands

### Vraag

Welke rijksmonumentale boerderijen staan er in de gemeente Zwolle?

### Doel

Controleer of de client het verschil begrijpt tussen:

- gemeente
- functie
- juridische status
- naam en omschrijving

### Verwachte modellering

#### Gemeente

Gebruik:

```text
Zwolle
↓
OWMS concept
↓
ceo:heeftGemeente
```

(via `ceo:heeftBasisregistratieRelatie`; gebruik `resolve_gemeente()` of `monumenten_in_gemeente()`.)

Niet gebruiken:

```text
ceo:locatienaam = "Zwolle"
```

behalve als fallback wanneer de gemeente-relatie ontbreekt.

#### Functie

Gebruik:

```text
ceo:heeftOorspronkelijkeFunctie
↓
ceo:heeftFunctieNaam
↓
skos:prefLabel = "Boerderij"
```

of een gerelateerde boerderijfunctie.

Gebruik niet omschrijving of naam als primaire selectie.

#### Juridische status

Gebruik:

```text
ceo:heeftJuridischeStatus
↓
skos:prefLabel = "rijksmonument"
```

### Verwachte uitkomst

Een lijst van rijksmonumentale boerderijen in Zwolle.

De exacte aantallen kunnen veranderen door mutaties in het register.

### Veelgemaakte fouten

- zoeken op locatienaam in plaats van gemeente
- zoeken op omschrijving in plaats van functie
- juridische status overslaan
- boerderij afleiden uit vrije tekst

### Belangrijk leerpunt

Boerderij is een functie.

Boerderij is geen monumentaard.

---

## English

### Question

Welke rijksmonumentale boerderijen staan er in de gemeente Zwolle? (Which farms that are rijksmonuments are there in the municipality of Zwolle?)

### Goal

Check whether the client understands the difference between:

- municipality
- function
- legal status
- name and description

### Expected modelling

#### Municipality

Use:

```text
Zwolle
↓
OWMS concept
↓
ceo:heeftGemeente
```

(via `ceo:heeftBasisregistratieRelatie`; use `resolve_gemeente()` or `monumenten_in_gemeente()`.)

Do not use:

```text
ceo:locatienaam = "Zwolle"
```

except as a fallback when the municipality relation is missing.

#### Function

Use:

```text
ceo:heeftOorspronkelijkeFunctie
↓
ceo:heeftFunctieNaam
↓
skos:prefLabel = "Boerderij"
```

or a related farm function.

Do not use description or name as the primary selection.

#### Legal status

Use:

```text
ceo:heeftJuridischeStatus
↓
skos:prefLabel = "rijksmonument"
```

### Expected result

A list of farms in Zwolle that are rijksmonuments.

The exact numbers can change due to mutations in the register.

### Common mistakes

- searching on locatienaam instead of municipality
- searching on description instead of function
- skipping legal status
- deriving farm from free text

### Key lesson

Boerderij (farm) is a function.

Boerderij is not a monumentaard (monument nature: archaeological or built).
