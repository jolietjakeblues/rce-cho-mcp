# rce-cho-mcp v0.6.0-beta

**Nederlands** | [English](#english)

---

## Nederlands

Highlights sinds `v0.5.0-beta`. Aanleiding was feedback van RCE-collega's na
een demonstratie van de connector (2026-11-17). Elk cijfer hieronder is op
die datum geteld tegen de live endpoints.

### Nieuw

- Twee nieuwe tools voor aparte RCE-datasets, elk met een eigen endpoint en
  schema.org-vocabulaire (samen met `verwijzingen` hieronder: in totaal 31
  tools, was 28):
  - `query_sparql_afbeeldingen` -- de RCE-Beeldbank,
    graph `.../rce/afbeeldingen/graphs/photos`: 565.170 foto's en tekeningen
    met afbeeldings-URL's, vervaardiger, datum, plaats, licentie en een
    koppeling naar rijksmonumenten via `sdo:about`
  - `query_sparql_bibliotheek` -- de catalogus van de RCE-bibliotheek, graphs
    `.../rce/bibliotheek/graphs/books` (155.422 boeken) en
    `.../graphs/article` (26.265 tijdschriftartikelen), doorzoekbaar op
    CHT/ABR-onderwerp, plaats of rijksmonumentnummer
- Nieuwe tool `verwijzingen` en resource `rce-cho://verwijzingen`: verwijzingen
  naar de RCE Linked Data Voorziening (frontend, SPARQL-editor en
  SPARQL-endpoint per dataset) en naar de CEO-ontologie (ontologie-URI,
  namespace, het bronbestand `CEO_RCE.ttl` en de versie van de meegeleverde
  kopie). Dezelfde verwijzingen staan in een nieuwe README-sectie (issue #29)
- Vier nieuwe dataset-semantiektopics: `images`, `library`,
  `formeel_standpunt` en `gemeenten`
- `graphs_list()` toont nu ook de graphs van deze twee datasets, in een aparte
  sectie, omdat ze niet bestaan op het CHO-endpoint en niet geldig zijn als
  `graph_name` in `resolve_concept_label()`

### Gewijzigd gedrag

- **Formeel standpunt (`ceo:formeelStandpunt`).** Kennisregistraties
  (omschrijving, type, gebeurtenis/datering, stijl en cultuur, materiaal)
  dragen deze boolean. Standaard wordt alleen kennis met `true` getoond;
  `false` alleen op uitdrukkelijk verzoek en dan als zodanig gelabeld. De
  regel maakt deel uit van de serverinstructies en de beschrijving van
  `query_sparql`, en `validate_query()`/`validate_query_structured()`
  waarschuwen wanneer een query een gemengd kennispad gebruikt
  (`ceo:heeftOmschrijving`, `ceo:heeftType`, `ceo:heeftGebeurtenis`,
  `ceo:heeftStijlEnCultuur`, `ceo:heeftMateriaal`,
  `ceo:heeftKennisregistratie`) zonder deze boolean
  - Uitzondering, bevestigd door de RCE: voor de archeologische classes
    `ArcheologischOnderzoeksgebied`, `Vondstlocatie`, `Vondsten`,
    `Grondsporen`, `ArcheologischTerrein` en `ArcheologischComplex` heeft de
    boolean geen betekenis. Daar filtert de connector er niet op, toont de
    kennis zoals die is, en zwijgt de validator
  - De regel geldt nog wel voor rijksmonumenten (inclusief archeologische,
    die `ceo:Rijksmonument`-objecten zijn), complexen, beschermde
    stadsgezichten en werelderfgoed
- **Gemeentelijke herindelingen.** `ceo:heeftGemeente` (OWMS) is na
  gemeentelijke herindelingen niet volledig bijgewerkt: er wordt nog naar 61
  opgeheven gemeenten verwezen. Alle 448 actieve rijksmonumenten van Voorne
  aan Zee zijn gekoppeld aan de voorganger Westvoorne (Voorne aan Zee zelf gaf
  0), 617 van de lijst afgevoerde objecten staan nog op 58 opgeheven
  gemeenten, en archeologie is niet bijgewerkt voor de herindelingen van 2021
  tot en met 2023
  - `monumenten_in_gemeente()` heeft een nieuwe parameter
    `inclusief_voorgangers` (standaard `True`): volledig opgegane voorgangers
    worden meegeteld, met een uitsplitsing per gemeente. Een voorganger die
    over meerdere gemeenten is verdeeld (bijv. Haaren) wordt nooit
    automatisch meegeteld, maar apart gemeld
  - `resolve_gemeente()` meldt nu ook of een gemeente is opgeheven
    (einddatum en opvolger) en toont de URI's van haar voorgangers
  - `percelen_via_spatial_join()` vertaalt een opgeheven gemeente naar haar
    huidige opvolger voordat het de Kadaster KKG bevraagt, die alleen huidige
    gemeenten kent -- voorheen een stil resultaat van 0 percelen
  - Beperking: de OWMS- en TOOI-graphs lopen tot en met de herindeling van
    2023-01-01; latere herindelingen worden niet herkend

### Documentatie van de data

- **Archis2-nummers.** Het topic `archaeology` en de serverinstructies
  vermelden nu dat Archis2-nummers (inclusief
  `ceo:archis2Vondstmeldingsnummer`) niet meer worden uitgegeven. Ze bestaan
  alleen op registraties uit de Archis2-tijd: 41.132 van de 41.514 objecten
  met een `archis2Vondstmeldingsnummer` hebben registratiedatum 2016 (de
  conversie), en in 2023 of 2024 is er geen enkele bijgekomen. Ze zijn
  geschikt om een bestaand oud nummer op te zoeken, niet om "alle" meldingen
  te selecteren of te tellen. De periode is afgeleid van
  `ceo:registratiedatum`; de exacte datum waarop de uitgifte stopte staat niet
  in de data
- **HVDL-graphs.** `gezicht_hvdl` en `werelderfgoed_hvdl` hebben nu een
  beschrijving van hun werkelijke inhoud (gebied, data, UNESCO-koppeling).
  Hiermee is ook een fout in het topic `geometry` gecorrigeerd: de
  WGS84-polygonen van beschermde stadsgezichten staan in `instanties-rce`, niet
  in `gezicht_hvdl` -- een GRAPH-beperking op de laatste gaf stilzwijgend niets
  terug

### Onderhoud

- Testsuite uitgebreid van 145 naar 170 tests (selectie van voorgangers,
  melding van herindelingen, de waarschuwing over het formeel standpunt en de
  archeologie-uitzondering daarop, de nieuwe tools en topics)
- README, CAPABILITIES.md en de uitleg van de connector bijgewerkt naar het
  bovenstaande

Niet geaffilieerd met de Rijksdienst voor het Cultureel Erfgoed.

---

## English

Highlights since `v0.5.0-beta`. Prompted by feedback from RCE colleagues
after a demonstration of the connector (2026-11-17). Every figure below was
counted against the live endpoints on that date.

### New

- Two new tools for separate RCE datasets, each with its own endpoint and
  schema.org vocabulary (with `verwijzingen` below: 31 tools in total, was 28):
  - `query_sparql_afbeeldingen` -- the RCE image library (Beeldbank), graph
    `.../rce/afbeeldingen/graphs/photos`: 565,170 photographs and drawings
    with image URLs, creator, date, place, licence and a link to
    rijksmonumenten via `sdo:about`
  - `query_sparql_bibliotheek` -- the RCE library catalogue, graphs
    `.../rce/bibliotheek/graphs/books` (155,422 books) and
    `.../graphs/article` (26,265 journal articles), searchable by CHT/ABR
    subject, place or rijksmonumentnummer
- New tool `verwijzingen` and resource `rce-cho://verwijzingen`: links to
  the RCE Linked Data Voorziening (frontend, SPARQL editor and SPARQL
  endpoint per dataset) and to the CEO ontology (ontology URI, namespace,
  the source file `CEO_RCE.ttl` and the version of the bundled copy). The
  same references are in a new README section (issue #29)
- Four new dataset-semantics topics: `images`, `library`,
  `formeel_standpunt` and `gemeenten`
- `graphs_list()` now also lists the graphs of these two datasets, in a
  separate section, because they do not exist on the CHO endpoint and are
  not valid as `graph_name` in `resolve_concept_label()`

### Changed behaviour

- **Formeel standpunt (formal position; `ceo:formeelStandpunt`).** Knowledge
  registrations (description, type, event/dating, style and culture,
  material) carry this boolean. By default only knowledge with `true` is
  shown; `false` only on explicit request and labelled as such. The rule is
  part of the server instructions and the `query_sparql` description, and
  `validate_query()`/`validate_query_structured()` warn when a query uses a
  mixed knowledge path (`ceo:heeftOmschrijving`, `ceo:heeftType`,
  `ceo:heeftGebeurtenis`, `ceo:heeftStijlEnCultuur`, `ceo:heeftMateriaal`,
  `ceo:heeftKennisregistratie`) without it
  - Exception, confirmed by RCE: for the archaeological classes
    `ArcheologischOnderzoeksgebied`, `Vondstlocatie`, `Vondsten`,
    `Grondsporen`, `ArcheologischTerrein` and `ArcheologischComplex` the
    boolean carries no meaning. There the connector does not filter on it,
    shows the knowledge as is, and the validator stays silent
  - The rule still applies to rijksmonumenten (including archaeological
    ones, which are `ceo:Rijksmonument` objects), complexes, protected
    townscapes and world heritage
- **Municipal mergers.** `ceo:heeftGemeente` (OWMS) has not been fully
  updated after municipal mergers: 61 abolished municipalities are still
  referenced. All 448 active rijksmonumenten of Voorne aan Zee are linked
  to its predecessor Westvoorne (Voorne aan Zee itself returned 0), 617
  delisted objects remain on 58 abolished municipalities, and archaeology
  was not updated for the mergers of 2021 through 2023
  - `monumenten_in_gemeente()` has a new parameter `inclusief_voorgangers`
    (default `True`): fully merged predecessors are counted along, with a
    breakdown per municipality. A predecessor that was split over several
    municipalities (e.g. Haaren) is never counted automatically but is
    reported separately
  - `resolve_gemeente()` now also reports whether a municipality has been
    abolished (end date and successor) and lists the URIs of its
    predecessors
  - `percelen_via_spatial_join()` translates an abolished municipality to
    its current successor before querying the Kadaster KKG, which only
    knows current municipalities -- previously a silent 0-parcel result
  - Limitation: the OWMS and TOOI graphs run up to the merger of
    2023-01-01; later mergers are not recognised

### Documentation of the data

- **Archis2 numbers.** The `archaeology` topic and the server instructions
  now state that Archis2 numbers (including
  `ceo:archis2Vondstmeldingsnummer`) are no longer issued. They only exist
  on registrations from the Archis2 era: 41,132 of the 41,514 objects with
  an `archis2Vondstmeldingsnummer` have registration date 2016 (the
  conversion), and none were added in 2023 or 2024. They are suitable for
  looking up an existing old number, not for selecting or counting "all"
  reports. The period is derived from `ceo:registratiedatum`; the exact date
  on which issuing stopped is not in the data
- **HVDL graphs.** `gezicht_hvdl` and `werelderfgoed_hvdl` now have a
  description of their actual content (area, dates, UNESCO link). This also
  corrected an error in the `geometry` topic: the WGS84 polygons of
  protected townscapes are in `instanties-rce`, not in `gezicht_hvdl` -- a
  GRAPH restriction on the latter silently returned nothing

### Housekeeping

- Test suite extended from 145 to 170 tests (predecessor selection,
  merger reporting, the formal-position warning and its archaeology
  exception, the new tools and topics)
- README, CAPABILITIES.md and the connector explainer updated to reflect
  the above

Not affiliated with the Rijksdienst voor het Cultureel Erfgoed.
