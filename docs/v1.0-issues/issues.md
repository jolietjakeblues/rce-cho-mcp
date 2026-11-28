# Issuelijst route naar v1.0

Afgeleid van de werkpakketten in `docs/RCE-CHO-MCP-route-naar-v1.0.docx` (stand 28-11-2026). 45 issues in 7 thema's; werkpakket 5.4 (0.7.0 op `main` baseren) is al gedaan en niet opgenomen. Prioriteit, omvang en fase zijn een voorstel.

Aanmaken op GitHub kan met `create-issues.ps1` (zie onderaan).

**Legenda.** Prio: M = moet voor 1.0, S = zou moeten, C = kan. Omvang: S = minder dan een dag, M = een paar dagen, L = meer dan een paar dagen of afstemming met derden. Fase: de tussenrelease waarin het werkpakket landt.

## Overzicht per fase

| Fase | Milestone | Issues |
|---|---|---|
| 0.7 | v0.7.0 | 5.1, 6.2, 7.7 |
| 0.8 | v0.8.0 | 1.1, 1.2, 1.3, 1.6, 2.3, 2.5, 2.6, 3.5, 4.5, 6.4, 7.6 |
| 0.9 | v0.9.0 | 1.4, 1.5, 2.1, 2.2, 2.4, 3.1, 3.2, 3.3, 3.4, 3.6, 4.1, 4.2, 4.3, 5.3, 6.1 |
| RC | v1.0.0-rc | 1.7, 2.7, 2.8, 3.7, 4.4, 4.6, 5.2, 6.3, 6.5, 6.6, 7.1, 7.2, 7.3, 7.4, 7.5 |
| na 1.0 | na 1.0 | 2.9 |

## Besluiten die eerst genomen moeten worden

Deze issues hebben het label `besluit`: het resultaat is een keuze, geen code. Ze sturen de rest.

- **1.3** Naamgeving harmoniseren (prio M, fase 0.8)
- **2.5** Besluit: valideren afdwingen of adviseren (prio M, fase 0.8)
- **2.7** Taalbeleid (prio S, fase RC)
- **3.6** Afhankelijkheden vastzetten (prio M, fase 0.9)
- **4.1** Besluit over publieke toegang (prio M, fase 0.9)
- **7.2** Relatie met de RCE (prio M, fase RC)

## Alle issues

### Thema 1. Contract en stabiliteit

| ID | Titel | Prio | Omvang | Fase | Labels |
|---|---|---|---|---|---|
| 1.1 | Publiek contract vastleggen en bevriezen | M | M | 0.8 |  |
| 1.2 | Contracttest | M | S | 0.8 |  |
| 1.3 | Naamgeving harmoniseren | M | S–M | 0.8 | besluit |
| 1.4 | Uniforme resultaat- en foutvorm | S | L | 0.9 |  |
| 1.5 | Contextgewicht meten en begrenzen | S | M | 0.9 |  |
| 1.6 | Eén bron voor het versienummer | M | S | 0.8 |  |
| 1.7 | Stabiel versus experimenteel | S | S | RC |  |

### Thema 2. Juistheid en kennisborging

| ID | Titel | Prio | Omvang | Fase | Labels |
|---|---|---|---|---|---|
| 2.1 | Live-regressiesuite | M | L | 0.9 |  |
| 2.2 | Drift-bewaking van kennisclaims | M | L | 0.9 |  |
| 2.3 | Ontologie-actualiteit en consistentie | M | M | 0.8 |  |
| 2.4 | Validator verbeteren | S | L | 0.9 |  |
| 2.5 | Besluit: valideren afdwingen of adviseren | M | S | 0.8 | besluit |
| 2.6 | `describe_resource_uri` repareren | M | S | 0.8 |  |
| 2.7 | Taalbeleid | S | S–M | RC | besluit |
| 2.8 | Gemeentegeschiedenis in `monumenten_in_gemeente`? | C | M | RC |  |
| 2.9 | Ideeën uit eerder verbetervoorstel | C | M | na 1.0 |  |

### Thema 3. Technische robuustheid en performance

| ID | Titel | Prio | Omvang | Fase | Labels |
|---|---|---|---|---|---|
| 3.1 | Niet-blokkerende tools | M | M | 0.9 |  |
| 3.2 | Caching en snelheid | S | M | 0.9 |  |
| 3.3 | Time-outs en herstel | S | M | 0.9 |  |
| 3.4 | Typecontrole en coverage | S | M | 0.9 |  |
| 3.5 | Ontbrekende tests en end-to-end-test | M | M | 0.8 |  |
| 3.6 | Afhankelijkheden vastzetten | M | M–L | 0.9 | besluit |
| 3.7 | Kennis uit Python naar data-bestanden | S | L | RC |  |

### Thema 4. Security en hosting

| ID | Titel | Prio | Omvang | Fase | Labels |
|---|---|---|---|---|---|
| 4.1 | Besluit over publieke toegang | M | M | 0.9 | besluit |
| 4.2 | DNS-rebinding-bescherming weer aan | S | S | 0.9 |  |
| 4.3 | Container hardenen | S | S | 0.9 |  |
| 4.4 | Observability | S | M | RC |  |
| 4.5 | `SECURITY.md` en meldroute | M | S | 0.8 |  |
| 4.6 | Dreigingsmodel in één pagina | C | S | RC |  |

### Thema 5. Release, packaging en CI

| ID | Titel | Prio | Omvang | Fase | Labels |
|---|---|---|---|---|---|
| 5.1 | Releaseproces | M | S–M | 0.7 |  |
| 5.2 | Publicatie | S | M | RC |  |
| 5.3 | CI uitbreiden | S | M | 0.9 |  |

### Thema 6. Documentatie

| ID | Titel | Prio | Omvang | Fase | Labels |
|---|---|---|---|---|---|
| 6.1 | Eén bron van waarheid | S | M | 0.9 |  |
| 6.2 | Inconsistenties herstellen | M | S | 0.7 |  |
| 6.3 | Gebruikersdocumentatie voor 1.0 | M | M | RC |  |
| 6.4 | Architectuurdocument actualiseren | M | S | 0.8 |  |
| 6.5 | Referentie-client | C | S | RC |  |
| 6.6 | Beheerhoofdstuk invullen | M | M | RC |  |

### Thema 7. Beheer en governance

| ID | Titel | Prio | Omvang | Fase | Labels |
|---|---|---|---|---|---|
| 7.1 | Eigenaar, status, bus-factor | M | M | RC |  |
| 7.2 | Relatie met de RCE | M | L | RC | besluit |
| 7.3 | Afspraak over bronwijzigingen | M | L | RC |  |
| 7.4 | Beschikbaarheid en support | M | M | RC |  |
| 7.5 | Gebruiksvoorwaarden en beslisinformatie | M | M | RC |  |
| 7.6 | Projectbestanden | M | S | 0.8 |  |
| 7.7 | Backlog en opruiming | S | S | 0.7 |  |

## Uitgewerkt

### [1.1] Publiek contract vastleggen en bevriezen

- Labels: v1.0, thema:contract, prio:moet, omvang:M
- Milestone: v0.8.0

**Werkpakket 1.1**, thema 1: Contract en stabiliteit.

Leg per tool, resource en prompt de naam, parameters, resultaatvorm en foutcodes vast als contract. Semver en deprecatiebeleid (bijvoorbeeld: minimaal één minor-release waarschuwing vóór verwijderen).

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 1 (geen vastgelegd, bewaakt publiek contract)

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [1.2] Contracttest

- Labels: v1.0, thema:contract, prio:moet, omvang:S
- Milestone: v0.8.0

**Werkpakket 1.2**, thema 1: Contract en stabiliteit.

Snapshot van toolnamen, JSON-schema’s en annotaties; faalt bij een wijziging zonder bewuste update. Nu wordt alleen het aantal getest.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 1 (geen vastgelegd, bewaakt publiek contract)

**Hangt samen met:** WP 1.1

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [1.3] Naamgeving harmoniseren

- Labels: v1.0, thema:contract, prio:moet, omvang:M, besluit
- Milestone: v0.8.0

**Werkpakket 1.3**, thema 1: Contract en stabiliteit.

Mix van Nederlands en Engels (`ontology_search`, `zoek_concept_termennetwerk`, `resolve_gemeente`, `grootste_monumenten_oppervlakte`). Besluit: laten staan, of nieuwe namen met oude als alias en deprecatie. Moet vóór de freeze.

**Prioriteit:** moet voor 1.0 · **Omvang:** S–M · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [1.4] Uniforme resultaat- en foutvorm

- Labels: v1.0, thema:contract, prio:zou, omvang:L
- Milestone: v0.9.0

**Werkpakket 1.4**, thema 1: Contract en stabiliteit.

Nu: tekst met `[CODE]`, vrije tekst (“Fout bij …”) of dict met `error`. Eén foutenveloppe; voor datatools overwegen om MCP structured output te gebruiken. Onderzoek eerst wat clients ondersteunen.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 1 (geen vastgelegd, bewaakt publiek contract)

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** L · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [1.5] Contextgewicht meten en begrenzen

- Labels: v1.0, thema:contract, prio:zou, omvang:M
- Milestone: v0.9.0

**Werkpakket 1.5**, thema 1: Contract en stabiliteit.

Meet de tokens van alle tool-beschrijvingen plus `WORKFLOW_INSTRUCTIONS`, stel een budget vast en verplaats details naar topics/resources die het model op verzoek ophaalt.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 11 (het contextgewicht groeit)

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [1.6] Eén bron voor het versienummer

- Labels: v1.0, thema:contract, prio:moet, omvang:S
- Milestone: v0.8.0

**Werkpakket 1.6**, thema 1: Contract en stabiliteit.

Nu handmatig in `pyproject.toml`, `config.USER_AGENT`, README (2x), INSTALL en architecture. Lees uit `importlib.metadata`; test dat de rest meeloopt.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 8 (geen release- en publicatieproces)

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [1.7] Stabiel versus experimenteel

- Labels: v1.0, thema:contract, prio:zou, omvang:S
- Milestone: v1.0.0-rc

**Werkpakket 1.7**, thema 1: Contract en stabiliteit.

Markeer in de documentatie (en eventueel in de tool-beschrijving) wat stabiel is en wat experimenteel blijft, bijvoorbeeld de nieuwe Gemeentegeschiedenis-tool.

**Hangt samen met:** WP 1.1

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** S · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [2.1] Live-regressiesuite

- Labels: v1.0, thema:juistheid, prio:moet, omvang:L
- Milestone: v0.9.0

**Werkpakket 2.1**, thema 2: Juistheid en kennisborging.

Zet de handmatige benchmarks om in uitvoerbare scenario’s (pytest-marker `live`, nachtelijke GitHub Action, met toleranties): gemeenteaantal, formeel standpunt, herindelingen (Voorne aan Zee), foto’s via rijksmonumentnummer, boeken en artikelen, gemeentegeschiedenis, spatial join, routering.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 3 (geen live-regressietests)

**Prioriteit:** moet voor 1.0 · **Omvang:** L · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [2.2] Drift-bewaking van kennisclaims

- Labels: v1.0, thema:juistheid, prio:moet, omvang:L
- Milestone: v0.9.0

**Werkpakket 2.2**, thema 2: Juistheid en kennisborging.

Script dat de geteste aantallen in `semantics.py` en docstrings opnieuw telt en afwijkingen meldt. Verplaats aantallen uit tool-docstrings naar topics met een datumveld.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 4 (kennis met datum in de code veroudert)

**Hangt samen met:** WP 2.1

**Prioriteit:** moet voor 1.0 · **Omvang:** L · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [2.3] Ontologie-actualiteit en consistentie

- Labels: v1.0, thema:juistheid, prio:moet, omvang:M
- Milestone: v0.8.0

**Werkpakket 2.3**, thema 2: Juistheid en kennisborging.

Nachtelijke vergelijking van de gebundelde `CEO_RCE.ttl` (nu 1.5.1, 24-06-2026) met de upstream-versie; test dat alle `ceo:`-classes en -properties in `semantics.py`, validator, `gemeente.py` en `area.py` in de ontologie bestaan. Beschrijf de updateprocedure.

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [2.4] Validator verbeteren

- Labels: v1.0, thema:juistheid, prio:zou, omvang:L
- Milestone: v0.9.0

**Werkpakket 2.4**, thema 2: Juistheid en kennisborging.

(a) Echte SPARQL-parsing (rdflib) voor syntax en structuur in plaats van tekstzoeken. (b) Optionele controle op onbekende `ceo:`-termen. (c) Generieke controles voor MASS, Afbeeldingen, Bibliotheek en Gemeentegeschiedenis (GRAPH-restrictie, LIMIT, WKT).

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 6 (validator is tekstgebaseerd)

**Hangt samen met:** WP 2.5

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** L · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [2.5] Besluit: valideren afdwingen of adviseren

- Labels: v1.0, thema:juistheid, prio:moet, omvang:S, besluit
- Milestone: v0.8.0

**Werkpakket 2.5**, thema 2: Juistheid en kennisborging.

Nu aan de client; de achtergrondnotitie zegt dat het niet wordt afgedwongen. Optie: `query_sparql` voegt waarschuwingen toe aan het resultaat zonder te blokkeren. Leg de keuze vast.

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [2.6] `describe_resource_uri` repareren

- Labels: v1.0, thema:juistheid, prio:moet, omvang:S
- Milestone: v0.8.0

**Werkpakket 2.6**, thema 2: Juistheid en kennisborging.

Optionele `graph`-parameter, of zoeken over de bekende graphs. Nu 0 feiten voor concepten in OWMS en thesauri.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 5 (`describe_resource_uri` zoekt alleen in de default graph)

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [2.7] Taalbeleid

- Labels: v1.0, thema:juistheid, prio:zou, omvang:M, besluit
- Milestone: v1.0.0-rc

**Werkpakket 2.7**, thema 2: Juistheid en kennisborging.

Tooluitvoer en instructies zijn Nederlands, docs zijn Nederlands en Engels door elkaar. Kies: Nederlands-only uitvoer, of ook Engels voor internationale clients.

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** S–M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [2.8] Gemeentegeschiedenis in `monumenten_in_gemeente`?

- Labels: v1.0, thema:juistheid, prio:kan, omvang:M
- Milestone: v1.0.0-rc

**Werkpakket 2.8**, thema 2: Juistheid en kennisborging.

Bewust niet gedaan in 0.7.0 (eigen historie stopt 2021-01-01; 2022–2023 alleen in TOOI-graph; extra cross-endpoint-afhankelijkheid). Bevestig of herzie dat voor 1.0.

**Prioriteit:** kan voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [2.9] Ideeën uit eerder verbetervoorstel

- Labels: v1.0, thema:juistheid, prio:kan, omvang:M
- Milestone: na 1.0

**Werkpakket 2.9**, thema 2: Juistheid en kennisborging.

Query-cache, `resolve_image` (Beeldbank-bestandsnaam naar afbeeldings-URL), query-bibliotheek: niet gebouwd. Beoordelen of ze in 1.0 of daarna horen.

**Prioriteit:** kan voor 1.0 · **Omvang:** M · **Fase:** na 1.0

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [3.1] Niet-blokkerende tools

- Labels: v1.0, thema:robuustheid, prio:moet, omvang:M
- Milestone: v0.9.0

**Werkpakket 3.1**, thema 3: Technische robuustheid en performance.

Draai synchrone netwerkaanroepen in een thread (`asyncio.to_thread`) of stap over op een async HTTP-client, zodat één trage query niet alle gebruikers van de gedeelde server ophoudt.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 2 (sync-tools blokkeren de HTTP-server)

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [3.2] Caching en snelheid

- Labels: v1.0, thema:robuustheid, prio:zou, omvang:M
- Milestone: v0.9.0

**Werkpakket 3.2**, thema 3: Technische robuustheid en performance.

De statistiektools duren 21–114 s en de data wordt dagelijks ververst: in-process TTL-cache of voorberekende snapshot. Controleer wat de typische client-time-out is (aanname: ca. 60 s).

**Hangt samen met:** WP 3.1

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [3.3] Time-outs en herstel

- Labels: v1.0, thema:robuustheid, prio:zou, omvang:M
- Milestone: v0.9.0

**Werkpakket 3.3**, thema 3: Technische robuustheid en performance.

Nu één fallbackpoging, en geen fallback voor MASS, Afbeeldingen en Bibliotheek. Overweeg beperkte retries met backoff en duidelijke melding bij brononbereikbaarheid.

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [3.4] Typecontrole en coverage

- Labels: v1.0, thema:robuustheid, prio:zou, omvang:M
- Milestone: v0.9.0

**Werkpakket 3.4**, thema 3: Technische robuustheid en performance.

mypy of pyright in CI en een coverage-ondergrens.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 12 (testdekking heeft gaten)

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [3.5] Ontbrekende tests en end-to-end-test

- Labels: v1.0, thema:robuustheid, prio:moet, omvang:M
- Milestone: v0.8.0

**Werkpakket 3.5**, thema 3: Technische robuustheid en performance.

Tests voor `termennetwerk.py` en `http_server.py`; een test die de server via het MCP-protocol start (list tools, `ping`, `graphs_list`).

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 12 (testdekking heeft gaten)

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [3.6] Afhankelijkheden vastzetten

- Labels: v1.0, thema:robuustheid, prio:moet, omvang:L, besluit
- Milestone: v0.9.0

**Werkpakket 3.6**, thema 3: Technische robuustheid en performance.

Lockfile of constraints voor reproduceerbare builds; matrix met laagste en nieuwste toegestane `mcp`. Besluit: 1.0 op `mcp` 1.x of eerst migreren naar 2.x (FastMCP wordt MCPServer).

**Prioriteit:** moet voor 1.0 · **Omvang:** M–L · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [3.7] Kennis uit Python naar data-bestanden

- Labels: v1.0, thema:robuustheid, prio:zou, omvang:L
- Milestone: v1.0.0-rc

**Werkpakket 3.7**, thema 3: Technische robuustheid en performance.

Splits `semantics.py` (één groot Python-bestand) in bestanden per topic met een vast schema (bijvoorbeeld YAML of Markdown met frontmatter) en schema-test. Beter te reviewen door RCE-domeinexperts en past bij het eigen principe “zo min mogelijk hardgecodeerde kennis”.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 4 (kennis met datum in de code veroudert)

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** L · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [4.1] Besluit over publieke toegang

- Labels: v1.0, thema:security, prio:moet, omvang:M, besluit
- Milestone: v0.9.0

**Werkpakket 4.1**, thema 4: Security en hosting.

Nu anoniem en zonder limiet. De server is read-only op publieke bronnen, maar kan zware queries (tot 60–120 s) naar de RCE-endpoints doorgeven. Opties: rate limiting aan de rand, optionele API-key, Host/Origin-allowlist.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 7 (gehoste server zonder toegangs- of belastingsbeperking)

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [4.2] DNS-rebinding-bescherming weer aan

- Labels: v1.0, thema:security, prio:zou, omvang:S
- Milestone: v0.9.0

**Werkpakket 4.2**, thema 4: Security en hosting.

`TransportSecuritySettings` ondersteunt `allowed_hosts` en `allowed_origins`: zet alleen het eigen domein toe in plaats van de bescherming uit te zetten.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 7 (gehoste server zonder toegangs- of belastingsbeperking)

**Hangt samen met:** WP 4.1

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** S · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [4.3] Container hardenen

- Labels: v1.0, thema:security, prio:zou, omvang:S
- Milestone: v0.9.0

**Werkpakket 4.3**, thema 4: Security en hosting.

Niet-root gebruiker, `.dockerignore`, `HEALTHCHECK`, vastgepinde basisimage, kwetsbaarhedenscan (pip-audit of Trivy) in CI.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 7 (gehoste server zonder toegangs- of belastingsbeperking)

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** S · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [4.4] Observability

- Labels: v1.0, thema:security, prio:zou, omvang:M
- Milestone: v1.0.0-rc

**Werkpakket 4.4**, thema 4: Security en hosting.

Gestructureerde logs met request-id, tellers per tool (aantal, duur, foutcode, fallback-percentage), uptime-monitoring met alarm, en een beleid voor wat gelogd mag worden. Raakt de open privacyvraag uit de achtergrondnotitie.

**Hangt samen met:** WP 4.1

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [4.5] `SECURITY.md` en meldroute

- Labels: v1.0, thema:security, prio:moet, omvang:S
- Milestone: v0.8.0

**Werkpakket 4.5**, thema 4: Security en hosting.

Hoe meld je een kwetsbaarheid, wat is de reactietijd; Dependabot security updates en secret scanning aan.

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [4.6] Dreigingsmodel in één pagina

- Labels: v1.0, thema:security, prio:kan, omvang:S
- Milestone: v1.0.0-rc

**Werkpakket 4.6**, thema 4: Security en hosting.

Beschrijf o.a. dat tekst uit de bron (labels, omschrijvingen) als ongecontroleerde tekst bij het model terugkomt (prompt-injectie via data) en dat alle tools read-only zijn.

**Prioriteit:** kan voor 1.0 · **Omvang:** S · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [5.1] Releaseproces

- Labels: v1.0, thema:release, prio:moet, omvang:M
- Milestone: v0.7.0

**Werkpakket 5.1**, thema 5: Release, packaging en CI.

Vaste regels voor branches en tags (nu ca. 16 oude branches naast `main`; v0.6.1 zonder tag), één `CHANGELOG.md` in plaats van losse notes per versie, GitHub Releases per tag. Bepaal ook wat er met v0.6.1 gebeurt (alsnog taggen of opgaan in 0.7.0).

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 8 (geen release- en publicatieproces)

**Prioriteit:** moet voor 1.0 · **Omvang:** S–M · **Fase:** 0.7

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [5.2] Publicatie

- Labels: v1.0, thema:release, prio:zou, omvang:M
- Milestone: v1.0.0-rc

**Werkpakket 5.2**, thema 5: Release, packaging en CI.

PyPI (trusted publishing) zodat `uvx rce-cho-mcp` werkt; container-image op GHCR; vermelding in een MCP-registry; eventueel een installeerbare bundel voor Claude Desktop. Werk bij 1.0 de `pyproject.toml` bij: omschrijving noemt nog één endpoint, auteur alleen “Joop”, classifier Development Status.

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [5.3] CI uitbreiden

- Labels: v1.0, thema:release, prio:zou, omvang:M
- Milestone: v0.9.0

**Werkpakket 5.3**, thema 5: Release, packaging en CI.

Windows en macOS in de matrix, `python -m build` en `twine check`, coverage, typecontrole, de nachtelijke live-suite (2.1) en een linkcheck op de docs.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 12 (testdekking heeft gaten)

**Hangt samen met:** WP 2.1

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [6.1] Eén bron van waarheid

- Labels: v1.0, thema:documentatie, prio:zou, omvang:M
- Milestone: v0.9.0

**Werkpakket 6.1**, thema 6: Documentatie.

Genereer de toolreferentie en de topiclijst uit de code (script dat README- en CAPABILITIES-tabellen vult). Nu moet elke wijziging op vier plekken worden doorgevoerd.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 10 (documentatie niet consistent met de code)

**Hangt samen met:** WP 1.1

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [6.2] Inconsistenties herstellen

- Labels: v1.0, thema:documentatie, prio:moet, omvang:S
- Milestone: v0.7.0

**Werkpakket 6.2**, thema 6: Documentatie.

Zie Bijlage A. Per 28-11-2026 grotendeels hersteld; open blijven de omschrijving in `pyproject.toml` en de release-administratie (tags, notes).

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.7

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [6.3] Gebruikersdocumentatie voor 1.0

- Labels: v1.0, thema:documentatie, prio:moet, omvang:M
- Milestone: v1.0.0-rc

**Werkpakket 6.3**, thema 6: Documentatie.

Quickstart per client (Claude Desktop, Claude Code, ChatGPT, LM Studio, Cursor), gebruik van de gehoste variant met publieke URL, voorbeeldvragen uit de benchmarks, probleemoplossing, en een eerlijke pagina over beperkingen en wat je zelf moet controleren.

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [6.4] Architectuurdocument actualiseren

- Labels: v1.0, thema:documentatie, prio:moet, omvang:S
- Milestone: v0.8.0

**Werkpakket 6.4**, thema 6: Documentatie.

Vervang roadmap 0.3 en 0.4 door de 1.0-criteria uit hoofdstuk 2, verwijder de verwijzing naar de verdwenen planner, voeg `routing.py` en `references.py` en alle vijf datasets toe. De systeembeschrijving kan als basis dienen.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 10 (documentatie niet consistent met de code)

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [6.5] Referentie-client

- Labels: v1.0, thema:documentatie, prio:kan, omvang:S
- Milestone: v1.0.0-rc

**Werkpakket 6.5**, thema 6: Documentatie.

Onderhouden en testen, of verwijderen. Nu een klein, nergens getest voorbeeld dat bij de oude benchmark-opzet hoort.

**Prioriteit:** kan voor 1.0 · **Omvang:** S · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [6.6] Beheerhoofdstuk invullen

- Labels: v1.0, thema:documentatie, prio:moet, omvang:M
- Milestone: v1.0.0-rc

**Werkpakket 6.6**, thema 6: Documentatie.

§10 “Beheer en randvoorwaarden” van de achtergrondnotitie (repository, licentie, eigenaar, status, bijdragen, versiebeheer). Volgt uit thema 7.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 9 (beheer en governance niet vastgelegd)

**Hangt samen met:** WP 7.1, WP 7.2, WP 7.3, WP 7.4, WP 7.5

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [7.1] Eigenaar, status, bus-factor

- Labels: v1.0, thema:governance, prio:moet, omvang:M
- Milestone: v1.0.0-rc

**Werkpakket 7.1**, thema 7: Beheer en governance.

Wie beheert de MCP, de tools, wijzigingen? Prototype, pilot of productie? Nu staat de repository op een persoonlijk account en komen vrijwel alle commits van één persoon. Overweeg een organisatie-account, een tweede beheerder, branch protection en `CODEOWNERS`.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 9 (beheer en governance niet vastgelegd)

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [7.2] Relatie met de RCE

- Labels: v1.0, thema:governance, prio:moet, omvang:L, besluit
- Milestone: v1.0.0-rc

**Werkpakket 7.2**, thema 7: Beheer en governance.

Het project meldt overal “niet geaffilieerd met de RCE”, terwijl de interpretatieregels met de RCE zijn afgestemd en collega’s het gebruiken. Besluit of het een community-project blijft of een door de RCE gedragen product wordt. Dit bepaalt hosting, naam, disclaimer en support.

**Prioriteit:** moet voor 1.0 · **Omvang:** L · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [7.3] Afspraak over bronwijzigingen

- Labels: v1.0, thema:governance, prio:moet, omvang:L
- Milestone: v1.0.0-rc

**Werkpakket 7.3**, thema 7: Beheer en governance.

De hermodellering van Afbeeldingen (november 2026) maakte een bestaand pad stil leeg. Maak afspraken met de beheerders van de LDV: aankondiging van modelwijzigingen, een changelog of testomgeving, en een aanspreekpunt. Koppel aan de live-suite (2.1).

**Hangt samen met:** WP 2.1

**Prioriteit:** moet voor 1.0 · **Omvang:** L · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [7.4] Beschikbaarheid en support

- Labels: v1.0, thema:governance, prio:moet, omvang:M
- Milestone: v1.0.0-rc

**Werkpakket 7.4**, thema 7: Beheer en governance.

Formuleer een haalbaar doel (bijvoorbeeld “best effort”), onderhoudsvenster, supportkanaal en reactietermijn. Het is een afhankelijkheidsketen: de MCP is niet beschikbaarder dan de LDV-endpoints en Render.

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [7.5] Gebruiksvoorwaarden en beslisinformatie

- Labels: v1.0, thema:governance, prio:moet, omvang:M
- Milestone: v1.0.0-rc

**Werkpakket 7.5**, thema 7: Beheer en governance.

Welke resultaten mogen als beslisinformatie dienen? Verplicht vermelden van het formele standpunt; attributie en licenties van bronnen (bijvoorbeeld de Beeldbank, overwegend CC BY-SA); privacy van gelogde vragen.

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [7.6] Projectbestanden

- Labels: v1.0, thema:governance, prio:moet, omvang:S
- Milestone: v0.8.0

**Werkpakket 7.6**, thema 7: Beheer en governance.

`SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, issue- en PR-templates, `CODEOWNERS`.

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

### [7.7] Backlog en opruiming

- Labels: v1.0, thema:governance, prio:zou, omvang:S
- Milestone: v0.7.0

**Werkpakket 7.7**, thema 7: Beheer en governance.

Zet dit overzicht om in GitHub-issues met een milestone “1.0” (nu bestaat er één issue in totaal) en ruim oude branches op.

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** S · **Fase:** 0.7

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.

## Issues aanmaken

```powershell
gh auth status
./docs/v1.0-issues/create-issues.ps1            # proefrun: toont wat er zou gebeuren
./docs/v1.0-issues/create-issues.ps1 -Create    # maakt labels, milestones, 45 issues en 7 thema-issues aan
```

Het script maakt eerst de labels en milestones aan (bestaande worden overgeslagen) en daarna de issues. Aan het eind komen 7 thema-issues met een checklist van de bijbehorende issues. Draai het één keer: een tweede keer maakt dubbele issues.
