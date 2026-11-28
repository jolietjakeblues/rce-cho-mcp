# Architectuur / Architecture

**Nederlands** | [English](#english)

---

## Nederlands

### RCE CHO MCP

Versie: 0.7.0-beta

---

### Visie

Het RCE CHO MCP-project biedt een natuurlijketaalinterface voor het Nederlandse Linked Data-endpoint voor cultuurhistorische objecten (Cultural Heritage Objects, CHO).

Het doel is niet simpelweg SPARQL-queries genereren. Het doel is dat onderzoekers, erfgoedprofessionals, informatiespecialisten en softwareontwikkelaars Nederlandse erfgoeddata kunnen verkennen zonder gedetailleerde kennis van SPARQL of de CEO-ontologie.

De MCP-server fungeert als een intelligente brug tussen een Large Language Model en het RCE CHO SPARQL-endpoint.

---

### Ontwerpprincipes

Het project volgt een aantal principes.

#### Domein eerst

De ontologie is de bron van waarheid.

Het taalmodel mag nooit classes, properties of querypaden verzinnen.

---

#### Kleine verantwoordelijkheden

Elke module heeft precies één verantwoordelijkheid.

Voorbeelden:

* communicatie met het endpoint
* validatie
* ontologiekennis
* queryplanning
* opmaak van resultaten

---

#### Verklaarbaar gedrag

Elke SPARQL-query moet te begrijpen zijn.

Het systeem moet altijd kunnen uitleggen:

* waarom een class is gekozen
* waarom een property is gekozen
* waarom een UNION is gebruikt
* waarom DISTINCT nodig was

Niets mag "magie" zijn.

---

#### Standaard veilig

De MCP moet veelvoorkomende fouten voorkomen voordat ze het endpoint bereiken.

Voorbeelden zijn:

* ontbrekende FROM-clausule
* ongeldige queryvolgorde
* verboden prefixes
* ongeldige properties
* niet-ondersteunde ontologiepaden

---

#### Herbruikbaar

Het project mag niet van één specifiek LLM afhankelijk zijn.

Claude levert momenteel misschien de beste resultaten, maar de architectuur moet ook toekomstige MCP-clients zoals ChatGPT, Gemini of andere ondersteunen.

---

### Systeemarchitectuur

```
Gebruiker

↓

MCP-client (bijv. Claude Desktop, Claude Code)

↓

MCP-server (ontologie, live statistieken/verkenning, dataset-semantiek,
conceptresolutie, validatie en uitvoering -- beschikbaar gesteld als
onafhankelijke tool-/resource-/prompt-mogelijkheden, geen vaste pijplijn)

↓

RCE CHO SPARQL-endpoint ("Speedy", met "Virtuoso" als fallback)
RCE MASS SPARQL-endpoint (maritiem erfgoed, aparte dataset)
RCE Afbeeldingen SPARQL-endpoint (Beeldbank, aparte dataset)
RCE Bibliotheek SPARQL-endpoint (bibliotheekcatalogus, aparte dataset)
RCE Gemeentegeschiedenis SPARQL-endpoint (gemeentegeschiedenis vanaf 1812,
  met een Virtuoso-service voor ruimtelijke queries)
Kadaster KKG SPARQL-endpoint (kadastrale spatial join)
NDE Network of Terms (GraphQL, conceptzoeken)

↓

Antwoord in natuurlijke taal
```

Er is geen queryplanner en geen afgedwongen volgorde: de MCP stelt
mogelijkheden beschikbaar, en de client (het LLM) beslist welke tools in welke
volgorde worden aangeroepen, gestuurd door `WORKFLOW_INSTRUCTIONS` in
`prompts.py`. Zie "Ontwerpprincipe" in de README. Naast tools biedt de server
ook een handvol MCP Resources (statische referentiedata, te bekijken zonder
toolaanroep) en twee MCP Prompts (kant-en-klare workflowstarters) -- zie
`docs/CAPABILITIES.md`. De server biedt momenteel 32 tools, 5 resources en 2
prompts.

Omdat de data op meerdere endpoints staat, kijkt `query_sparql` naar de
graph-IRI's in een query en stuurt die door naar het endpoint waartoe die
graphs behoren (`routing.py`). Een query die graphs van verschillende
endpoints combineert, of `SERVICE`-federatie tussen RCE-endpoints gebruikt,
wordt geweigerd met `MIXED_ENDPOINTS` en een tweestapsalternatief.

---

### Projectstructuur

```
rce-cho-mcp/

docs/

    architecture.md, CAPABILITIES.md, INSTALL.md, CLAUDE_DESKTOP.md,
    LM_STUDIO.md, releasenotesv*.md

examples/

    reference_client/ (kleine voorbeeldclient, geen onderdeel van de server)

tests/

    test_*.py (pytest, geen netwerk -- zie "Testen" hieronder)

    benchmark_*.md (handmatige live-endpointscenario's)

src/

    rce_cho_mcp/

        server.py

        http_server.py

        config.py

        graphs.py

        references.py

        resolver.py

        routing.py

        semantics.py

        sparql.py

        stats.py

        area.py

        gemeente.py

        brk_spatial.py

        queries.py

        pitfalls.py

        limits.py

        termennetwerk.py

        validator.py

        prompts.py

        ontology/

            loader.py

            registry.py

            api.py

            CEO_RCE.ttl
```

Let op: `http_server.py` draait de server via Streamable HTTP voor
deployments zoals Render, in plaats van via stdio.

---

### Verantwoordelijkheden

#### server.py

Registreert de MCP-server, alle 32 tools (`@mcp.tool()`, allemaal
gemarkeerd met `readOnlyHint`), een handvol MCP Resources (`@mcp.resource()`,
statische referentiedata op `rce-cho://...`-URI's) en twee MCP Prompts
(`@mcp.prompt()`, kant-en-klare workflowstarters). Bevat zelf geen
bedrijfslogica -- elke tool delegeert naar de module die voor die
mogelijkheid verantwoordelijk is. Limietparameters gebruiken
`Annotated[int, Field(ge=..., le=...)]`, zodat de eigen schemavalidatie van
de MCP-client een waarde buiten het bereik afwijst voordat de toolfunctie
draait, in plaats van alleen te vertrouwen op de interne begrenzing van elke
module.

---

#### http_server.py

Draait de server via Streamable HTTP (gebruikt in productie, bijv. op
Render) in plaats van via stdio.

---

#### config.py

Configuratie via omgevingsvariabelen: de endpoint-URL's van alle datasets
(CHO met de fallback-service, MASS, Afbeeldingen, Bibliotheek,
Gemeentegeschiedenis met de bijbehorende service, Kadaster KKG), de
standaardgraph, het Network of Terms-endpoint en de `User-Agent`. In totaal
twaalf omgevingsvariabelen; `PORT` en `HOST` worden alleen door
`http_server.py` gelezen.

---

#### ontology/ (loader.py, registry.py, api.py)

Laadt en bevraagt de meegeleverde CEO-ontologie (`CEO_RCE.ttl`): classes,
properties, domains/ranges, labels en opmerkingen. Statisch -- beschrijft wat
de ontologie *definieert*, niet wat de live data bevat.

---

#### references.py

Enige bron voor de `verwijzingen`-tool, de `rce-cho://verwijzingen`-resource
en de README-tabel: links naar de Linked Data Voorziening (LDV) van de RCE
(frontend, SPARQL-editor en endpoint per dataset) en naar de CEO-ontologie.
Leest de versie en datum uit de header van de meegeleverde `CEO_RCE.ttl`,
zodat de verwijzing niet kan afwijken van het bestand.

---

#### routing.py

Bepaalt op welk endpoint een query draait, op basis van de graph-IRI's in
`GRAPH`-, `FROM`- en `FROM NAMED`-clausules. Een graph die bij Afbeeldingen,
Bibliotheek, MASS of Gemeentegeschiedenis hoort, stuurt de query naar die
dataset; gemengde graphs of `SERVICE`-federatie tussen RCE-endpoints geven
een `MixedEndpointsError` (gemeld als `MIXED_ENDPOINTS`). Nodig omdat het
CHO-endpoint op een graph die het niet kent antwoordt met 0 resultaten in
plaats van met een fout. Een query op Gemeentegeschiedenis die een
`geof:`-functie gebruikt, draait eerst op de Virtuoso-service van de
dataset, omdat het Speedy-endpoint die functies niet kent.

---

#### stats.py

Live datasetstatistieken en empirische padverkenning: totalen voor de hele
dataset, aantallen instanties per class/property, en voorwaartse/achterwaartse
ontdekking van predicaten op basis van steekproeven uit live instanties.
Vult `ontology/` aan met wat er *daadwerkelijk aanwezig is* in de data.

---

#### resolver.py

Zet SKOS-`prefLabel`s om naar concept-URI's binnen bekende named graphs, en
beschrijft een willekeurige resource-URI (alle predicaten en waarden).

---

#### gemeente.py

Zet een gemeentenaam om naar de OWMS-concept-URI (gedisambigueerd ten
opzichte van gelijknamige provincies/kadastrale gemeenten), rapporteert
gemeentelijke herindelingen (einddatum, opvolger, opgeheven voorgangers), en
combineert dat met de juiste graph en (voor `class_name="Rijksmonument"`)
een standaardfilter op juridische status om objecten in een gemeente in één
aanroep op te sommen. Niet beperkt tot Rijksmonument: de koppeling met de
gemeente zelf werkt voor elke class, ook voor archeologische
(`ArcheologischOnderzoeksgebied`, `Vondstlocatie`), maar
`ceo:heeftJuridischeStatus`/`ceo:heeftMonumentAard` bestaan alleen op
Rijksmonument (rdfs:domain), dus een status-/aard-filter op een andere class
geeft een expliciete fout in plaats van een stille lege uitkomst.

---

#### area.py

Berekent de oppervlakte van monumenten ter plekke uit de polygoongeometrie
(`geof:area()`), voor de deelverzameling monumenten zonder gematerialiseerd
oppervlakteveld, met een tweefasige subquery (via `queries.py`) om de
`ORDER BY` + `OPTIONAL`-timeout te vermijden.

---

#### brk_spatial.py

Spatial join tussen de RCE-monumentgeometrie en Kadaster KKG-percelen, als
geometrisch geverifieerd alternatief voor de eigen (niet gegarandeerd
volledige) BRK-relatie van de RCE.

---

#### queries.py

Gedeelde SPARQL-querybouwhelper voor het tweefasige subquerypatroon (binnenste
`SELECT DISTINCT` zonder `OPTIONAL`, buitenste query die naam/
rijksmonumentnummer toevoegt via `OPTIONAL` op de al beperkte kandidatenset),
gebruikt door zowel `area.py` als `gemeente.py`. De naamopzoeking probeert
twee paden: `ceo:heeftNaam`/`ceo:naam` (alleen Rijksmonument) en
`ceo:heeftLocatieAanduiding`/`ceo:locatienaam` (werkt op elk
`CultuurhistorischObject`, bijv. archeologische classes die geen `heeftNaam`
hebben) -- veilig te combineren, geverifieerd dat er op beide paden nooit meer
dan één verschillende naam per object is.

---

#### pitfalls.py

Canonieke Nederlandstalige waarschuwingsteksten voor terugkerende
queryvalkuilen (taalgetagde labels, de `ORDER BY`+`OPTIONAL`-remedie met
tweefasige subquery, de waarschuwing voor cartesisch product), gedeeld door
`validator.py`, `sparql.py`, `resolver.py` en `prompts.py` in plaats van dat
elk zijn eigen kopie herhaalt.

---

#### limits.py

Gedeelde resultaatlimiet-niveaus (bijv. `LIST_MAX_LIMIT`) voor tools die een
begrensde steekproef/lijst teruggeven, zodat tools van vergelijkbaar gewicht
niet willekeurig verschillende limieten krijgen.

---

#### semantics.py

Interpretatieregels voor dataset-semantiek, in 17 onderwerpen: functies,
juridische status, monumentaard, namen, omschrijvingen, identificatie,
adressen, geometrie, kadaster, archeologie, formeel standpunt, gemeenten,
gemeentegeschiedenis, maritiem erfgoed, afbeeldingen, bibliotheek en
REST-wrappers -- de paden en valkuilen die een client moet kennen om deze
correct te bevragen. Ook de bron van de bekende waarde-URI's die
`gemeente.py` en `area.py` gebruiken. Dit is de grootste module (ongeveer
1.800 regels) en de belangrijkste plek waar hard-gecodeerde, verouderende
kennis zit.

---

#### graphs.py

Register van de bekende CHO-named graphs (29, waarvan 2 niet bevraagbaar) en
van de graphs van de andere datasets (Afbeeldingen, Bibliotheek, MASS,
Gemeentegeschiedenis), die alleen op hun eigen endpoint bestaan.

---

#### termennetwerk.py

Client voor de openbare NDE Network of Terms GraphQL-API: fuzzy,
synoniembewust conceptzoeken (CHT, ABR, Wikidata, AAT) en omgekeerd opzoeken
van label bij URI.

---

#### validator.py

Controleert een SPARQL-query op bekende RCE CHO-valkuilen vóór uitvoering:
onveilige labelfilters, verboden prefixes, ongetypeerde numerieke literals,
`ORDER BY`+`OPTIONAL`-timeouts, risico op cartesisch product, `GROUP BY`-
overflow, GeoSPARQL-timeoutpatronen en de volgorde van queryclausules.
Valideert classes of properties niet tegen de ontologie.

---

#### sparql.py

Voert SPARQL uit tegen het RCE CHO-endpoint (POST, met een Speedy ->
Virtuoso-fallback via de gedeelde `execute_with_fallback()`, en
classificatie van HTTP-fouten), maakt van resultaten tekst, en zet
SELECT-resultaten met een WKT-variabele om naar GeoJSON. `post_sparql()` is
de gedeelde, endpoint-onafhankelijke POST-primitieve die ook rechtstreeks
wordt gebruikt voor de endpoints van MASS, Afbeeldingen en Bibliotheek
(`query_sparql_mass`, `query_sparql_afbeeldingen` en
`query_sparql_bibliotheek` in `server.py`) en het Kadaster KKG-endpoint
(`brk_spatial.py`); Gemeentegeschiedenis loopt via `routing.py`. Logt elk
uitgaand verzoek (endpoint, duur, fallback-triggers) via de standaard
`logging`-module, naar stderr. `sparql_text_errors`/`sparql_dict_errors` zijn
decorators die de meeste tools in `server.py` delen voor consistente
foutopmaak en logging, en die zowel synchrone als asynchrone toolfuncties
ondersteunen.

---

#### prompts.py

Bevat `WORKFLOW_INSTRUCTIONS`, de instructies op serverniveau (doorgegeven aan
`instructions=` van FastMCP) over de rol van de server, routing per dataset,
de drie vaste interpretatieregels (formeel standpunt, Archis2-nummers,
gemeentelijke herindelingen), de volgorde van tools, dataset-semantiekpatronen
en SPARQL-ontwerpregels.

---

### Verwerkingsketen

Er is geen vaste keten die de client moet volgen -- zie "Systeemarchitectuur"
hierboven. In de praktijk raken de meeste vragen deze mogelijkheden, ruwweg in
deze volgorde, gestuurd door `WORKFLOW_INSTRUCTIONS`:

```
Vraag

↓

Ontologie- en livestatistiekcontext (welke classes, properties en paden bestaan)

↓

Conceptresolutie (termen in natuurlijke taal -> concept-URI's)

↓

SPARQL-opbouw (door de client/LLM, geen planner-module)

↓

Validatie

↓

Uitvoering

↓

Antwoord
```

### Ontwikkelstrategie

Het project ontwikkelt zich in kleine, stabiele releases. Releasenotes per
versie staan in `docs/releasenotesv*.md`.

#### Opgeleverd

| Versie | Inhoud |
|---|---|
| 0.1 (alpha) | Stabiele MCP-server, basisontologie, basisvalidator, basisqueryuitvoering |
| 0.2 (beta) | Uitvoering via POST, Speedy als standaard met Virtuoso-fallback, dataset-semantiek, betere validatie, live statistieken en padverkenning, Network of Terms, GeoJSON-export |
| 0.5 (beta) | Auditrelease: tools voor gemeente, oppervlakte en BRK-spatial join, MASS-dataset, MCP Resources en Prompts, gestructureerde logging, beperkingen op parameters op schemaniveau, offline pytest-suite |
| 0.6 (beta) | Datasets Afbeeldingen en Bibliotheek, `verwijzingen`, de vaste regel over formeel standpunt (31 tools) |
| 0.6.1 (beta) | Automatische routing van `query_sparql` naar het juiste endpoint, `MIXED_ENDPOINTS` |
| 0.7.0 (beta) | Gemeentegeschiedenis als vijfde dataset (32 tools), foto's gevonden via rijksmonumentnummer, Bibliotheek opnieuw gemeten, gedeelde `execute_with_fallback()` |

De oorspronkelijk geplande aparte queryplanner-module is laten vallen ten
gunste van het mogelijkhedenmodel dat onder "Systeemarchitectuur" is
beschreven: de client/het LLM bouwt de SPARQL-query zelf op uit de
beschikbare tools, gestuurd door `WORKFLOW_INSTRUCTIONS`. De eerdere
roadmapitems "patroonbibliotheek", "automatische querytemplates" en
"benchmarksuite" zijn daarom als zodanig niet gepland; de benchmarkscenario's
bestaan als handmatige documenten en moeten een geautomatiseerde live suite
worden (zie hieronder).

---

#### Versie 1.0

Versie 1.0 is eerder een belofte dan een aantal features: wat vandaag werkt
blijft werken, afwijkingen worden aangekondigd, en iemand is verantwoordelijk.
Voorgestelde releasecriteria (elk toetsbaar met ja/nee):

1. **Publiek contract vastgelegd.** Tools, parameters, resultaatvorm,
   foutcodes, resources en prompts zijn beschreven; semantic versioning en een
   deprecation-beleid staan in de repository; een contracttest faalt bij een
   onopgemerkte wijziging.
2. **Geen bekende stille fouten.** Elke bekende valkuil van "geeft stilzwijgend
   niets of het verkeerde terug" is afgedekt door de validator, de routing of
   de documentatie.
3. **Correctheid wordt bewaakt.** Een nachtelijke live regressiesuite is
   groen; gedateerde beweringen in `semantics.py` en toolbeschrijvingen worden
   periodiek opnieuw geteld; de meegeleverde ontologie wordt vergeleken met
   upstream.
4. **De gehoste variant is verantwoord.** Niet-blokkerend bij gelijktijdig
   gebruik, met rate limiting, bewaking, een gedefinieerd beschikbaarheidsdoel
   en een geharde containerimage.
5. **Reproduceerbare releases.** Tags, changelog, publicatie (PyPI en/of
   container), vastgezette en geteste dependencies, één bron voor het
   versienummer.
6. **Kwaliteitsnet.** CI op Linux en Windows, een end-to-end-test via het
   MCP-protocol, typecontrole, een ondergrens voor coverage.
7. **Eén consistente documentatieset.** Quick start per client, referentie
   gegenereerd uit de code, beperkingen toegelicht, geen tegenstrijdigheden.
8. **Governance op orde.** Eigenaar en status (prototype, pilot of productie),
   ondersteuningsroute, afspraak met de databeheerders van de RCE over
   bronwijzigingen, gebruiksvoorwaarden, `SECURITY.md`.

De werkpakketten achter deze criteria staan beschreven in het document
"RCE CHO MCP: route naar versie 1.0" (`docs/RCE-CHO-MCP-route-naar-v1.0.docx`);
de systeembeschrijving waarop het voortbouwt is
`docs/RCE-CHO-MCP-systeembeschrijving.docx`.

---

### Testen

Twee aanvullende lagen:

* **`tests/test_*.py`** (pytest, uit te voeren via `pytest`): snelle,
  volledig offline unit-/registratietests (204 tests in 16 bestanden) --
  query-opbouw, parsing, validatorcontroles, routing, en dat elke
  tool/resource/prompt is geregistreerd met het schema en de annotaties die
  hij moet hebben. Geen live SPARQL-aanroepen; netwerkgedrag is gemockt of
  fixture-gebaseerd. Dit is het regressienet voor de pure logica (het had de
  variabele-shadowingbug in `format_results()` die in de releasegeschiedenis
  is beschreven direct bij het introduceren gevangen).
* **Benchmarkvragen** (`tests/benchmark_*.md`): handmatig uit te voeren
  scenario's op het live endpoint. Elke benchmark bevat een vraag in
  natuurlijke taal, de verwachte modellering, een verwacht resultaat en
  opmerkingen. Ze worden niet automatisch uitgevoerd en hun verwachte
  aantallen dateren van het moment van schrijven (elk bestand vermeldt de
  datum van de laatste verificatie); ze omzetten naar een geautomatiseerde
  live suite is een werkpakket voor 1.0. `termennetwerk.py` en
  `http_server.py` hebben nog geen eigen testbestand.

Samen zorgen ze dat toekomstige verbeteringen de kwaliteit nooit verlagen, op
twee verschillende snelheden: pytest bij elke wijziging, benchmarks voor
gedrag van het live endpoint dat niet weg te mocken is.

---

### Open source

Het project wordt ontwikkeld als open-source-referentie-implementatie.

Doelen:

* leesbare code

* duidelijke documentatie

* reproduceerbare voorbeelden

* transparante ontwikkeling

Het project is niet verbonden aan de Rijksdienst voor het Cultureel Erfgoed.

Het gebruikt het openbaar beschikbare RCE CHO Linked Data-endpoint.

---

### Visie op de lange termijn

Het doel op de lange termijn is niet simpelweg een MCP-server.

Het doel is een herbruikbare architectuur te creëren om via natuurlijke taal
met Linked Open Data te werken.

Hoewel de eerste implementatie zich richt op de dataset met Nederlandse
cultuurhistorische objecten, moet dezelfde architectuur uiteindelijk
aanvullende cultuurhistorische datasets kunnen ondersteunen door de ontologie-
en dataset-semantiekmodules te vervangen en de validatie-, routing- en
uitvoeringslagen ongewijzigd te laten.

---

## English

### RCE CHO MCP

Version: 0.7.0-beta

---

### Vision

The RCE CHO MCP project provides a natural language interface to the Dutch Cultural Heritage Objects (CHO) Linked Data endpoint.

The goal is not simply to generate SPARQL queries. The goal is to enable researchers, heritage professionals, information specialists and software developers to explore Dutch cultural heritage data without requiring detailed knowledge of SPARQL or the CEO ontology.

The MCP server acts as an intelligent bridge between a Large Language Model and the RCE CHO SPARQL endpoint.

---

### Design Principles

The project follows several principles.

#### Domain first

The ontology is the source of truth.

The language model must never invent classes, properties or query paths.

---

#### Small responsibilities

Every module has exactly one responsibility.

Examples:

* endpoint communication
* validation
* ontology knowledge
* query planning
* result formatting

---

#### Explainable behaviour

Every SPARQL query should be understandable.

The system should always be able to explain:

* why a class was chosen
* why a property was chosen
* why a UNION was used
* why DISTINCT was required

Nothing should be "magic".

---

#### Safe by default

The MCP should prevent common mistakes before they reach the endpoint.

Examples include:

* missing FROM clause
* invalid query order
* forbidden prefixes
* invalid properties
* unsupported ontology paths

---

#### Reusable

The project should not depend on one specific LLM.

Claude may currently provide the best results, but the architecture should also support future MCP clients such as ChatGPT, Gemini or others.

---

### System Architecture

```
User

↓

MCP client (e.g. Claude Desktop, Claude Code)

↓

MCP Server (ontology, live stats/exploration, dataset semantics,
concept resolution, validation and execution -- exposed as
independent tool/resource/prompt capabilities, not a fixed pipeline)

↓

RCE CHO SPARQL endpoint ("Speedy", with "Virtuoso" fallback)
RCE MASS SPARQL endpoint (maritime heritage, separate dataset)
RCE Afbeeldingen SPARQL endpoint (image library, separate dataset)
RCE Bibliotheek SPARQL endpoint (library catalogue, separate dataset)
RCE Gemeentegeschiedenis SPARQL endpoint (municipal history from 1812,
  with a Virtuoso service for spatial queries)
Kadaster KKG SPARQL endpoint (cadastral spatial join)
NDE Network of Terms (GraphQL, concept search)

↓

Natural language response
```

There is no query planner and no enforced ordering: the MCP exposes
capabilities, and the client (the LLM) decides which tools to call and in
what order, guided by `WORKFLOW_INSTRUCTIONS` in `prompts.py`. See "Design
principle" in the README. Besides tools, the server also exposes a handful
of MCP Resources (static reference data, browsable without a tool call) and
two MCP Prompts (pre-built workflow starters) -- see `docs/CAPABILITIES.md`.
The server currently exposes 32 tools, 5 resources and 2 prompts.

Because the data lives on several endpoints, `query_sparql` looks at the
graph IRIs in a query and routes it to the endpoint those graphs belong to
(`routing.py`). A query that mixes graphs of different endpoints, or uses
`SERVICE` federation between RCE endpoints, is rejected with
`MIXED_ENDPOINTS` and a two-step alternative.

---

### Project Structure

```
rce-cho-mcp/

docs/

    architecture.md, CAPABILITIES.md, INSTALL.md, CLAUDE_DESKTOP.md,
    LM_STUDIO.md, releasenotesv*.md

examples/

    reference_client/ (small example client, not part of the server)

tests/

    test_*.py (pytest, no network -- see "Testing" below)

    benchmark_*.md (manual live-endpoint scenarios)

src/

    rce_cho_mcp/

        server.py

        http_server.py

        config.py

        graphs.py

        references.py

        resolver.py

        routing.py

        semantics.py

        sparql.py

        stats.py

        area.py

        gemeente.py

        brk_spatial.py

        queries.py

        pitfalls.py

        limits.py

        termennetwerk.py

        validator.py

        prompts.py

        ontology/

            loader.py

            registry.py

            api.py

            CEO_RCE.ttl
```

Note: `http_server.py` runs the server over Streamable HTTP for deployments
like Render, instead of stdio.

---

### Responsibilities

#### server.py

Registers the MCP server, every one of the 32 tools (`@mcp.tool()`, all
marked `readOnlyHint`), a handful of MCP Resources (`@mcp.resource()`, static
reference data at `rce-cho://...` URIs) and two MCP Prompts
(`@mcp.prompt()`, pre-built workflow starters). Contains no business
logic itself -- each tool delegates to the module responsible for that
capability. Limit-style parameters use `Annotated[int, Field(ge=..., le=...)]`
so the MCP client's own schema validation rejects an out-of-range value
before the tool function runs, rather than relying only on each
module's internal clamping.

---

#### http_server.py

Runs the server over Streamable HTTP (used in production, e.g. on
Render) instead of stdio.

---

#### config.py

Environment-driven configuration: the endpoint URLs of all datasets (CHO
with its fallback service, MASS, Afbeeldingen, Bibliotheek,
Gemeentegeschiedenis with its service, Kadaster KKG), the default graph,
the Network of Terms endpoint and the `User-Agent`. Twelve environment
variables in total; `PORT` and `HOST` are read by `http_server.py` only.

---

#### ontology/ (loader.py, registry.py, api.py)

Loads and queries the bundled CEO ontology (`CEO_RCE.ttl`): classes,
properties, domains/ranges, labels and comments. Static -- describes
what the ontology *defines*, not what the live data contains.

---

#### references.py

Single source for the `verwijzingen` tool, the `rce-cho://verwijzingen`
resource and the README table: links to the Linked Data Voorziening (LDV)
of the RCE (frontend, SPARQL editor and endpoint per dataset) and to the
CEO ontology. Reads the version and date from the header of the bundled
`CEO_RCE.ttl` so the reference cannot drift from the file.

---

#### routing.py

Decides on which endpoint a query runs, based on the graph IRIs in
`GRAPH`, `FROM` and `FROM NAMED` clauses. A graph that belongs to
Afbeeldingen, Bibliotheek, MASS or Gemeentegeschiedenis sends the query to
that dataset; mixed graphs or `SERVICE` federation between RCE endpoints
raise `MixedEndpointsError` (reported as `MIXED_ENDPOINTS`). Needed because
the CHO endpoint answers a graph it does not know with 0 results instead of
an error. For Gemeentegeschiedenis a query that uses a `geof:` function runs
on the dataset's Virtuoso service first, because the Speedy endpoint does
not know those functions.

---

#### stats.py

Live dataset statistics and empirical path exploration: dataset-wide
totals, per-class/per-property instance counts, and forward/backward
predicate discovery sampled from live instances. Complements `ontology/`
with what is *actually present* in the data.

---

#### resolver.py

Resolves SKOS `prefLabel`s to concept URIs within known named graphs,
and describes an arbitrary resource URI (all its predicates and values).

---

#### gemeente.py

Resolves a municipality name to its OWMS concept URI (disambiguated
against same-named provinces/cadastral municipalities), reports municipal
mergers (end date, successor, abolished predecessors), and combines
that with the right graph and (for `class_name="Rijksmonument"`) a
default legal-status filter to list objects in a municipality in one
call. Not limited to Rijksmonument: the municipality link itself works
for any class, including archaeological ones (`ArcheologischOnderzoeksgebied`,
`Vondstlocatie`), but `ceo:heeftJuridischeStatus`/`ceo:heeftMonumentAard`
only exist on Rijksmonument (rdfs:domain), so a status/aard filter on any
other class returns an explicit error instead of a silent empty result.

---

#### area.py

Computes monument surface area on the fly from polygon geometry
(`geof:area()`), for the subset of monuments without a materialized
area field, using a two-stage subquery (via `queries.py`) to avoid the
`ORDER BY` + `OPTIONAL` timeout.

---

#### brk_spatial.py

Spatial join between RCE monument geometry and Kadaster KKG parcels,
as a geometrically verified alternative to RCE's own (not guaranteed
complete) BRK relation.

---

#### queries.py

Shared SPARQL query-building helper for the two-stage subquery pattern
(inner `SELECT DISTINCT` without `OPTIONAL`, outer query adding name/
rijksmonumentnummer via `OPTIONAL` on the already-limited candidate
set) used by both `area.py` and `gemeente.py`. The name lookup tries two
paths: `ceo:heeftNaam`/`ceo:naam` (Rijksmonument only) and
`ceo:heeftLocatieAanduiding`/`ceo:locatienaam` (works on any
`CultuurhistorischObject`, e.g. archaeological classes that have no
`heeftNaam`) -- safe to combine, verified never more than one distinct
name per object on either path.

---

#### pitfalls.py

Canonical Dutch warning snippets for recurring query pitfalls (language-
tagged labels, the `ORDER BY`+`OPTIONAL` two-stage-subquery remedy, the
cartesian-product warning), shared by `validator.py`, `sparql.py`,
`resolver.py` and `prompts.py` instead of each repeating its own copy.

---

#### limits.py

Shared result-limit tiers (e.g. `LIST_MAX_LIMIT`) for tools that return
a bounded sample/list, so similarly-weighted tools don't end up with
arbitrarily different limits.

---

#### semantics.py

Interpretation rules for dataset semantics, as 17 topics: functions, legal
status, monument aard, names, descriptions, identifiers, addresses, geometry,
kadaster, archaeology, formeel standpunt (formal position), municipalities, municipal history,
maritime heritage, images, library and REST wrappers -- the paths and
pitfalls a client needs to query these correctly. Also the source of the
known value URIs used by `gemeente.py` and `area.py`. This is the largest
module (about 1,800 lines) and the main place where hard-coded, dated
knowledge lives.

---

#### graphs.py

Registry of the known CHO named graphs (29, of which 2 are not queryable)
and of the graphs of the other datasets (Afbeeldingen, Bibliotheek, MASS,
Gemeentegeschiedenis), which exist on their own endpoint only.

---

#### termennetwerk.py

Client for the public NDE Network of Terms GraphQL API: fuzzy,
synonym-aware concept search (CHT, ABR, Wikidata, AAT) and reverse
URI-to-label lookup.

---

#### validator.py

Checks a SPARQL query against known RCE CHO pitfalls before execution:
unsafe label filters, forbidden prefixes, untyped numeric literals,
`ORDER BY`+`OPTIONAL` timeouts, cartesian-product risk, `GROUP BY`
overflow, GeoSPARQL timeout patterns, and query-clause ordering. Does
not validate classes or properties against the ontology.

---

#### sparql.py

Executes SPARQL against the RCE CHO endpoint (POST, with a Speedy ->
Virtuoso fallback through the shared `execute_with_fallback()`, and
HTTP-error classification), formats results as
text, and converts SELECT results with a WKT variable into GeoJSON.
`post_sparql()` is the shared, endpoint-agnostic POST primitive also
used directly for the MASS, Afbeeldingen and Bibliotheek endpoints
(`query_sparql_mass`, `query_sparql_afbeeldingen` and
`query_sparql_bibliotheek` in `server.py`) and the Kadaster KKG endpoint
(`brk_spatial.py`); Gemeentegeschiedenis goes through `routing.py`. Logs
every outbound request (endpoint, duration, fallback triggers) via the
standard `logging` module, to stderr. `sparql_text_errors`/
`sparql_dict_errors` are decorators shared by most tools in `server.py`
for consistent error formatting and logging, supporting both sync and
async tool functions.

---

#### prompts.py

Contains `WORKFLOW_INSTRUCTIONS`, the server-level guidance (passed to
FastMCP's `instructions=`) covering the role of the server, routing per
dataset, the three fixed interpretation rules (formal position, Archis2
numbers, municipal mergers), tool ordering, dataset-semantics patterns and
SPARQL design rules.

---

### Processing Pipeline

There is no fixed pipeline the client must follow -- see "System
Architecture" above. In practice, most questions touch these capabilities,
loosely in this order, as guided by `WORKFLOW_INSTRUCTIONS`:

```
Question

↓

Ontology / live-stats context (what classes, properties and paths exist)

↓

Concept resolution (natural-language terms -> concept URIs)

↓

SPARQL construction (by the client/LLM, not a planner module)

↓

Validation

↓

Execution

↓

Answer
```

### Development Strategy

The project evolves in small stable releases. Release notes per version
are in `docs/releasenotesv*.md`.

#### Delivered

| Version | Content |
|---|---|
| 0.1 (alpha) | Stable MCP server, basic ontology, basic validator, basic query execution |
| 0.2 (beta) | POST-based execution, Speedy default with Virtuoso fallback, dataset semantics, improved validation, live statistics and path exploration, Network of Terms, GeoJSON export |
| 0.5 (beta) | Audit release: municipality, area and BRK spatial-join tools, MASS dataset, MCP Resources and Prompts, structured logging, schema-level parameter constraints, offline pytest suite |
| 0.6 (beta) | Afbeeldingen and Bibliotheek datasets, `verwijzingen`, the fixed rule on formal position (31 tools) |
| 0.6.1 (beta) | Automatic routing of `query_sparql` to the right endpoint, `MIXED_ENDPOINTS` |
| 0.7.0 (beta) | Gemeentegeschiedenis as fifth dataset (32 tools), photos found by rijksmonumentnummer, Bibliotheek re-measured, shared `execute_with_fallback()` |

The originally planned dedicated query-planner module was dropped in favour
of the capabilities model described under "System Architecture": the
client/LLM builds the SPARQL query itself from the exposed tools, guided by
`WORKFLOW_INSTRUCTIONS`. The earlier roadmap items "pattern library",
"automatic query templates" and "benchmark suite" are therefore not planned
as such; the benchmark scenarios exist as manual documents and are to
become an automated live suite (see below).

---

#### Version 1.0

Version 1.0 is a promise rather than a feature count: what works today keeps
working, deviations are announced, and someone is responsible. Proposed
release criteria (each one is testable yes/no):

1. **Public contract recorded.** Tools, parameters, result shape, error
   codes, resources and prompts are described; semantic versioning and a
   deprecation policy are in the repository; a contract test fails on an
   unnoticed change.
2. **No known silent failures.** Every known "silently returns nothing or
   the wrong thing" pitfall is covered by the validator, the routing or the
   documentation.
3. **Correctness is monitored.** A nightly live regression suite is green;
   dated claims in `semantics.py` and tool descriptions are re-counted
   periodically; the bundled ontology is compared with upstream.
4. **The hosted variant is responsible.** Non-blocking under concurrent
   use, rate limited, monitored, with a defined availability target and a
   hardened container image.
5. **Reproducible releases.** Tags, changelog, publication (PyPI and/or
   container), pinned and tested dependencies, one source for the version
   number.
6. **Quality net.** CI on Linux and Windows, an end-to-end test through the
   MCP protocol, type checking, a coverage floor.
7. **One consistent documentation set.** Quick start per client, reference
   generated from the code, limitations explained, no contradictions.
8. **Governance in place.** Owner and status (prototype, pilot or
   production), support route, agreement with the RCE data owners about
   source changes, terms of use, `SECURITY.md`.

The work packages behind these criteria are described in the document
"RCE CHO MCP: route naar versie 1.0" (`docs/RCE-CHO-MCP-route-naar-v1.0.docx`);
the system description it builds on is `docs/RCE-CHO-MCP-systeembeschrijving.docx`.

---

### Testing

Two complementary layers:

* **`tests/test_*.py`** (pytest, run via `pytest`): fast, fully offline
  unit/registration tests (204 tests in 16 files) -- query building,
  parsing, validator checks, routing, and that every tool/resource/prompt
  is registered with the schema and annotations it should have. No live SPARQL calls; network behaviour
  is mocked or fixture-based. This is the regression net for the pure
  logic (it would have caught the `format_results()` variable-shadowing
  bug described in the release history as soon as it was introduced).
* **Benchmark questions** (`tests/benchmark_*.md`): manually-run,
  live-endpoint scenarios. Each benchmark contains a natural language
  question, the expected modelling, an expected result and notes. They are
  not executed automatically and their expected numbers date from when they
  were written (each file states the date it was last verified); turning
  them into an automated live suite is a work package for 1.0.
  `termennetwerk.py` and `http_server.py` have no test file of their own yet.

Together these ensure future improvements never reduce quality, at two
different speeds: pytest on every change, benchmarks for live-endpoint
behaviour that can't be mocked away.

---

### Open Source

The project is developed as an open-source reference implementation.

Goals:

* readable code

* clear documentation

* reproducible examples

* transparent development

The project is not affiliated with the Rijksdienst voor het Cultureel Erfgoed.

It uses the publicly available RCE CHO Linked Data endpoint.

---

### Long-term Vision

The long-term goal is not simply an MCP server.

The goal is to create a reusable architecture for interacting with Linked Open Data through natural language.

Although the first implementation targets the Dutch Cultural Heritage Objects dataset, the same architecture should eventually support additional cultural heritage datasets by replacing the ontology and dataset-semantics modules while keeping the validator, routing and execution layers unchanged.
