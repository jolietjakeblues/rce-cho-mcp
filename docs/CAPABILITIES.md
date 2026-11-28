# RCE CHO MCP Capabilities

## Doel

Het doel van `rce-cho-mcp` is niet om Nederlandse vragen zelf te beantwoorden.

Het doel is een generieke open source MCP-server te bieden waarmee LLM-clients betrouwbaar de RCE Linked Data kunnen raadplegen.

De server biedt 32 tools, 5 resources en 2 prompts, verdeeld over capabilities voor:

- CEO-ontologie
- thesauri en SKOS-concepten
- dataset-semantiek
- named graph kennis
- URI-resolutie
- SPARQL-validatie
- SPARQL-executie
- vijf aparte RCE-datasets (CHO, MASS, Afbeeldingen, Bibliotheek, Gemeentegeschiedenis), plus Kadaster KKG voor ruimtelijke koppeling

Een client, zoals Claude Desktop, ChatGPT, Gemini, Cursor, VS Code of een Python-script, bepaalt zelf hoe deze capabilities worden gecombineerd.

## Linked Data-model

De server gaat uit van het Linked Data-model van de RCE-data.

Belangrijke uitgangspunten:

- objecten staan in datasetgraphs
- betekenissen staan vaak in thesauri
- labels staan meestal op SKOS-concepten, niet op erfgoedobjecten zelf
- menselijke woorden moeten eerst naar concept-URI's worden vertaald
- concept-URI's worden daarna gebruikt in SPARQL-query's
- relevante triples kunnen verspreid zijn over meerdere named graphs

Voorbeeld:

```text
menselijke term
    ↓
SKOS prefLabel / altLabel
    ↓
concept URI
    ↓
SPARQL filter
    ↓
erfgoedobjecten
```

Belangrijke ontwerpregel:

```text
Labels en namen zijn meestal presentatie.
Concepten, types en relaties zijn selectiecriteria.
```

## Capabilitygroepen

### 1. Discovery

Helpt een client ontdekken wat beschikbaar is.

Huidige tools:

- `ping`
- `verwijzingen` (links naar de Linked Data Voorziening van de RCE en de CEO-ontologie; geen netwerkaanroep)
- `graphs_list`
- `ontology_statistics`
- `ontology_search`

### 2. Ontology

Geeft kennis over het datamodel.

Huidige tools:

- `ontology_describe_class`
- `ontology_describe_property`

Voorbeelden:

- Welke properties horen bij `Rijksmonument`?
- Welke classes bevatten het woord `Adres`?
- Welke properties hebben `Gemeente` in hun label?

### 3. Dataset semantics

Geeft interpretatieregels voor belangrijke RCE-datapatronen.

Ontology zegt wat er bestaat.  
Dataset semantics zegt wat belangrijk is bij interpretatie.

Huidige tools:

- `semantics_list_topics`
- `semantics_describe_topic`

Huidige topics (17):

- `functions`
- `legal_status`
- `monument_aard`
- `names`
- `descriptions`
- `identifiers`
- `addresses`
- `rest_api_wrappers`
- `geometry`
- `kadaster`
- `archaeology`
- `formeel_standpunt`
- `gemeenten`
- `gemeentegeschiedenis`
- `maritime`
- `images`
- `library`

Belangrijke patronen:

```text
Functie:
ceo:heeftOorspronkelijkeFunctie / ceo:heeftHuidigeFunctie
    ↓
ceo:heeftFunctieNaam
    ↓
skos:prefLabel
```

```text
Juridische status:
ceo:heeftJuridischeStatus
    ↓
skos:prefLabel
```

```text
Monumentaard:
ceo:heeftMonumentAard
    ↓
skos:prefLabel
```

```text
Naam:
ceo:heeftNaam
    ↓
ceo:naam
```

```text
Omschrijving:
ceo:heeftOmschrijving
    ↓
ceo:omschrijving
```

Belangrijke regel:

```text
Gebruik ceo:registergegeven niet als juridische status.
Juridische status loopt via ceo:heeftJuridischeStatus en skos:prefLabel.
```

### 4. Graphs

Geeft kennis over named graphs in het CHO-KENNIS endpoint.

Huidige tools:

- `graphs_list`

Deze capability helpt clients bepalen wanneer een `FROM` of `GRAPH` nuttig is en wanneer een cross-graph query nodig kan zijn.

Belangrijke regel:

```text
Gebruik FROM of GRAPH alleen wanneer je zeker weet in welke named graph de relevante triples staan.
Bij relaties over meerdere graphs kan een query zonder graphrestrictie correct zijn.
```

### 5. Resolver

Lost labels op naar URI's zonder zelf domeinkeuzes te maken.

Huidige tools:

- `resolve_concept_label`
- `describe_resource_uri`

Voorbeeld:

```text
Utrecht
↓
http://standaarden.overheid.nl/owms/terms/Utrecht_(gemeente)
http://standaarden.overheid.nl/owms/terms/Utrecht_(provincie)
↓
client kiest welke URI relevant is
```

Ontwerpprincipe:

De resolver kiest nooit zelf tussen meerdere resultaten.

### 6. Conceptzoeken (NDE Termennetwerk)

Zoekt SKOS-concepten op natuurlijke taal, met synoniemen en verwante termen,
over gepubliceerde thesauri (via de publieke, auth-vrije GraphQL-API van het
NDE Termennetwerk) — een aanvulling op de resolver, niet een vervanging.

Huidige tools:

- `zoek_concept_termennetwerk`
- `lookup_termennetwerk_uri`

Verschil met `resolve_concept_label`:

```text
resolve_concept_label:
  exacte skos:prefLabel-match, alleen binnen onze eigen named graphs
  → vereist dat je de precieze schrijfwijze al kent

zoek_concept_termennetwerk:
  relevantie-gerangschikt, matcht ook altLabel-synoniemen
  → toont broader/narrower-termen
  → doorzoekt ook externe bronnen (Wikidata, AAT) naast CHT/ABR
```

`lookup_termennetwerk_uri` vertaalt een bekende externe concept-URI (bv. een
`skos:exactMatch` naar Wikidata, gevonden via `describe_resource_uri`) terug
naar een leesbaar label.

Standaardbronnen: CHT en ABR (de RCE-thesauri). Andere bronnen via de
`sources`-parameter (`wikidata`, `aat`, of een volledige bron-URI).

### 7. Gemeente & monumentenlijsten

Combineert gemeente-resolutie, de juiste graph en (voor `class_name`
"Rijksmonument") een standaard juridische-statusfilter in één aanroep, in
plaats van drie losse, foutgevoelige stappen.

Huidige tools:

- `resolve_gemeente`
- `monumenten_in_gemeente`

`resolve_gemeente` filtert, anders dan een kale `resolve_concept_label`, altijd
op `rdf:type owms:Gemeente` zodat een gelijknamige provincie of kadastrale
gemeente (bv. "Utrecht") niet als kandidaat meekomt.

`monumenten_in_gemeente` werkt niet alleen voor `Rijksmonument`: de
gemeentekoppeling (`ceo:heeftBasisregistratieRelatie`/`ceo:heeftGemeente`) is
ook bruikbaar voor archeologische classes zoals `ArcheologischOnderzoeksgebied`
en `Vondstlocatie` (`juridische_status="alle"`, dat filter bestaat alleen op
Rijksmonument). Bij classes waar die koppeling vrijwel nooit gevuld is
(`ArcheologischComplex`, `ArcheologischTerrein`, `Grondsporen`, `Vondsten`,
`Complex`, `Gezicht`) geeft de tool een `waarschuwing`-veld met het beste
alternatief in plaats van een stil leeg resultaat — zie
"Bekende performance- en datakwaliteitskenmerken" hieronder en
`semantics_describe_topic('archaeology')`.

### 8. Oppervlakte & kadaster

Berekent server-side wat anders ruwe WKT-geometrie en een eigen
spatial-join-implementatie van de client zou vergen.

Huidige tools:

- `grootste_monumenten_oppervlakte` — oppervlakte uit polygoongeometrie via
  `geof:area()`, zonder ruwe WKT naar de client te sturen
- `percelen_via_spatial_join` — welke Kadaster-percelen een rijksmonument
  daadwerkelijk overlapt, via een echte ruimtelijke join met het Kadaster
  KKG-endpoint (`geof:sfIntersects`), onafhankelijk van RCE's eigen
  BRK-koppeling (niet gegarandeerd compleet)

### 9. Maritiem erfgoed (RCE MASS)

Apart dataset/endpoint voor maritiem erfgoed (scheepswrakken wereldwijd), met
een eigen schema.org-achtige vocabulaire (`sdo:Vehicle`/`Place`/
`GeoCoordinates`) -- geen CEO-object, geen CHO-endpoint.

Huidige tools:

- `query_sparql_mass`

Raadpleeg `semantics_describe_topic('maritime')` voor de querypaden voordat
je zelf een pad verzint, net als bij het CHO-endpoint.

### 10. Afbeeldingen en Bibliotheek (aparte RCE-datasets)

Twee aparte datasets met een eigen endpoint en schema.org-vocabulaire (`sdo:`) -- geen
CEO-objecten, geen CHO-endpoint.

Huidige tools:

- `query_sparql_afbeeldingen` — Beeldbank RCE (`https://linkeddata.cultureelerfgoed.nl/rce/afbeeldingen`,
  graph `.../graphs/photos`): foto's en tekeningen met beeld-URL, maker, datum, plaats,
  licentie en koppeling naar rijksmonumenten: `sdo:about` wijst naar een monumentknoop binnen
  de dataset die het rijksmonumentnummer draagt (`sdo:identifier` → `sdo:propertyID
  "rijksmonumentnummer"` / `sdo:value`), dus zoeken kan rechtstreeks op rijksmonumentnummer
- `query_sparql_bibliotheek` — bibliotheekcatalogus RCE (`https://linkeddata.cultureelerfgoed.nl/rce/bibliotheek`,
  graphs `.../graphs/books` en `.../graphs/article`): boeken en tijdschriftartikelen met
  onderwerpen (CHT/ABR), plaatsen en rijksmonumentnummers

`query_sparql` herkent een `GRAPH`-clause op een van deze graphs en voert de query dan
automatisch op het juiste endpoint uit; graphs van verschillende endpoints zijn niet in
één query te combineren (foutcode `MIXED_ENDPOINTS`).

Raadpleeg `semantics_describe_topic('images')` resp. `semantics_describe_topic('library')`
voor de querypaden. `graphs_list` toont deze graphs in een aparte sectie, omdat ze niet op
het CHO-endpoint bestaan.

### 11. Gemeentegeschiedenis (aparte RCE-dataset)

De officiële gemeentegeschiedenis van Nederland vanaf 1812 (`https://linkeddata.cultureelerfgoed.nl/rce/gemeentegeschiedenis`), in de
PLATO-ontologie (`https://w3id.org/plato#`).

Huidige tools:

- `query_sparql_gemeentegeschiedenis` — ontstaan en opheffing van gemeenten, herindelingen,
  naamsvarianten, CBS- en Amsterdamse code, en historische gemeentegrenzen (1812 t/m 2021).
  Ruimtelijke query's (`geof:sfIntersects`: in welke gemeente lag dit punt in jaar X) gaan
  automatisch naar de Virtuoso-service van de dataset

De dataset bevat ook de koppeling OWMS → TOOI → gemeentegeschiedenis. `monumenten_in_gemeente`
gebruikt deze dataset niet: het meetellen van voorgangers loopt via de OWMS-graph op het
CHO-endpoint. Raadpleeg `semantics_describe_topic('gemeentegeschiedenis')` voor de querypaden.

### 12. Vaste interpretatieregels (afgestemd met RCE, 2026-11-17)

- **Formeel standpunt.** Kennisregistraties (omschrijving, type, gebeurtenis, stijl en
  cultuur, materiaal, ...) dragen `ceo:formeelStandpunt` true/false. Standaard wordt alleen
  kennis met `true` getoond; `false` alleen op uitdrukkelijk verzoek en met vermelding.
  Uitzondering: bij de archeologische classes (ArcheologischOnderzoeksgebied, Vondstlocatie,
  Vondsten, Grondsporen, ArcheologischTerrein, ArcheologischComplex) heeft de boolean geen
  betekenis; daar wordt niet gefilterd en wordt kennis zonder vermelding getoond.
  Zie `semantics_describe_topic('formeel_standpunt')`.
- **Archis2-nummers.** Worden al jaren niet meer uitgegeven en bestaan alleen op
  registraties uit het Archis2-tijdperk (conversie: registratiedatum 2015/2016). Bruikbaar
  om een bestaand oud nummer op te zoeken, niet om volledige selecties of tellingen te maken.
  Zie `semantics_describe_topic('archaeology')`.
- **Gemeentelijke herindelingen.** `ceo:heeftGemeente` (OWMS) is bij herindelingen niet
  volledig omgezet. `monumenten_in_gemeente` telt opgeheven voorgangers mee
  (`inclusief_voorgangers`), `resolve_gemeente` meldt einddatum, opvolger en voorgangers,
  en `percelen_via_spatial_join` vertaalt een opgeheven gemeente naar de huidige. Zie
  `semantics_describe_topic('gemeenten')`.

### 13. Validator

Controleert SPARQL-query's op bekende valkuilen. De controles werken op de querytekst (geen volledige SPARQL-parser) en zijn adviserend: `query_sparql` roept de validator niet zelf aan, dat doet de client.

Huidige tools:

- `validate_query`
- `validate_query_structured`

Voorbeelden van controles:
- verdachte prefixes
- onjuiste `SELECT/FROM/WHERE` volgorde
- ontbreken van `DISTINCT`
- `COUNT` zonder alias
- query zonder `FROM` of `GRAPH` als waarschuwing, niet als fout
- gebruik van `skos:prefLabel`-gebonden variabelen in FILTER zonder `STR()` (stille nul-resultaten)
- `geo:asWKT` selecteren zonder kleine `LIMIT` (richtwaarde 30; anders wordt het resultaat te groot voor de tool-aanroep)
- GeoSPARQL-relaties die structureel timeout veroorzaken op dit endpoint (`geof:sfWithin` e.d.)
- `GROUP BY` op lange tekstvelden (`ceo:omschrijving`, `ceo:naam`) die een overflowfout geven
- `ORDER BY` gecombineerd met `OPTIONAL`-joins (veroorzaakt consistent een HTTP 504, ook met kleine `LIMIT`)
- meerdere onafhankelijke multi-valued `OPTIONAL`-blokken in dezelfde query (cartesisch product)
- `ceo:huisnummer` / `ceo:perceelnummer` met een kaal getal-literal i.p.v. een gequote string (stille nul-resultaten)
- een rijksmonument-/complex-/gezicht-/werelderfgoednummer dat via `CONCAT()` direct in een CHO-URI-pad wordt geplakt (dat padsegment is het interne `cultuurhistorischObjectnummer`, niet dat nummer -- de fout geeft geen foutmelding, alleen het verkeerde monument)
- een query op de datasets Afbeeldingen of Bibliotheek waarin `sdo:about` een `cho-kennis`-URI als object heeft, direct of via een `VALUES`-lijst (geeft altijd nul resultaten; zoek op het rijksmonumentnummer van de monumentknoop)
- een kennispad met gemengde `ceo:formeelStandpunt`-waarden (`ceo:heeftOmschrijving`, `ceo:heeftType`, `ceo:heeftGebeurtenis`, `ceo:heeftStijlEnCultuur`, `ceo:heeftMateriaal`, `ceo:heeftKennisregistratie`) zonder `ceo:formeelStandpunt`

### 14. Execution

Voert SPARQL-query's uit op het RCE CHO endpoint en op de aparte RCE-datasets.

`query_sparql`, `query_sparql_json` en `query_sparql_geojson` kijken naar de graph-IRI's in de query (`GRAPH`, `FROM`, `FROM NAMED`) en voeren de query uit op het endpoint waar die graph bij hoort (`routing.py`): Afbeeldingen, Bibliotheek, MASS of Gemeentegeschiedenis. Een query zonder herkende graph gaat naar CHO. Combineert een query graphs van verschillende endpoints, of gebruikt hij `SERVICE` naar een ander RCE-endpoint, dan volgt de foutcode `MIXED_ENDPOINTS`: werk dan in twee stappen (eerst CHO, dan een `VALUES`-lijst op de andere dataset).

Huidige tools:

- `query_sparql`
- `query_sparql_json`
- `query_sparql_geojson`
- `query_sparql_mass` (apart MASS-endpoint, zie capabilitygroep 9)
- `query_sparql_afbeeldingen` en `query_sparql_bibliotheek` (aparte endpoints, zie capabilitygroep 10)
- `query_sparql_gemeentegeschiedenis` (apart endpoint, zie capabilitygroep 11)
- `convert_rd_to_wgs84`

`query_sparql` geeft leesbare tekst terug.
`query_sparql_json` geeft het ruwe SPARQL JSON-resultaat terug voor agents en vervolgverwerking.
`query_sparql_geojson` zet SELECT-resultaten met een WKT-geometrievariabele om naar een GeoJSON FeatureCollection.
`convert_rd_to_wgs84` zet een los RD New (EPSG:28992) coördinatenpaar om naar WGS84.

Voorbeeld:

```text
SPARQL query
    ↓
query_sparql()
    ↓
SPARQL endpoint
    ↓
JSON resultaat
```

Bij fouten classificeert `query_sparql` de foutmelding:

- `TIMEOUT` — query afgebroken wegens tijdslimiet (ook een kale HTTP 504 zonder 'timeout' in de body)
- `GROUPBY_OVERFLOW` — Virtuoso kan lange tekstvelden niet groeperen
- `SYNTAX` — SPARQL-syntaxfout
- `ENDPOINT_UNAVAILABLE` — endpoint tijdelijk niet bereikbaar
- `HTTP_ERROR` — overige HTTP-fout van het endpoint
- `MIXED_ENDPOINTS` — de query combineert graphs van verschillende endpoints

Elke foutcode wordt vergezeld van een concreet advies voor de vervolgstap.

Requests naar het endpoint gaan via POST (query in de body), niet via GET:
een query met een grote `VALUES`-clause (>~300-500 URI's, querystring
>~30-40KB) laat GET falen met HTTP 431 "Request Header Fields Too Large".
POST is getest tot ~255KB / ~3000 URI's zonder problemen.

### Endpoints: default en fallback

Queries gaan standaard naar het "Speedy"-endpoint (standaardconforme
SPARQL 1.1, en het endpoint dat GeoSPARQL-functies zoals `geof:area()`
daadwerkelijk ondersteunt -- live getest 2026-10-30: `geof:area()` geeft op
Speedy HTTP 200 met correct resultaat, op "Virtuoso" HTTP 400 "Unknown
function"). Is Speedy onbereikbaar of geeft het een gateway-fout
(502/503/504), dan probeert `execute_sparql()` automatisch één keer opnieuw
via het "Virtuoso"-endpoint. Welk van de twee endpoints precies de hierboven
genoemde eigenaardigheden geeft (GROUP BY-overflow, ORDER BY+OPTIONAL 504's,
geof:sfWithin-timeouts) is niet opnieuw per-endpoint geverifieerd; de
validator waarschuwt er hoe dan ook voor. Een queryfout (bv. een syntaxfout,
4xx) triggert geen fallback, omdat dezelfde query daar identiek zou falen.
Overschrijfbaar via de omgevingsvariabelen `SPARQL_ENDPOINT` en
`SPARQL_FALLBACK_ENDPOINT`.

### 15. Statistics

Geeft live cijfers over de actuele dataset, in plaats van wat de
ontologie-definitie beweert te bevatten.

Huidige tools:

- `dataset_statistics` — triples, entiteiten, klassen en properties in gebruik
- `class_instance_counts` — aantal instanties per klasse
- `property_usage_counts` — aantal triples per property

```text
ontology_statistics():
  telt wat de ontologie DEFINIEERT (statisch, uit CEO_RCE.ttl)

dataset_statistics() / class_instance_counts() / property_usage_counts():
  telt wat er FEITELIJK in de dataset staat (live, dagelijks ververst)
```

Een klasse of property die de ontologie kent maar die hier ontbreekt of op 0
staat, bevat geen instanties in de live data — belangrijk om te weten vóórdat
een query op die klasse wordt opgesteld.

Dit zijn full-dataset scans (~58 miljoen triples zonder `GRAPH`-restrictie,
dat is de hele dataset). Gemeten: `dataset_statistics` ~114s (vier
opeenvolgende scans), `property_usage_counts` ~57s, `class_instance_counts`
~21s.

### 16. Exploration

Ontdekt empirisch welke querypaden daadwerkelijk in de data bestaan, op basis
van een steekproef — onafhankelijk van wat de ontologie of dataset semantics
al documenteren.

Huidige tools:

- `explore_class` — welke predicaten vertrekken vanaf een klasse, en waar ze naartoe leiden (doelklasse of datatype)
- `explore_incoming` — welke klassen en predicaten verwijzen náár een klasse (de omgekeerde richting)

Voorbeeld:

```text
explore_incoming(ceo:Rijksmonument):
  ceo:Complex --heeftRijksmonument--> ceo:Rijksmonument
  ceo:Kennisregistratie --heeftBetrekkingOp--> ceo:Rijksmonument
```

Nuttig voor vragen waarvan het pad nog niet in `semantics_describe_topic()`
of de workflow-instructies staat, of om te verifiëren of een in de ontologie
gedeclareerd pad ook daadwerkelijk gevuld is. De getoonde aantallen gelden
alleen binnen de steekproef, niet voor de hele dataset. Snel (steekproef,
geen full-dataset scan): enkele seconden.

### 17. Resources & Prompts

Naast tools (die de client/LLM actief aanroept) biedt de server ook twee
andere MCP-primitieven voor statische referentiedata en voorgesorteerde
workflows.

Huidige resources:

- `rce-cho://verwijzingen` (LDV-frontend, SPARQL-endpoints en CEO-ontologie; ook als tool `verwijzingen`)
- `rce-cho://graphs`
- `rce-cho://ontology/statistics`
- `rce-cho://semantics/topics`
- `rce-cho://semantics/{topic}` (template)

Huidige prompts:

- `zoek_monumenten_in_gemeente`
- `zoek_scheepswrak`

Resources geven hetzelfde materiaal als de gelijknamige tools
(`graphs_list`, `ontology_statistics`, `semantics_list_topics`/
`semantics_describe_topic`), maar dan browse-/aanhechtbaar zonder een
tool-call. Prompts zijn geen eigen logica, alleen een benoemde,
voorgesorteerde workflow-starter die naar de bestaande tools/semantiek
verwijst.

## Bekende performance- en datakwaliteitskenmerken

- **Query-resultaat-caching**: het endpoint lijkt te cachen op exacte
  querytekst. Een letterlijk identieke herhaling van een eerdere query komt
  vrijwel instant terug (~0,2s); een nieuwe combinatie van patroon/`LIMIT`/
  `OFFSET` kost stelselmatig ~13-15s, ongeacht de `OFFSET`-grootte of
  joincomplexiteit. Voor interactief gebruik betekent dit: de eerste keer dat
  een client een nieuwe vraag stelt is trager dan een herhaalde/geïtereerde vraag.
- **Duplicaat-triples in de brondata**: dezelfde relatie-triple kan meerdere
  keren voorkomen (bevestigd: 116x dezelfde BRK-relatie op één monument).
  Tellingen en lijsten zonder `DISTINCT`/dedup kunnen hierdoor sterk vertekend
  zijn. Test nieuwe verzamel-achtige queries niet alleen op een klein
  eerste-resultaat, maar ook op een entiteit waarvan bekend is dat die
  meerdere relaties van hetzelfde type heeft.
- **Monument-URI's zijn niet opgebouwd uit het rijksmonumentnummer**: het
  numerieke deel in `.../rijksmonument/{N}` is het interne
  `cultuurhistorischObjectnummer`, niet `ceo:rijksmonumentnummer` — deze twee
  nummers verschillen meestal. Bevestigd: `ceo:rijksmonumentnummer "16388"`
  hoort bij `.../rijksmonument/31287`, terwijl `.../rijksmonument/16388` zelf
  bestaat maar `cultuurhistorischObjectnummer "16388"` en
  `rijksmonumentnummer "21625"` heeft. Een zelf opgebouwde URI faalt hier niet
  met een foutmelding — hij levert stilzwijgend het verkeerde monument.
  Filter altijd op `ceo:rijksmonumentnummer` en laat de query de URI opzoeken.
- **Gemeentekoppeling (`ceo:heeftBasisregistratieRelatie`/`ceo:heeftGemeente`)
  is niet op elke class even compleet gevuld**: betrouwbaar (~91-100%) bij
  `Rijksmonument`, `ArcheologischOnderzoeksgebied` en `Vondstlocatie`, maar
  vrijwel altijd leeg (0-1 instantie op tienduizenden tot honderdduizenden)
  bij `ArcheologischComplex`, `ArcheologischTerrein`, `Grondsporen`,
  `Vondsten`, `Complex` en `Gezicht` (geverifieerd 2026-11-06). Voor de eerste
  vier daarvan dekt één stap omhoog via `ceo:ligtInObject` naar de
  bovenliggende class 86-93%; voor `ArcheologischTerrein` bestaat geen
  bruikbaar alternatief binnen deze dataset. `monumenten_in_gemeente()` geeft
  bij een dunne class een `waarschuwing`-veld in plaats van een stil leeg
  resultaat — zie `semantics_describe_topic('archaeology')` voor de volledige
  cijfers en alternatieven. Dezelfde domeinbeperking geldt voor
  `ceo:heeftJuridischeStatus`/`ceo:heeftMonumentAard`: die bestaan in de
  ontologie uitsluitend op `ceo:Rijksmonument` (rdfs:domain), dus
  `monumenten_in_gemeente()`/`grootste_monumenten_oppervlakte()` geven een
  foutmelding i.p.v. een stille 0 als je `juridische_status`/`monument_aard`
  combineert met een andere `class_name`.

## Bekende beperkingen van de tools

- **`describe_resource_uri`** zoekt alleen in de default graph (`instanties-rce`). Voor een concept in een andere graph (bijvoorbeeld een OWMS-gemeente of een thesaurusterm) geeft de tool 0 feiten; gebruik daarvoor `resolve_concept_label`, `zoek_concept_termennetwerk` of een eigen query met `GRAPH`.
- **`grootste_monumenten_oppervlakte`** kan alleen monumenten met polygoon- of multipolygoongeometrie meenemen (ca. 38% van de rijksmonumenten met geometrie).
- **`percelen_via_spatial_join`** zoekt binnen de gemeente(n) die RCE aan het monument koppelt; een monument dat over een gemeentegrens ligt die RCE niet toont, mist de percelen in de niet-vermelde gemeente.
- **`monumenten_in_gemeente`** gebruikt de OWMS-graph op het CHO-endpoint voor voorgangers van een gemeente en niet de dataset Gemeentegeschiedenis.
- **Aanroepen zijn niet-gecached en sommige duren lang**: de drie statistiektools zijn full-dataset scans (ca. 21 tot 114 s).
- **De validator is adviserend** en controleert geen classes of properties tegen de ontologie.

## Belangrijk ontwerpprincipe

De MCP-server bevat zo min mogelijk hardgecodeerde kennis.

Voorkeur:

```text
Linked Data
    ↓
resolver
    ↓
URI
    ↓
query
```

Niet:

```text
Python dictionary
    ↓
query
```

Alleen wanneer de Linked Data onvoldoende informatie biedt, mag kennis in Python worden vastgelegd. Dit moet dan expliciet gedocumenteerd worden.

## Wat deze server niet doet

Deze server is niet verantwoordelijk voor:

- natuurlijke taal begrijpen
- conversaties voeren
- redeneerstrategieën kiezen
- UI maken
- kaarten maken
- rapportages maken
- vaste use-cases hardcoderen
- queryplanning

Dat is de verantwoordelijkheid van de client of van een aparte reference implementation.

## Toekomstige capabilities

Mogelijke uitbreidingen:

- `list_prefixes`
- `structured_results`
- `structured_ontology`
- `python_sdk`
- `rest_api`

(`search_concepts` is inmiddels gebouwd als `zoek_concept_termennetwerk`, zie
capabilitygroep 6.)

Nieuwe capabilities worden alleen toegevoegd wanneer ze generiek bruikbaar zijn voor meerdere clients.

De weg naar versie 1.0 (criteria en werkpakketten) staat beschreven in `docs/architecture.md`, hoofdstuk "Version 1.0".

## Samenvatting

De MCP levert bouwstenen.

De client combineert deze bouwstenen.

```text
ontology
    ↓
semantics
    ↓
graphs
    ↓
resolver
    ↓
validator
    ↓
execution
```

Niet:

```text
natuurlijke taal
    ↓
magische query builder
    ↓
antwoord
```

Dat onderscheid is het belangrijkste ontwerpprincipe van het project.
