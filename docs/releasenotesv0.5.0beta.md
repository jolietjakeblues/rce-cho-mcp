# rce-cho-mcp v0.5.0-beta

**Nederlands** | [English](#english)

---

## Nederlands

Highlights sinds `v0.2.0-beta`. Aanleiding was een gebruikersmelding dat
`monumenten_in_gemeente()` bij archeologische objecten stilzwijgend
terugviel op een onbetrouwbaar pad. Daarna volgde een volledige audit van de
codebase; dit overzicht beschrijft wat er is opgelost, niet alleen de
aanleidende bug.

- `monumenten_in_gemeente()`/`largest_by_area()`: `juridische_status`/
  `monument_aard` geven nu een expliciete foutmelding wanneer ze gecombineerd
  worden met een andere `class_name` dan `Rijksmonument` (deze properties
  bestaan alleen daar, volgens rdfs:domain) -- voorheen een stil leeg
  resultaat
- `monumenten_in_gemeente()` werkt nu betrouwbaar voor archeologische classes
  (`ArcheologischOnderzoeksgebied`, `Vondstlocatie`): de gedeelde naamopzoeking
  in `queries.py` probeert ook `ceo:heeftLocatieAanduiding`/`ceo:locatienaam`
  (het alleen voor Rijksmonument geldende `ceo:heeftNaam` is niet het enige
  naamgevingspad), en classes met een vrijwel lege gemeentekoppeling
  (`ArcheologischComplex`, `ArcheologischTerrein`, `Grondsporen`, `Vondsten`,
  `Complex`, `Gezicht`) krijgen nu een `waarschuwing`-veld met het beste
  alternatief in plaats van een stil leeg resultaat
- `percelen_via_spatial_join()`: 0-percelenresultaten opgelost voor gemeenten
  met diakritische tekens (bijv. Súdwest-Fryslân) -- de gemeentenaam wordt nu
  bepaald via een `skos:prefLabel`-SPARQL-opzoeking in plaats van uit de
  OWMS-URI-slug te worden gehaald; ook is de ontbrekende
  `@sparql_text_errors()`-decorator toegevoegd, zodat een endpointfout de tool
  niet meer laat crashen
- `validate_query()`/`validate_query_structured()`: een fout-positieve
  `ORDER BY` + `OPTIONAL` 504-waarschuwing opgelost op het door de tool zelf
  gedocumenteerde veilige tweetraps-subquerypatroon, een omzeiling van de
  domein-whitelist in de CONCAT-risicocheck (subdomein-/padtrucs) en een voor
  witruimte kwetsbare check op COUNT zonder alias
- `query_sparql_geojson()`/`wkt_to_geometry()`: ondersteuning toegevoegd voor
  `LINESTRING`/`MULTILINESTRING` -- het eigen gedocumenteerde voorbeeld van de
  `linies`-graph gaf voorheen altijd een lege FeatureCollection terug
- Verschillende verouderde of onjuiste numerieke beweringen die naar boven
  kwamen via `semantics_describe_topic()` gecorrigeerd (aantallen
  geometrie-triples, de verhouding CHOI/rijksmonumentnummer, aantallen
  insluitingen bij archeologie, een tegenstrijdigheid over GRAPH-beperking
  tussen de topics `functions` en `legal_status`/`monument_aard`) aan de hand
  van opnieuw geverifieerde live data, elk nu voorzien van een datum zodat
  toekomstige afwijkingen makkelijker te herkennen zijn
- `render.yaml` opgeschoond zodat het overeenkomt met de werkelijke
  Docker-gebaseerde deployment (voorheen beschreef het een ongebruikte
  Python-buildpack-configuratie)
- CI-workflow toegevoegd (`.github/workflows/ci.yml`): de testsuite draait nu
  bij elke push/PR op Python 3.11-3.14, plus een `ruff check .`-lintronde
- Alle 26 reeds bestaande `ruff`-bevindingen opgelost (importvolgorde, één
  ongebruikte import, regellengte) zodat lint aan CI kon worden toegevoegd
  zonder rood te beginnen; elke regelafbreking is gecontroleerd tegen de
  oorspronkelijke tekst om vast te stellen dat er geen stringinhoud is
  veranderd, alleen de broncode-opmaak
- Een projectlogo (`docs/logo.svg`) en statusbadges (Python-versie, licentie,
  betastatus, CI) toegevoegd aan de README
- README, CAPABILITIES.md, architecture.md en CLAUDE_DESKTOP.md bijgewerkt
  naar het bovenstaande -- de laatste corrigeerde ook een verouderde bewering
  dat remote HTTP-deployment een toekomstige functie was; die draait al sinds
  vóór deze release op Render

Niet geaffilieerd met de Rijksdienst voor het Cultureel Erfgoed.

### rce-cho-mcp v0.2.0-beta

Betarelease. Highlights sinds `v0.1.0-alpha` (37 commits):

- POST-gebaseerde SPARQL-uitvoering (lost HTTP 431 op bij grote `VALUES`-clausules)
- "Speedy" (standaardconform SPARQL 1.1) is nu het standaardendpoint, met automatische terugval op "Virtuoso" bij een verbindingsfout of een 502/503/504
- Nieuwe dataset-semantiektopics: `addresses` (BAG-adrespad) en registratienummer-identifiers (`rijksmonumentnummer`, `complexnummer`, `gezichtsnummer`, `werelderfgoednummer`)
- Graphregister geünificeerd, zodat elke graph uit `graphs_list()` bruikbaar is in `resolve_concept_label()`
- GeoJSON-export (`query_sparql_geojson`) en RD New <-> WGS84-coördinatenconversie (`convert_rd_to_wgs84`)
- Validatorchecks voor `ORDER BY` + `OPTIONAL`-timeouts, cartesische producten door meerwaardige `OPTIONAL`s, filters op stringliteralen zonder aanhalingstekens en onveilige filters op labels met taaltag
- Documentatie (README, CAPABILITIES.md, architecture.md) weer in lijn gebracht met de werkelijke toolset en modulestructuur

Niet geaffilieerd met de Rijksdienst voor het Cultureel Erfgoed.

---

## English

Highlights since `v0.2.0-beta`. Prompted by a user report that
`monumenten_in_gemeente()` silently fell back to an unreliable path for
archaeological objects. A full audit of the codebase followed; this lists
what was fixed, not just the triggering bug.

- `monumenten_in_gemeente()`/`largest_by_area()`: `juridische_status`/
  `monument_aard` now raise an explicit error when combined with a
  `class_name` other than `Rijksmonument` (these properties only exist
  there, rdfs:domain-wise) -- previously a silent empty result
- `monumenten_in_gemeente()` now works reliably for archaeological classes
  (`ArcheologischOnderzoeksgebied`, `Vondstlocatie`): the shared name lookup
  in `queries.py` also tries `ceo:heeftLocatieAanduiding`/`ceo:locatienaam`
  (Rijksmonument-only `ceo:heeftNaam` isn't the only naming path), and
  classes with a near-empty municipality link (`ArcheologischComplex`,
  `ArcheologischTerrein`, `Grondsporen`, `Vondsten`, `Complex`, `Gezicht`)
  now get a `waarschuwing` field with the best alternative instead of a
  silent empty result
- `percelen_via_spatial_join()`: fixed 0-parcel results for municipalities
  with diacritics (e.g. Súdwest-Fryslân) -- the municipality name is now
  resolved via a `skos:prefLabel` SPARQL lookup instead of parsed out of
  the OWMS URI slug; also added the missing `@sparql_text_errors()`
  decorator so an endpoint error no longer crashes the tool
- `validate_query()`/`validate_query_structured()`: fixed a false-positive
  `ORDER BY` + `OPTIONAL` 504 warning on the tool's own documented safe
  two-stage subquery pattern, a domain-whitelist bypass in the CONCAT-risk
  check (subdomain/path tricks), and a whitespace-fragile unaliased-COUNT
  check
- `query_sparql_geojson()`/`wkt_to_geometry()`: added `LINESTRING`/
  `MULTILINESTRING` support -- the `linies` graph's own documented example
  previously always returned an empty FeatureCollection
- Corrected several stale or incorrect numeric claims surfaced by
  `semantics_describe_topic()` (geometry triple counts, the CHOI/
  rijksmonumentnummer ratio, archaeology containment counts, a
  GRAPH-restriction contradiction between the `functions` and
  `legal_status`/`monument_aard` topics) against freshly re-verified live
  data, each now dated so future drift is easier to spot
- `render.yaml` cleaned up to match the actual Docker-based deployment
  (it previously described an unused Python buildpack config)
- Added a CI workflow (`.github/workflows/ci.yml`): the test suite now runs
  on every push/PR across Python 3.11-3.14, plus a `ruff check .` lint pass
- Fixed all 26 pre-existing `ruff` findings (import ordering, one unused
  import, line-length) so lint could be added to CI without starting red;
  every line-wrap was verified against the original text to confirm no
  string content changed, only source formatting
- Added a project logo (`docs/logo.svg`) and status badges (Python version,
  license, beta status, CI) to the README
- README, CAPABILITIES.md, architecture.md and CLAUDE_DESKTOP.md updated to
  reflect the above -- the last one also corrected a stale claim that
  remote HTTP deployment was a future feature; it has been live on Render
  since before this release

Not affiliated with the Rijksdienst voor het Cultureel Erfgoed.

### rce-cho-mcp v0.2.0-beta

Beta release. Highlights since `v0.1.0-alpha` (37 commits):

- POST-based SPARQL execution (fixes HTTP 431 on large `VALUES` clauses)
- "Speedy" (standards-compliant SPARQL 1.1) is now the default endpoint, with automatic fallback to "Virtuoso" on connection failure or a 502/503/504
- New dataset-semantics topics: `addresses` (BAG address path) and registration-number identifiers (`rijksmonumentnummer`, `complexnummer`, `gezichtsnummer`, `werelderfgoednummer`)
- Unified the graph registry so every graph from `graphs_list()` is usable in `resolve_concept_label()`
- GeoJSON export (`query_sparql_geojson`) and RD New <-> WGS84 coordinate conversion (`convert_rd_to_wgs84`)
- Validator checks for `ORDER BY` + `OPTIONAL` timeouts, multi-valued `OPTIONAL` cartesian products, unquoted string-literal filters, and unsafe language-tagged label filters
- Documentation (README, CAPABILITIES.md, architecture.md) brought back in sync with the actual tool set and module layout

Not affiliated with the Rijksdienst voor het Cultureel Erfgoed.
