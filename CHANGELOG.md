# Changelog

**Nederlands** | [English](#english)

---

## Nederlands

Alle noemenswaardige wijzigingen per versie, nieuwste bovenaan. Dit is een overzicht: de volledige releasenotes staan in `docs/releasenotesv*.md` en bij elke release op GitHub. Het project is in beta; het contract (toolnamen, parameters, foutcodes) kan tot 1.0 nog wijzigen. De afspraken over versies, tags en releases staan in [CONTRIBUTING.md](CONTRIBUTING.md).

### 0.7.0-beta (2026-11-28)

- Nieuw: Gemeentegeschiedenis als vijfde dataset, met de tool `query_sparql_gemeentegeschiedenis` (32 tools).
- Gewijzigd: Afbeeldingen zoekt foto's op rijksmonumentnummer (hermodellering van november 2026); Bibliotheek opnieuw gemeten; `validate_query` waarschuwt voor `sdo:about` met een `cho-kennis`-URI.
- Intern: gedeelde `execute_with_fallback()`.
- Documentatie: alle Markdown-documentatie Nederlands en Engels; nieuw `SECURITY.md`, `CONTRIBUTING.md`, issue- en pull-request-templates en `CODEOWNERS`; benchmarks live nagerekend.
- Project: omschrijving, auteur en beheerders in `pyproject.toml`. 204 tests.
- Notes: [docs/releasenotesv0.7.0beta.md](docs/releasenotesv0.7.0beta.md)

### 0.6.1-beta (2026-11-18)

- Opgelost: `query_sparql`, `query_sparql_json` en `query_sparql_geojson` sturen een query met een graph van Afbeeldingen, Bibliotheek of MASS automatisch naar het juiste endpoint. Daarvoor kreeg zo'n query op het CHO-endpoint stil 0 resultaten.
- Nieuw: foutcode `MIXED_ENDPOINTS` voor een query die graphs van verschillende endpoints combineert of `SERVICE` naar een ander RCE-endpoint gebruikt.
- Notes: [docs/releasenotesv0.6.1beta.md](docs/releasenotesv0.6.1beta.md)

### 0.6.0-beta (2026-11-17)

- Nieuw: de datasets Afbeeldingen en Bibliotheek met `query_sparql_afbeeldingen` en `query_sparql_bibliotheek`; de tool en resource `verwijzingen` (31 tools).
- Nieuw: de vaste regel over het formeel standpunt (`ceo:formeelStandpunt`), met een uitzondering voor de archeologische classes.
- Notes: [docs/releasenotesv0.6.0beta.md](docs/releasenotesv0.6.0beta.md)

### 0.5.0-beta (2026-11-06)

- Audit na een gebruikersmelding: expliciete foutmeldingen bij juridische status of monumentaard op een andere class dan `Rijksmonument`, betrouwbaarder archeologie, een fix voor gemeentenamen met diakritische tekens in `percelen_via_spatial_join`, en validatorfixes.
- Nieuw sinds 0.2: tools voor gemeenten, oppervlakte en de spatial join met het Kadaster. Verder: CI-workflow (`ruff` en `pytest`, Python 3.11 t/m 3.14), 26 `ruff`-bevindingen opgelost, projectlogo en statusbadges, documentatie bijgewerkt.
- Notes: [docs/releasenotesv0.5.0beta.md](docs/releasenotesv0.5.0beta.md)

### 0.2.1-beta (2026-07-22)

- Her-uitgave met releasenotes als "eerste publieke beta"; functioneel een samenvatting van de functies uit 0.2.0.

### 0.2.0-beta (2026-07-07)

- POST in plaats van GET voor SPARQL (lost HTTP 431 bij grote `VALUES`-lijsten op); "Speedy" als standaard-endpoint met automatische terugval op "Virtuoso".
- Nieuw: de topics `addresses` en `identifiers`; één graph-registry; `query_sparql_geojson` en `convert_rd_to_wgs84`; extra validatorcontroles.

### 0.1.0-alpha (2026-06-26)

- Eerste MCP-server: basisontologie, basisvalidator en query-uitvoering. Alleen een tag, geen GitHub-release.

---

## English

All notable changes per version, newest first. This is an overview: the full release notes are in `docs/releasenotesv*.md` and with each release on GitHub. The project is in beta; the contract (tool names, parameters, error codes) may still change until 1.0. The rules for versions, tags and releases are in [CONTRIBUTING.md](CONTRIBUTING.md).

### 0.7.0-beta (2026-11-28)

- New: Gemeentegeschiedenis (municipal history) as the fifth dataset, with the tool `query_sparql_gemeentegeschiedenis` (32 tools).
- Changed: Afbeeldingen (image library) finds photos by rijksmonumentnummer (remodelling of November 2026); Bibliotheek (library) re-measured; `validate_query` warns about `sdo:about` with a `cho-kennis` URI.
- Internal: shared `execute_with_fallback()`.
- Documentation: all Markdown documentation in Dutch and English; new `SECURITY.md`, `CONTRIBUTING.md`, issue and pull request templates and `CODEOWNERS`; benchmarks re-counted live.
- Project: description, author and maintainers in `pyproject.toml`. 204 tests.
- Notes: [docs/releasenotesv0.7.0beta.md](docs/releasenotesv0.7.0beta.md)

### 0.6.1-beta (2026-11-18)

- Fixed: `query_sparql`, `query_sparql_json` and `query_sparql_geojson` automatically send a query with a graph of Afbeeldingen, Bibliotheek or MASS to the right endpoint. Before, such a query silently returned 0 results on the CHO endpoint.
- New: error code `MIXED_ENDPOINTS` for a query that combines graphs of different endpoints or uses `SERVICE` to another RCE endpoint.
- Notes: [docs/releasenotesv0.6.1beta.md](docs/releasenotesv0.6.1beta.md)

### 0.6.0-beta (2026-11-17)

- New: the Afbeeldingen and Bibliotheek datasets with `query_sparql_afbeeldingen` and `query_sparql_bibliotheek`; the tool and resource `verwijzingen` (31 tools).
- New: the fixed rule on formal position (`ceo:formeelStandpunt`), with an exception for the archaeological classes.
- Notes: [docs/releasenotesv0.6.0beta.md](docs/releasenotesv0.6.0beta.md)

### 0.5.0-beta (2026-11-06)

- Audit after a user report: explicit errors for legal status or monument aard on a class other than `Rijksmonument`, more reliable archaeology, a fix for municipality names with diacritics in `percelen_via_spatial_join`, and validator fixes.
- New since 0.2: tools for municipalities, area and the spatial join with the Kadaster. Also: CI workflow (`ruff` and `pytest`, Python 3.11 to 3.14), 26 `ruff` findings fixed, project logo and status badges, documentation updated.
- Notes: [docs/releasenotesv0.5.0beta.md](docs/releasenotesv0.5.0beta.md)

### 0.2.1-beta (2026-07-22)

- Re-release with release notes presented as the "first public beta"; functionally a summary of the features from 0.2.0.

### 0.2.0-beta (2026-07-07)

- POST instead of GET for SPARQL (fixes HTTP 431 on large `VALUES` lists); "Speedy" as the default endpoint with automatic fallback to "Virtuoso".
- New: the topics `addresses` and `identifiers`; one graph registry; `query_sparql_geojson` and `convert_rd_to_wgs84`; extra validator checks.

### 0.1.0-alpha (2026-06-26)

- First MCP server: basic ontology, basic validator and query execution. A tag only, no GitHub release.
