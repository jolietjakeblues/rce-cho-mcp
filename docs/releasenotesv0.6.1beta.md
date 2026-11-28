# rce-cho-mcp v0.6.1-beta

**Nederlands** | [English](#english)

---

## Nederlands

Bugfixrelease bovenop `v0.6.0-beta`.

### Opgelost

- **`query_sparql` kon de data van Afbeeldingen en Bibliotheek niet bereiken.**
  Een query met een `GRAPH`-clause op
  `.../rce/afbeeldingen/graphs/photos`, `.../rce/bibliotheek/graphs/books`
  of `.../rce/bibliotheek/graphs/article` werd naar het CHO-endpoint gestuurd,
  waar die graphs niet bestaan. Het endpoint meldt daarvoor geen fout, maar
  geeft stilzwijgend 0 rijen terug (`ASK`: false). In een client waar het
  model de speciale tools `query_sparql_afbeeldingen` /
  `query_sparql_bibliotheek` niet gebruikte, was de data daardoor
  onbereikbaar, en viel het model terug op SERVICE-federatie, die tussen
  deze endpoints faalt
  - `query_sparql`, `query_sparql_json` en `query_sparql_geojson` kijken nu
    naar de graph-IRI's in de query (`GRAPH`, `FROM`, `FROM NAMED`) en voeren
    de query uit op het endpoint waartoe die graphs behoren (Afbeeldingen,
    Bibliotheek of MASS). Het resultaat vermeldt dat de query is omgeleid. Een
    query zonder zo'n graph gedraagt zich precies als voorheen
  - Een query die graphs van verschillende endpoints combineert, of die
    `SERVICE` naar een ander RCE-endpoint gebruikt, geeft nu een duidelijke
    `MIXED_ENDPOINTS`-melding met het tweestapsalternatief (eerst CHO, dan een
    `VALUES`-lijst op de andere dataset) in plaats van stilzwijgend niets
    terug te geven
  - De serverinstructies, `graphs_list()` en de topics `images` en `library`
    vermelden nu dat `query_sparql` plus de `GRAPH`-clause een geldige route
    is, en dat deze data nooit "onbereikbaar" is

### Gewijzigd

- Topic `library`: plaatsnamen in de catalogus hebben vaak een achtervoegsel
  tussen haakjes, bijv. `Amersfoort (stad)` (421 boeken, 239 artikelen) en
  `Amersfoort (gemeente)`; een exacte match op `Amersfoort` geeft 0. Het topic
  zegt nu dat je moet matchen met `STRSTARTS`/`CONTAINS`, en documenteert het
  tweestappenrecept voor "literatuur over de monumenten van gemeente X"
  (geverifieerd voor Amersfoort: 45 van de 460 actieve rijksmonumenten hebben
  minstens één titel, 57 unieke titels)

### Ook in deze release

- De tool `verwijzingen`, de resource `rce-cho://verwijzingen` en de
  README-sectie met verwijzingen naar de LDV en de CEO-ontologie (issue #29)
  zijn gemerged na de tag `v0.6.0-beta` en worden hier voor het eerst
  uitgebracht

### Onderhoud

- Testsuite uitgebreid van 170 naar 189 tests (endpoint-routering, gemengde
  endpoints, SERVICE-federatie)

Niet geaffilieerd met de Rijksdienst voor het Cultureel Erfgoed.

---

## English

Fix release on top of `v0.6.0-beta`.

### Fixed

- **`query_sparql` could not reach the Afbeeldingen and Bibliotheek data.**
  A query with a `GRAPH` clause on
  `.../rce/afbeeldingen/graphs/photos`, `.../rce/bibliotheek/graphs/books`
  or `.../rce/bibliotheek/graphs/article` was sent to the CHO endpoint,
  where those graphs do not exist. The endpoint does not report an error
  for that, it silently returns 0 rows (`ASK`: false). In a client where the
  model did not use the dedicated tools `query_sparql_afbeeldingen` /
  `query_sparql_bibliotheek`, the data was therefore unreachable, and the
  model fell back on SERVICE federation, which fails between these
  endpoints
  - `query_sparql`, `query_sparql_json` and `query_sparql_geojson` now look
    at the graph IRIs in the query (`GRAPH`, `FROM`, `FROM NAMED`) and run
    the query on the endpoint those graphs belong to (Afbeeldingen,
    Bibliotheek or MASS). The result states that the query was rerouted. A
    query without such a graph behaves exactly as before
  - A query that combines graphs of different endpoints, or that uses
    `SERVICE` to another RCE endpoint, now returns a clear
    `MIXED_ENDPOINTS` message with the two-step alternative (first CHO, then
    a `VALUES` list on the other dataset) instead of silently returning
    nothing
  - The server instructions, `graphs_list()` and the `images` and `library`
    topics now say that `query_sparql` plus the `GRAPH` clause is a valid
    route, and that this data is never "unreachable"

### Changed

- `library` topic: place names in the catalogue often carry a suffix in
  brackets, e.g. `Amersfoort (stad)` (421 books, 239 articles) and
  `Amersfoort (gemeente)`; an exact match on `Amersfoort` returns 0. The
  topic now says to match with `STRSTARTS`/`CONTAINS`, and documents the
  two-step recipe for "literature on the monuments of municipality X"
  (verified for Amersfoort: 45 of 460 active rijksmonumenten have at least
  one title, 57 unique titles)

### Also in this release

- The `verwijzingen` tool, the `rce-cho://verwijzingen` resource and the
  README section with references to the LDV and the CEO ontology (issue
  #29) were merged after the `v0.6.0-beta` tag and are first released here

### Housekeeping

- Test suite extended from 170 to 189 tests (endpoint routing, mixed
  endpoints, SERVICE federation)

Not affiliated with the Rijksdienst voor het Cultureel Erfgoed.
