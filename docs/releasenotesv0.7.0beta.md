# rce-cho-mcp v0.7.0-beta

**Nederlands** | [English](#english)

---

## Nederlands

Highlights sinds `v0.6.1-beta`.

### Nieuw

- **Gemeentegeschiedenis als vijfde dataset.** De officiële gemeentegeschiedenis
  van Nederland vanaf 1812
  (`https://linkeddata.cultureelerfgoed.nl/rce/gemeentegeschiedenis`,
  opvolger van gemeentegeschiedenis.nl / ErfGeo; HG2 bestaat niet meer), in
  de PLATO-ontologie (`https://w3id.org/plato#`). Geteld op 2026-11-20:
  1.703 gemeenten, geschiedenis van 1812 tot en met 2021-01-01, en 3.247
  historische grensgeometrieën
  - Nieuwe tool `query_sparql_gemeentegeschiedenis` (in totaal 32 tools, was
    31): oprichting en opheffing van gemeenten, herindelingen, naamvarianten,
    CBS- en Amsterdam-codes, provincie en historische grenzen
  - Nieuw dataset-semantiektopic `gemeentegeschiedenis`, met het
    attestatiemodel, de herindelingsrelaties, de codes, de grenzen en de
    koppeling OWMS -> TOOI -> gemeentegeschiedenis. Elk voorbeeld daarin is
    uitgevoerd tegen het live endpoint
  - Ruimtelijke queries ("in welke gemeente lag dit punt in jaar X") werken
    met `geof:sfIntersects`. Die functie bestaat niet op het Speedy-endpoint
    van de dataset, dus een query met een `geof:`-functie wordt automatisch
    uitgevoerd op de Virtuoso-service van de dataset. Die service dient ook
    als terugval wanneer het Speedy-endpoint onbereikbaar is
  - `query_sparql` herkent de vier graphs van deze dataset en leidt zo'n
    query om, op dezelfde manier als voor Afbeeldingen en Bibliotheek
  - `graphs_list()`, `verwijzingen` en de verwijzingstabel in de README
    bevatten nu de dataset, haar graphs en beide endpoints

### Gewijzigd

- **Afbeeldingen: foto's worden nu gevonden via rijksmonumentnummer.** De
  Beeldbank-dataset is in november 2026 opnieuw gemodelleerd. Een foto wijst
  niet langer met `sdo:about` naar de rijksmonument-URI van het CHO-endpoint,
  maar naar een monumentknoop binnen de dataset zelf
  (`.../rce/afbeeldingen/id/monument/<uuid>`, type
  `sdo:LandmarksOrHistoricalBuildings`) die het nummer draagt als
  `sdo:identifier` -> `sdo:propertyID "rijksmonumentnummer"` / `sdo:value`.
  Het oude pad gaf nul resultaten zonder foutmelding. Gemeten op 2026-11-24 in
  graph `photos`: 324.175 foto's die naar een monumentknoop wijzen, 29.075
  monumentknopen, waarvan 28.548 een rijksmonumentnummer dragen
  - Topic `images` herschreven: één query op het rijksmonumentnummer in plaats
    van twee stappen via de CHO-URI, een geteste voorbeeldquery, meerdere
    nummers tegelijk met `VALUES`, en de opmerking dat `rijksmonumentnummer`
    op de monumentknoop staat en niet op de foto
  - Het alternatief via graph `image` op het CHO-endpoint is behouden, met het
    voorbehoud dat het veel minder monumenten en foto's dekt
  - De toolbeschrijvingen van `query_sparql_afbeeldingen` en `query_sparql` en
    de serverinstructies volgen het nieuwe pad
  - `validate_query` waarschuwt wanneer `sdo:about` een `cho-kennis`-URI als
    object heeft, direct of via een `VALUES`-lijst
- **Bibliotheek: topic `library` opnieuw gemeten tegen de vernieuwde dataset.**
  Geteld op 2026-11-24: 216.866 boeken (was 155.422) en 120.461 artikelen
  (was 26.265) in 4.961 tijdschriften (was 658)
  - Het tijdschrift van een artikel wordt nu gevonden met `sdo:isPartOf+`. De
    keten heeft geen vaste lengte (nummer -> jaargang -> tijdschrift voor
    44.320 artikelen, jaargang -> tijdschrift voor 68.447, direct voor 7.442),
    dus het vroegere driestappenpad miste bijna twee derde
  - Monumentkoppelingen zijn gegroeid tot 6.428 monumenten in `books` en 1.509
    in `article`, via hetzelfde soort monumentknoop als bij Afbeeldingen
  - De oude graph `.../graph/bib` bestaat niet meer; de waarschuwing over
    duplicaten zonder `GRAPH`-beperking is vervallen
  - Onderwerptermen: de catalogus schrijft ABR-termen als
    `.../term/id/abr/<uuid>` en een kleine groep als `.../term/id/rn/<uuid>`,
    terwijl de thesauri hetzelfde concept `.../abr/2/<uuid>` en
    `.../rn/2/<uuid>` noemen. Het topic legt nu de conversie uit; zonder die
    conversie levert een join voor labels niets op
  - Nieuw gedocumenteerde velden: `sdo:isbn`, `sdo:bookEdition`,
    `sdo:abstract`, `sdo:position`, `sdo:pagination`

### Bewust ongewijzigd

- `monumenten_in_gemeente()` telt opgeheven voorgangers nog steeds mee via de
  OWMS-graph op het CHO-endpoint. Gemeentegeschiedenis wordt daarvoor niet
  gebruikt: voor de herindelingen die er toe doen biedt die niets extra's (de
  eigen geschiedenis stopt op 2021-01-01; 2022 en 2023 staan alleen in de
  TOOI-graph), en het zou een afhankelijkheid tussen endpoints toevoegen. Het
  topic `gemeenten` verwijst nu naar Gemeentegeschiedenis voor de geschiedenis
  zelf en om per object te bepalen waar een gemeente die over meerdere
  opvolgers is verdeeld, terecht is gekomen

### Onderhoud

- `sparql.py`: de endpoint-terugvallus is nu een gedeelde
  `execute_with_fallback()`, gebruikt door het CHO-endpoint en door datasets
  met een eigen service
- Testsuite uitgebreid van 189 naar 204 tests

Niet geaffilieerd met de Rijksdienst voor het Cultureel Erfgoed.

---

## English

Highlights since `v0.6.1-beta`.

### New

- **Gemeentegeschiedenis as a fifth dataset.** The official municipal
  history of the Netherlands from 1812 onwards
  (`https://linkeddata.cultureelerfgoed.nl/rce/gemeentegeschiedenis`,
  successor to gemeentegeschiedenis.nl / ErfGeo; HG2 no longer exists), in
  the PLATO ontology (`https://w3id.org/plato#`). Counted on 2026-11-20:
  1,703 municipalities, history from 1812 through 2021-01-01, and 3,247
  historical boundary geometries
  - New tool `query_sparql_gemeentegeschiedenis` (32 tools in total, was
    31): creation and abolition of municipalities, mergers, name variants,
    CBS and Amsterdam codes, province, and historical boundaries
  - New dataset-semantics topic `gemeentegeschiedenis`, with the attestation
    model, the merger relations, the codes, the boundaries and the link
    OWMS -> TOOI -> gemeentegeschiedenis. Every example in it was run
    against the live endpoint
  - Spatial queries ("which municipality did this point lie in, in year
    X") work with `geof:sfIntersects`. That function does not exist on the
    dataset's Speedy endpoint, so a query using a `geof:` function is run on
    the dataset's Virtuoso service automatically. The service also serves as
    fallback when the Speedy endpoint is unreachable
  - `query_sparql` recognises the four graphs of this dataset and reroutes
    such a query, the same way it does for Afbeeldingen and Bibliotheek
  - `graphs_list()`, `verwijzingen` and the README reference table now
    include the dataset, its graphs and both endpoints

### Changed

- **Afbeeldingen: photos are now found by rijksmonumentnummer.** The
  Beeldbank dataset was remodelled in November 2026. A photo no longer
  points to the rijksmonument URI of the CHO endpoint with `sdo:about`, but
  to a monument node inside the dataset itself
  (`.../rce/afbeeldingen/id/monument/<uuid>`, type
  `sdo:LandmarksOrHistoricalBuildings`) that carries the number as
  `sdo:identifier` -> `sdo:propertyID "rijksmonumentnummer"` / `sdo:value`.
  The old path returned zero results without an error. Measured on
  2026-11-24 in graph `photos`: 324,175 photos pointing to a monument node,
  29,075 monument nodes of which 28,548 carry a rijksmonumentnummer
  - Topic `images` rewritten: one query on the rijksmonumentnummer instead
    of two steps via the CHO URI, a tested example query, several numbers
    at once with `VALUES`, and the note that `rijksmonumentnummer` sits on
    the monument node and not on the photo
  - The alternative via graph `image` on the CHO endpoint is kept, with the
    caveat that it covers far fewer monuments and photos
  - Tool descriptions of `query_sparql_afbeeldingen` and `query_sparql` and
    the server instructions follow the new path
  - `validate_query` warns when `sdo:about` has a `cho-kennis` URI as its
    object, directly or through a `VALUES` list
- **Bibliotheek: topic `library` re-measured against the renewed dataset.**
  Counted on 2026-11-24: 216,866 books (was 155,422) and 120,461 articles
  (was 26,265) in 4,961 periodicals (was 658)
  - The periodical of an article is now found with `sdo:isPartOf+`. The
    chain is not of fixed length (issue -> volume -> periodical for 44,320
    articles, volume -> periodical for 68,447, directly for 7,442), so the
    former three-step path missed almost two thirds
  - Monument links have grown to 6,428 monuments in `books` and 1,509 in
    `article`, through the same kind of monument node as in Afbeeldingen
  - The old graph `.../graph/bib` no longer exists; the warning about
    duplicates without a `GRAPH` restriction is gone
  - Subject terms: the catalogue writes ABR terms as
    `.../term/id/abr/<uuid>` and a small group as `.../term/id/rn/<uuid>`,
    while the thesauri name the same concept `.../abr/2/<uuid>` and
    `.../rn/2/<uuid>`. The topic now explains the conversion; without it a
    join for labels returns nothing
  - Newly documented fields: `sdo:isbn`, `sdo:bookEdition`, `sdo:abstract`,
    `sdo:position`, `sdo:pagination`

### Unchanged on purpose

- `monumenten_in_gemeente()` still counts abolished predecessors using the
  OWMS graph on the CHO endpoint. Gemeentegeschiedenis is not used for that:
  for the mergers that matter there it offers nothing extra (its own history
  stops at 2021-01-01; 2022 and 2023 are only in its TOOI graph), and it
  would add a cross-endpoint dependency. The `gemeenten` topic now points to
  Gemeentegeschiedenis for the history itself and for deciding, per object,
  where a municipality that was split over several successors ended up

### Housekeeping

- `sparql.py`: the endpoint fallback loop is now a shared
  `execute_with_fallback()`, used by the CHO endpoint and by datasets with
  their own service
- Test suite extended from 189 to 204 tests

Not affiliated with the Rijksdienst voor het Cultureel Erfgoed.
