from typing import Annotated

from mcp.server.fastmcp import Context, FastMCP
from pydantic import Field

from rce_cho_mcp.area import format_largest_by_area, largest_by_area
from rce_cho_mcp.brk_spatial import _MAX_CANDIDATE_ROWS, format_percelen_via_spatial_join
from rce_cho_mcp.brk_spatial import percelen_via_spatial_join as _percelen_via_spatial_join
from rce_cho_mcp.config import (
    AFBEELDINGEN_SPARQL_ENDPOINT,
    BIBLIOTHEEK_SPARQL_ENDPOINT,
    MASS_SPARQL_ENDPOINT,
)
from rce_cho_mcp.gemeente import (
    format_herindeling,
    format_monumenten_in_gemeente,
    gemeente_herindeling,
)
from rce_cho_mcp.gemeente import monumenten_in_gemeente as _monumenten_in_gemeente
from rce_cho_mcp.gemeente import resolve_gemeente as _resolve_gemeente
from rce_cho_mcp.graphs import format_graphs
from rce_cho_mcp.limits import LIST_MAX_LIMIT
from rce_cho_mcp.ontology.api import (
    describe_class,
    describe_property,
    search_ontology,
    statistics,
)
from rce_cho_mcp.prompts import WORKFLOW_INSTRUCTIONS
from rce_cho_mcp.references import format_references
from rce_cho_mcp.resolver import describe_resource, resolve_label
from rce_cho_mcp.routing import (
    MixedEndpointsError,
    execute_on_dataset,
    execute_routed,
    routing_note,
)
from rce_cho_mcp.semantics import format_topic, format_topics
from rce_cho_mcp.sparql import (
    format_results,
    post_sparql,
    rd_to_wgs84,
    sparql_dict_errors,
    sparql_text_errors,
    to_geojson,
)
from rce_cho_mcp.stats import (
    class_partitions,
    dataset_totals,
    explore_class_paths,
    explore_incoming_paths,
    format_class_partitions,
    format_class_paths,
    format_incoming_paths,
    format_property_partitions,
    format_totals,
    property_partitions,
)
from rce_cho_mcp.termennetwerk import lookup_terms, search_terms
from rce_cho_mcp.validator import format_validation_report, validate_sparql

mcp = FastMCP("RCE CHO SPARQL", instructions=WORKFLOW_INSTRUCTIONS)


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def ping() -> str:
    """Test of de MCP-server bereikbaar is."""
    return "RCE CHO MCP werkt."

@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def verwijzingen() -> str:
    """Geef de verwijzingen naar de bronnen achter deze server: de Linked
    Data Voorziening (LDV) van de RCE -- de frontend op
    linkeddata.cultureelerfgoed.nl en de SPARQL-endpoints per dataset (CHO,
    MASS, Afbeeldingen, Bibliotheek, Gemeentegeschiedenis) -- en de
    CEO-ontologie (ontologie-URI,
    namespace, het bronbestand CEO_RCE.ttl en de versie van de gebundelde
    kopie).

    Gebruik dit wanneer de gebruiker vraagt waar de data vandaan komt, de
    data zelf wil bekijken, een query zelf wil uitvoeren in de
    SPARQL-editor, of de ontologie wil inzien. Geen netwerkaanroep.
    """
    return format_references()


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def graphs_list() -> str:
    """Toon bekende CHO named graphs, plus de graphs van de aparte
    RCE-datasets Afbeeldingen, Bibliotheek en Gemeentegeschiedenis (eigen
    endpoint en eigen tool; MASS heeft geen graph-restrictie nodig)."""
    return format_graphs()

@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def ontology_statistics() -> str:
    """Geef statistieken over de ingelezen CEO-ontologie."""
    stats = statistics()
    return (
        "CEO-ontologie geladen.\n"
        f"Classes: {stats['classes']}\n"
        f"Properties: {stats['properties']}"
    )

@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
@sparql_text_errors()
async def dataset_statistics(ctx: Context) -> str:
    """Geef live datasettotalen: triples, entiteiten, klassen en properties.

    In tegenstelling tot ontology_statistics() (telt wat er in het gebundelde
    ontologiebestand is gedefinieerd) telt dit wat er daadwerkelijk in de
    live, dagelijks ververste data staat. Dit zijn vier opeenvolgende
    full-dataset scans (~58 miljoen triples) en kunnen samen ruim een minuut
    duren, soms tot een paar minuten -- deze tool rapporteert daarom
    voortgang (via ctx.report_progress()) na elke van de vier deelqueries,
    zodat een client kan tonen dat er nog gewerkt wordt.
    """
    return format_totals(await dataset_totals(on_step=ctx.report_progress))


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
@sparql_text_errors()
def class_instance_counts(
    only_ceo: bool = True,
    limit: Annotated[int, Field(ge=1, le=1000)] = 100,
) -> str:
    """Telt per klasse het aantal instanties in de live dataset.

    Toont ook welke ontologieklassen NIET in de data voorkomen: klassen die
    in ontology_describe_class() bestaan maar hier ontbreken hebben nul
    instanties in de praktijk. Full-dataset GROUP BY-scan, kan tot ongeveer
    een minuut duren.

    only_ceo: beperk tot klassen in de CEO-namespace (standaard True). Zet
    op False om ook infrastructuurklassen te zien (owl:Class, skos:Concept, ...).
    limit: maximum aantal getoonde klassen (1-1000).
    """
    return format_class_partitions(class_partitions(only_ceo=only_ceo, limit=limit))


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
@sparql_text_errors()
def property_usage_counts(
    only_ceo: bool = True,
    limit: Annotated[int, Field(ge=1, le=1000)] = 100,
) -> str:
    """Telt per property het aantal triples in de live dataset.

    Properties met lage aantallen zijn dun gevuld -- relevant om in te
    schatten of een querypad kansrijk is voordat je 'm schrijft. Full-dataset
    GROUP BY-scan, kan tot ongeveer een minuut duren.

    only_ceo: beperk tot properties in de CEO-namespace (standaard True). Zet
    op False om ook infrastructuurproperties te zien (rdf:type, skos:prefLabel, ...).
    limit: maximum aantal getoonde properties (1-1000).
    """
    return format_property_partitions(property_partitions(only_ceo=only_ceo, limit=limit))


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
@sparql_text_errors()
def explore_class(
    class_uri: str,
    sample_size: Annotated[int, Field(ge=100, le=10_000)] = 1000,
) -> str:
    """Ontdekt welke predicaten vanaf een klasse vertrekken en waar ze
    naartoe leiden (doelklasse of datatype), op basis van een steekproef
    van instanties.

    Gebruik dit om iteratief door de graaf te navigeren bij het opbouwen van
    een querypad: start bij de klasse van de vraag, volg het relevante
    predicaat naar de doelklasse, en verken die opnieuw tot je bij de
    gewenste waarde (literal) bent. In tegenstelling tot
    ontology_describe_class() (statisch) is dit empirisch: het toont ook
    paden die niet in de ontologie gedocumenteerd staan. De getoonde
    aantallen gelden alleen binnen de steekproef, niet voor de hele dataset.

    class_uri: volledige URI van de te verkennen klasse, bijv.
    https://linkeddata.cultureelerfgoed.nl/def/ceo#Rijksmonument
    sample_size: aantal instanties in de steekproef (100-10000).
    """
    return format_class_paths(explore_class_paths(class_uri, sample_size=sample_size))


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
@sparql_text_errors()
def explore_incoming(
    class_uri: str,
    sample_size: Annotated[int, Field(ge=100, le=10_000)] = 1000,
) -> str:
    """Ontdekt vanuit welke klassen en via welke predicaten er naar
    instanties van deze klasse wordt verwezen (achteruit navigeren).

    Gebruik dit voor vragen waarbij het pad omgekeerd loopt, zoals "bij
    welk complex hoort dit rijksmonument": verken inkomend op Rijksmonument
    en je vindt Complex -> heeftRijksmonument. De getoonde aantallen gelden
    alleen binnen de steekproef, niet voor de hele dataset.

    class_uri: volledige URI van de te verkennen klasse.
    sample_size: aantal instanties in de steekproef (100-10000).
    """
    return format_incoming_paths(explore_incoming_paths(class_uri, sample_size=sample_size))


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def ontology_search(term: str) -> str:
    """Zoek classes en properties in de CEO-ontologie op naam/trefwoord.

    Dit doorzoekt alleen de schema-definitie (class- en property-namen), geen
    SKOS-concepten of labels in de data. Zoek je een concept/label (bv. een
    functie, plaatsnaam of thesaurusterm), gebruik dan resolve_concept_label()
    of zoek_concept_termennetwerk().
    """
    return search_ontology(term)


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def ontology_describe_class(class_name: str) -> str:
    """Beschrijf een CEO-class op basis van de ingelezen ontologie."""
    return describe_class(class_name)

@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def ontology_describe_property(property_name: str) -> str:
    """Beschrijf een CEO-property op basis van de ingelezen ontologie."""
    return describe_property(property_name)

@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def semantics_list_topics() -> str:
    """Toon beschikbare dataset-semantiek onderwerpen."""
    return format_topics()

@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def semantics_describe_topic(topic: str) -> str:
    """Geef interpretatieregels voor een dataset-semantiek onderwerp."""
    return format_topic(topic)

@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def resolve_concept_label(label: str, graph_name: str = "owms", lang: str = "nl") -> str:
    """Resolveer een SKOS prefLabel in een specifieke named graph.

    Gebruik graph_name="owms" alleen voor overheidstermen zoals gemeenten en provincies.
    Gebruik deze tool niet blind voor functies, juridische status of monumentaard.
    Raadpleeg eerst semantics_describe_topic() en graphs_list() wanneer je niet weet
    in welke graph een concept staat.

    BELANGRIJK: skos:prefLabel-waarden zijn taalgetagd (bv. "Zwolle"@nl). Filter
    of match nooit rechtstreeks op een label-string in zelfgeschreven SPARQL
    (bv. FILTER(?label = "Zwolle") of FILTER(?label IN (...))) — dat matcht een
    taalgetagde RDF-term niet en geeft stil 0 resultaten, zonder foutmelding.
    Gebruik altijd eerst deze tool om de concept-URI op te halen, en filter of
    join daarna op die URI in plaats van op de labeltekst.
    """
    try:
        matches = resolve_label(label, graph_name=graph_name, lang=lang)
    except (ValueError, RuntimeError) as e:
        return f"Fout bij resolven van label '{label}': {e}"

    if not matches:
        return f"Geen concept gevonden voor label '{label}' in graph:{graph_name}."

    lines = [f"{len(matches)} match(es) gevonden voor '{label}' in graph:{graph_name}:"]

    for match in matches:
        types = ", ".join(match["types"]) if match["types"] else "onbekend"
        lines.append(f"- {match['uri']} (type: {types})")

    return "\n".join(lines)

@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def resolve_gemeente(gemeente: str) -> str:
    """Resolveer een gemeentenaam naar zijn OWMS concept-URI.

    Anders dan resolve_concept_label(label, graph_name="owms") filtert dit
    altijd op rdf:type owms:Gemeente, zodat een gelijknamige provincie of
    kadastrale gemeente niet als kandidaat meekomt -- bv. skos:prefLabel
    "Utrecht"@nl matcht in de owms-graph zonder dit typefilter drie
    concepten (gemeente, provincie, kadastrale gemeente), elk met hetzelfde
    label. Geeft een foutmelding bij nul of meerdere matches in plaats van
    te gokken.

    Gebruik dit vóór een handgeschreven SPARQL-query die filtert op gemeente
    via ceo:heeftBasisregistratieRelatie/ceo:heeftGemeente. Voor de
    combinatie "monumenten in gemeente X" (inclusief de juiste graph en een
    standaard juridische-statusfilter) kan monumenten_in_gemeente() vaak de
    handgeschreven query helemaal vervangen.

    GEMEENTELIJKE HERINDELINGEN: de gemeentekoppeling in de RCE-data is bij
    herindelingen niet volledig en niet altijd naar de juiste gemeente
    omgezet (61 opgeheven gemeenten zijn nog in gebruik: Voorne aan Zee
    heeft zelf 0 objecten, alle 448 actieve rijksmonumenten staan op
    voorganger Westvoorne; afgevoerde objecten en archeologie staan vaak nog
    op de oude gemeente -- geverifieerd 2026-11-17). Deze tool meldt daarom ook
    of de gemeente is opgeheven (met einddatum en opvolger) en geeft de
    URI's van opgeheven voorgangers. Neem die voorgangers mee in een
    handgeschreven gemeentefilter (VALUES), anders mis je stil objecten. Zie
    semantics_describe_topic('gemeenten').
    """
    result = _resolve_gemeente(gemeente)
    if "error" in result:
        extra = result.get("kandidaten")
        if extra:
            return result["error"] + "\nKandidaten:\n" + "\n".join(extra)
        return result["error"]
    lines = [f"{result['naam']}: {result['uri']}"]
    try:
        lines += format_herindeling(result["naam"], gemeente_herindeling(result["uri"]))
    except (RuntimeError, OSError) as e:
        # De URI zelf is al gevonden; de herindelingsgegevens zijn aanvullend
        # en mogen de lookup niet laten mislukken (urllib-fouten zijn OSError).
        lines.append(
            "Herindelingsgegevens konden niet worden opgehaald "
            f"({type(e).__name__}); controleer zelf op opgeheven voorgangers, "
            "zie semantics_describe_topic('gemeenten')."
        )
    return "\n".join(lines)


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
@sparql_text_errors()
def monumenten_in_gemeente(
    gemeente: str,
    juridische_status: str = "rijksmonument",
    class_name: str = "Rijksmonument",
    monument_aard: str | None = None,
    limit: Annotated[int, Field(ge=1, le=LIST_MAX_LIMIT)] = 50,
    inclusief_voorgangers: bool = True,
) -> str:
    """Tel en toon objecten in een gemeente, met automatische
    gemeente-resolutie, de juiste graph en (voor Rijksmonument) een
    standaard juridische-statusfilter -- combineert in één aanroep wat
    anders drie losse, foutgevoelige stappen zijn (resolve_concept_label op
    owms, GRAPH instanties-rce onthouden, handmatig heeftJuridischeStatus
    toevoegen).

    RDFS-gezien is de gemeentekoppeling via
    ceo:heeftBasisregistratieRelatie/ceo:heeftGemeente niet Rijksmonument-
    specifiek, maar in de PRAKTIJK is hij alleen betrouwbaar gevuld bij
    class_name "Rijksmonument" (~100%), "ArcheologischOnderzoeksgebied"
    (~91%) en "Vondstlocatie" (~91%) -- geverifieerd 2026-11-06. Gebruik
    dit pad voor archeologische onderzoeksgebieden -- ga NIET uit van het
    Rijksmonument-only ceo:gemeentenaam-tekstveld (domain ceo:BRKRelatie,
    onbetrouwbaar en niet aanwezig op andere classes) of van een BAG-
    woonplaatsnaam als gemeentefilter. Bij "ArcheologischComplex",
    "ArcheologischTerrein", "Grondsporen", "Vondsten", "Complex" en
    "Gezicht" is deze koppeling vrijwel altijd leeg -- het resultaat bevat
    dan een "WAARSCHUWING"-regel met een alternatief (meestal: filter op de
    bovenliggende class via ceo:ligtInObject/ceo:bevatObject, zie
    semantics_describe_topic('archaeology')).

    gemeente: gemeentenaam (bv. "Utrecht", "'s-Hertogenbosch"). Wordt
    automatisch gedisambigueerd tegen gelijknamige provincies/kadastrale
    gemeenten (zie resolve_gemeente()) en opgelost naar de concept-URI.
    juridische_status: "rijksmonument" (standaard, actief beschermd),
    "voorbeschermd", "geen rijksmonument", of "alle" om niet op status te
    filteren. Zie semantics_describe_topic('legal_status'). BELANGRIJK: dit
    filter bestaat in de ontologie alleen op ceo:Rijksmonument (rdfs:domain)
    -- bij elke andere class_name (bv. "ArcheologischOnderzoeksgebied")
    geef je hier expliciet "alle" mee, anders krijg je een foutmelding in
    plaats van (voorheen) stil 0 resultaten.
    class_name: CEO-class (standaard "Rijksmonument"; betrouwbaar gevuld
    bij ook "ArcheologischOnderzoeksgebied" en "Vondstlocatie" -- gebruik
    ontology_search() om andere classnamen te vinden, en lees de
    WAARSCHUWING in het resultaat bij een minder courante class).
    monument_aard: optioneel, "archeologisch" of "onroerend gebouwd" (zie
    semantics_describe_topic('monument_aard')) om binnen class_name="Rijksmonument"
    verder te filteren op ceo:heeftMonumentAard. Net als juridische_status
    bestaat dit alleen op Rijksmonument -- laat dit weg bij een andere
    class_name.
    limit: hoeveel rijen getoond worden in de steekproef (1-200); "Aantal"
    in het resultaat geldt voor de volledige gevonden set, niet alleen deze
    steekproef.
    inclusief_voorgangers: standaard True. De gemeentekoppeling in de
    RCE-data is bij herindelingen niet volledig omgezet, dus objecten hangen
    soms nog aan een opgeheven gemeente (alle actieve rijksmonumenten van
    Voorne aan Zee staan op Westvoorne; afgevoerde objecten en archeologische
    objecten staan vaak nog op de oude gemeente). Met True
    worden de volledig opgegane voorgangers van de gevraagde gemeente
    meegeteld, met een uitsplitsing per gemeente in het resultaat. Een
    voorganger die over meerdere gemeenten is verdeeld (bv. Haaren) wordt
    nooit automatisch meegeteld maar wel apart gemeld. Zet op False om
    alleen de letterlijk gevraagde gemeente te tellen. Neem de
    herindelingsregels uit het resultaat over in je antwoord. Zie
    semantics_describe_topic('gemeenten').

    Let op: dit filtert op de gemeente die RCE zelf aan het object koppelt
    (ceo:heeftBasisregistratieRelatie/ceo:heeftGemeente) -- als die
    koppeling ontbreekt of een object over een gemeentegrens heen ligt die
    RCE niet toont, mist deze tool dat object (zelfde beperking als
    percelen_via_spatial_join()).
    """
    return format_monumenten_in_gemeente(
        _monumenten_in_gemeente(
            gemeente,
            juridische_status=juridische_status,
            class_name=class_name,
            monument_aard=monument_aard,
            limit=limit,
            inclusief_voorgangers=inclusief_voorgangers,
        )
    )


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def zoek_concept_termennetwerk(
    term: str,
    sources: list[str] | None = None,
    genres: list[str] | None = None,
    max_resultaten: Annotated[int, Field(ge=1, le=100)] = 25,
) -> str:
    """Zoek SKOS-concepten op natuurlijke taal via het NDE Termennetwerk (Network of Terms).

    Anders dan resolve_concept_label() (exacte labelmatch binnen onze eigen graphs)
    doet dit een relevantie-gerangschikte zoekopdracht die ook altLabel-synoniemen
    meeneemt, en toont broader/narrower-termen. Gebruik dit wanneer je de exacte
    schrijfwijze van een CHT- of ABR-term niet kent, of om verwante termen te
    ontdekken (bv. "kerk" vindt via narrower ook "kapel").

    sources: lijst van bron-sleutels ('cht', 'abr', 'wikidata', 'aat') of volledige
    bron-URI's. Standaard: cht en abr (de RCE-thesauri).
    genres: optionele lijst van genre-URI's om binnen een bron te filteren; alleen
    ondersteund door bronnen met de GENRE_FILTER-feature (o.a. CHT, AAT, Wikidata).

    Retourneert per bron de gevonden concepten met uri, prefLabel, altLabel,
    definition en broader/narrower termen. Gebruik de gevonden URI in een SPARQL
    VALUES-filter, of controleer met resolve_concept_label() of de URI ook
    daadwerkelijk in onze eigen dataset voorkomt.
    """
    try:
        resultaten = search_terms(term, sources=sources, genres=genres, max_results=max_resultaten)
    except RuntimeError as e:
        return f"Fout bij zoeken in Termennetwerk: {e}"

    if not resultaten:
        return f"Geen bronnen doorzocht voor '{term}'."

    lines = [f"Zoekresultaten Termennetwerk voor '{term}':"]

    for bron in resultaten:
        naam = bron.get("source", {}).get("name", "onbekende bron")
        result = bron.get("result", {})

        if result.get("__typename") == "Error":
            lines.append(f"\n{naam}: fout — {result.get('message')}")
            continue

        termen = result.get("terms", [])
        lines.append(f"\n{naam} ({len(termen)} match(es)):")

        for t in termen:
            pref = "; ".join(t.get("prefLabel") or [])
            alt = "; ".join(t.get("altLabel") or [])
            lines.append(f"- {t['uri']}")
            lines.append(f"  prefLabel: {pref}" + (f" | altLabel: {alt}" if alt else ""))

            broader = t.get("broader") or []
            narrower = t.get("narrower") or []
            if broader:
                labels = ", ".join(
                    b["prefLabel"][0] if b.get("prefLabel") else b["uri"] for b in broader
                )
                lines.append(f"  broader: {labels}")
            if narrower:
                labels = ", ".join(
                    n["prefLabel"][0] if n.get("prefLabel") else n["uri"] for n in narrower
                )
                lines.append(f"  narrower: {labels}")

    return "\n".join(lines)

@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def lookup_termennetwerk_uri(uris: list[str]) -> str:
    """Vertaal een of meer externe concept-URI's terug naar leesbare labels, via het
    NDE Termennetwerk.

    Gebruik dit voor URI's buiten onze eigen dataset, bijvoorbeeld een
    skos:exactMatch-link naar Wikidata of AAT die je met describe_resource_uri()
    tegenkomt, of een CHT/ABR-URI waarvan je alleen de URI hebt onthouden.
    """
    try:
        resultaten = lookup_terms(uris)
    except RuntimeError as e:
        return f"Fout bij opzoeken in Termennetwerk: {e}"

    if not resultaten:
        return "Geen resultaten."

    lines = []
    for item in resultaten:
        uri = item.get("uri", "")
        bron = item.get("source") or {}
        result = item.get("result") or {}

        if "message" in bron:
            lines.append(f"{uri}: bron niet herkend ({bron['message']})")
            continue
        if "message" in result:
            lines.append(f"{uri}: niet gevonden ({result['message']})")
            continue

        pref = "; ".join(result.get("prefLabel") or [])
        bron_naam = bron.get("name", "onbekende bron")
        lines.append(f"{uri} ({bron_naam}): {pref}")

    return "\n".join(lines)

@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def describe_resource_uri(uri: str) -> str:
    """Beschrijf een resource: alle predicaten en waarden van een URI in de RCE-graph."""
    try:
        facts = describe_resource(uri)
    except (ValueError, RuntimeError) as e:
        return f"Fout bij opvragen van resource: {e}"

    if not facts:
        return f"Geen gegevens gevonden voor resource: {uri}"

    lines = [f"{len(facts)} eigenschap(pen) gevonden voor {uri}:"]
    lines.extend(f"- {fact['predicate']} -> {fact['object']}" for fact in facts)

    return "\n".join(lines)

@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def validate_query(sparql_query: str) -> str:
    """Controleert een SPARQL-query op bekende RCE CHO-valkuilen, zonder de
    query uit te voeren: verdachte/niet-bestaande prefixes, een taalgetagd
    label vergelijken met een kale string (zie query_sparql), ORDER BY samen
    met OPTIONAL (geeft consistent HTTP 504), cartesisch-productrisico bij
    meerdere onafhankelijke multi-valued OPTIONAL-blokken, en een rijksmonument-/
    complex-/gezicht-/werelderfgoednummer dat via CONCAT() direct in een
    CHO-URI-pad wordt geplakt (zie prompts.py: dat padsegment is het interne
    cultuurhistorischObjectnummer, niet dat nummer), en een query op de
    datasets Afbeeldingen of Bibliotheek waarin sdo:about een cho-kennis-URI
    als object heeft (geeft altijd nul resultaten: de koppeling loopt via een
    monumentknoop met het rijksmonumentnummer).

    Valideert geen classes of properties tegen de ontologie -- gebruik
    daarvoor ontology_search()/ontology_describe_class(). Geeft platte tekst
    terug; gebruik validate_query_structured() als je errors en warnings los
    wilt verwerken.
    """
    return format_validation_report(sparql_query)

@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def validate_query_structured(sparql_query: str) -> dict:
    """Zelfde controles als validate_query(), maar als
    {"valid": bool, "errors": [...], "warnings": [...]} in plaats van platte
    tekst -- gebruik dit wanneer je programmatisch op errors/warnings wilt
    reageren, bv. vóór query_sparql() om het taalgetag-labelpatroon te checken.
    """
    return validate_sparql(sparql_query)

@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
@sparql_text_errors(include_body=True)
def query_sparql(
    sparql_query: str,
    max_rows: Annotated[int, Field(ge=1, le=10_000)] = 100,
) -> str:
    """Voer een SPARQL SELECT of ASK query uit op het RCE CHO endpoint.

    ANDERE DATASETS: gebruikt de query een GRAPH van de datasets
    Afbeeldingen (.../rce/afbeeldingen/graphs/photos), Bibliotheek
    (.../rce/bibliotheek/graphs/books of .../graphs/article) of MASS, dan
    wordt hij automatisch op dat endpoint uitgevoerd; het resultaat meldt
    dat. Je kunt foto's en literatuur dus ook met deze tool bevragen als
    query_sparql_afbeeldingen() / query_sparql_bibliotheek() niet beschikbaar
    zijn -- zet er wel de GRAPH-clause bij. Eén query kan niet graphs van
    verschillende endpoints combineren (foutcode MIXED_ENDPOINTS) en
    SERVICE-federatie werkt niet: haal eerst op CHO de URI's of nummers op
    en gebruik die in een VALUES-lijst in een tweede query. Voor foto's
    zijn dat rijksmonumentnummers (als string, bv. VALUES ?rm { "36789" }),
    GEEN CHO-URI's: sdo:about <cho-kennis-URI> geeft daar nul resultaten.
    Zie semantics_describe_topic('images') en ('library').

    FORMEEL STANDPUNT: kennis over een object (omschrijving, type,
    gebeurtenis/datering, stijl en cultuur, materiaal, ...) draagt de boolean
    ceo:formeelStandpunt. Toon en gebruik standaard uitsluitend kennis met
    ceo:formeelStandpunt true (bv. ?cho ceo:heeftOmschrijving ?k . ?k
    ceo:formeelStandpunt true ; ceo:omschrijving ?tekst), en vermeld dat in
    het antwoord. Kennis met false alleen op uitdrukkelijk verzoek, met
    vermelding. UITZONDERING: voor de archeologische classes
    ArcheologischOnderzoeksgebied, Vondstlocatie, Vondsten, Grondsporen,
    ArcheologischTerrein en ArcheologischComplex heeft de boolean geen
    betekenis -- filter daar niet op en toon de kennis gewoon, zonder
    vermelding. Zie semantics_describe_topic('formeel_standpunt').

    Let op: skos:prefLabel-waarden zijn taalgetagd (bv. "Zwolle"@nl). Een
    FILTER die een labelvariabele vergelijkt met een kale string (FILTER(?label
    = "Zwolle") of FILTER(?label IN (...))) geeft stil 0 resultaten, zonder
    fout. Gebruik resolve_concept_label() om eerst de concept-URI op te
    halen, of wrap de vergelijking in STR(). Gebruik validate_query_structured()
    om dit patroon vooraf te laten controleren.

    PRAKTISCHE GRENS, belangrijk bij grote resultaatsets: max_rows beperkt
    alleen hoeveel rijen worden GETOOND, niet hoeveel de query zelf ophaalt --
    zet dus altijd ook een LIMIT in de SPARQL-query zelf als je een groot
    aantal rijen verwacht. Nog belangrijker: bij brede kolommen zoals
    geo:asWKT (polygoongeometrie) is het aantal rijen niet de bottleneck maar
    de tekstlengte per rij. Live gemeten (2026-09-03): 100 rijen met
    polygoon-WKT van archeologische rijksmonumenten was al ruim 500.000
    tekens en overschreed de resultaatlimiet van deze tool-aanroep ("Tool
    result too large"). Richtlijn: houd LIMIT op maximaal ~20-30 als de query
    geo:asWKT (of een vergelijkbaar groot veld als ceo:omschrijving) selecteert;
    voor smalle kolommen (alleen URI's, nummers, korte labels) kan LIMIT
    veel hoger (100-1000+) zonder problemen -- dit endpoint heeft, anders dan
    het Kadaster KKG-endpoint, geen hard OFFSET-limiet bij 10.000 (getest tot
    OFFSET 60.000 zonder fout), dus gewone LIMIT/OFFSET-paginering is prima
    bruikbaar voor bulk-scans van smalle kolommen (bv. ~62 aanroepen van
    LIMIT 1000 voor alle ~61.500 'onroerend gebouwd'-rijksmonumenten).
    Moet je iets over veel geometrieën tegelijk berekenen (bv. oppervlakte)?
    Gebruik dan grootste_monumenten_oppervlakte() -- die berekent server-side
    met geof:area() en stuurt nooit ruwe WKT terug, ongeacht het aantal
    monumenten. validate_query_structured() waarschuwt hiervoor als je een
    query zonder kleine LIMIT met geo:asWKT probeert.
    """
    try:
        data, dataset = execute_routed(sparql_query)
    except MixedEndpointsError as e:
        return f"[MIXED_ENDPOINTS] {e}"
    text = format_results(data, max_rows=max_rows)
    if dataset != "cho":
        text = f"{routing_note(dataset)}\n\n{text}"
    return text

@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
@sparql_dict_errors
def query_sparql_json(sparql_query: str) -> dict:
    """Voer een SPARQL SELECT of ASK query uit en geef het ruwe JSON-resultaat terug.

    Let op: skos:prefLabel-waarden zijn taalgetagd (bv. "Zwolle"@nl). Een
    FILTER die een labelvariabele vergelijkt met een kale string (FILTER(?label
    = "Zwolle") of FILTER(?label IN (...))) geeft stil 0 resultaten, zonder
    fout. Gebruik resolve_concept_label() om eerst de concept-URI op te
    halen, of wrap de vergelijking in STR(). Gebruik validate_query_structured()
    om dit patroon vooraf te laten controleren.
    """
    try:
        data, dataset = execute_routed(sparql_query)
    except MixedEndpointsError as e:
        return {"error": "MIXED_ENDPOINTS", "advies": str(e)}
    if dataset != "cho":
        data = {**data, "_endpoint_note": routing_note(dataset)}
    return data

@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
@sparql_dict_errors
def query_sparql_geojson(
    sparql_query: str,
    wkt_var: str = "wkt",
    convert_rd: bool = False,
) -> dict:
    """Voer een SPARQL SELECT query uit en geef het resultaat terug als GeoJSON FeatureCollection.

    Let op: skos:prefLabel-waarden zijn taalgetagd (bv. "Zwolle"@nl). Een FILTER
    die een labelvariabele vergelijkt met een kale string geeft stil 0 resultaten,
    zonder fout -- gebruik resolve_concept_label() of wrap de vergelijking in
    STR(). Zie query_sparql() voor details.

    wkt_var: naam van de resultaatvariabele die de WKT-geometrie bevat (standaard: 'wkt').
    convert_rd: zet op True wanneer de query RD-coördinaten (EPSG:28992) oplevert,
                bijvoorbeeld bij de graph 'linies' (ceo:asWKT-RD). De coördinaten
                worden dan automatisch omgezet naar WGS84.
    Ondersteunt POINT, POLYGON, MULTIPOLYGON, LINESTRING en MULTILINESTRING.
    Alle overige variabelen worden als feature properties meegenomen.
    Rijen zonder geldige geometrie worden overgeslagen (zie '_skipped' in het resultaat).

    Gebruik geo:asWKT in de query om geometrieën op te halen. Voeg toe aan de query:
    PREFIX geo: <http://www.opengis.net/ont/geosparql#>
    """
    try:
        data, _dataset = execute_routed(sparql_query)
    except MixedEndpointsError as e:
        return {"error": "MIXED_ENDPOINTS", "advies": str(e)}
    return to_geojson(data, wkt_var=wkt_var, convert_rd=convert_rd)


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
@sparql_text_errors()
def query_sparql_mass(
    sparql_query: str,
    max_rows: Annotated[int, Field(ge=1, le=10_000)] = 100,
) -> str:
    """Voer een SPARQL SELECT of ASK query uit op het RCE MASS-endpoint
    (maritiem erfgoed: scheepswrakken wereldwijd).

    Gebruik deze tool, niet query_sparql(), voor vragen over scheepswrakken,
    maritiem erfgoed, VOC-schepen of andere historische vaartuigen --
    MASS is een apart dataset/endpoint met een eigen vocabulaire, los van de
    CEO-ontologie en het CHO-endpoint die de rest van deze server bedient.
    Raadpleeg eerst semantics_describe_topic('maritime') voor de querypaden
    (sdo:Vehicle/Place/GeoCoordinates) voordat je zelf een pad verzint --
    dezelfde regel als voor het CHO-endpoint, nu voor een andere ontologie.

    Deze tool heeft geen eigen validate_query()-achtige voorcontrole en geen
    Speedy/Virtuoso-fallback (zie query_sparql() voor die twee kenmerken op
    het CHO-endpoint) -- MASS is één los endpoint zonder de gedocumenteerde
    CHO-valkuilen. De generieke validate_query()-controles (SELECT/WHERE-
    volgorde, COUNT-alias) blijven wel nuttig; de CHO-specifieke controles
    (ceo:-prefixes, skos:prefLabel-taalfilter) zijn hier niet van toepassing.

    max_rows: zie query_sparql() -- beperkt alleen de weergave, niet wat de
    query zelf ophaalt; zet ook in de SPARQL-query zelf een LIMIT.
    """
    data = post_sparql(MASS_SPARQL_ENDPOINT, sparql_query)
    return format_results(data, max_rows=max_rows)


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
@sparql_text_errors()
def query_sparql_afbeeldingen(
    sparql_query: str,
    max_rows: Annotated[int, Field(ge=1, le=10_000)] = 100,
) -> str:
    """Voer een SPARQL SELECT of ASK query uit op het RCE Afbeeldingen-endpoint
    (Beeldbank: foto's, bouwtekeningen, prenten).

    Gebruik deze tool, niet query_sparql(), voor vragen naar afbeeldingen:
    foto's bij een rijksmonument, werk van een fotograaf, beelden van een
    plaats of uit een periode. Dit is een aparte dataset
    (https://linkeddata.cultureelerfgoed.nl/rce/afbeeldingen) met
    schema.org-vocabulaire (PREFIX sdo: <https://schema.org/>), los van de
    CEO-ontologie. Raadpleeg eerst semantics_describe_topic('images') voor
    de querypaden voordat je zelf een pad verzint.

    De hoofddata staat in de named graph
    https://linkeddata.cultureelerfgoed.nl/rce/afbeeldingen/graphs/photos
    (565.170 foto's, ~18,9 miljoen triples). Zet daar altijd een
    GRAPH-restrictie op en een LIMIT in de query: brede GROUP BY-scans over
    deze graph lopen in een timeout.

    Foto's bij een rijksmonument: zoek rechtstreeks op het
    rijksmonumentnummer. Een foto verwijst via sdo:about naar een
    monumentknoop binnen deze dataset (sdo:LandmarksOrHistoricalBuildings),
    en die draagt het nummer als string:
    ?id sdo:propertyID "rijksmonumentnummer" ; sdo:value "36789" .
    ?monument sdo:identifier ?id . ?foto sdo:about ?monument .
    Meerdere nummers tegelijk kan met VALUES. Gebruik hier GEEN
    cho-kennis-URI als object van sdo:about: sinds de hermodellering van
    november 2026 geeft dat altijd nul resultaten, zonder foutmelding.

    Vermeld bij het tonen van een afbeelding de maker en de licentie
    (sdo:license, overwegend CC BY-SA).

    Geen validate_query()-voorcontrole en geen fallback-endpoint; de
    CHO-specifieke regels (ceo:-paden, taalgetagde labels, formeel standpunt)
    gelden hier niet.

    max_rows: beperkt alleen de weergave, niet wat de query zelf ophaalt.
    """
    data = post_sparql(AFBEELDINGEN_SPARQL_ENDPOINT, sparql_query)
    return format_results(data, max_rows=max_rows)


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
@sparql_text_errors()
def query_sparql_bibliotheek(
    sparql_query: str,
    max_rows: Annotated[int, Field(ge=1, le=10_000)] = 100,
) -> str:
    """Voer een SPARQL SELECT of ASK query uit op het RCE Bibliotheek-endpoint
    (catalogus: boeken en tijdschriftartikelen).

    Gebruik deze tool, niet query_sparql(), voor literatuurvragen: welke
    boeken of artikelen zijn er over een onderwerp, plaats, monument of van
    een auteur. Dit is een aparte dataset
    (https://linkeddata.cultureelerfgoed.nl/rce/bibliotheek) met
    schema.org-vocabulaire (PREFIX sdo: <https://schema.org/>), los van de
    CEO-ontologie. Raadpleeg eerst semantics_describe_topic('library') voor
    de querypaden voordat je zelf een pad verzint.

    Twee named graphs:
    https://linkeddata.cultureelerfgoed.nl/rce/bibliotheek/graphs/books
    (216.866 boeken) en
    https://linkeddata.cultureelerfgoed.nl/rce/bibliotheek/graphs/article
    (120.461 artikelen). Zet altijd een GRAPH-restrictie op een van beide en
    een LIMIT in de query. Het tijdschrift van een artikel vind je met
    ?art sdo:isPartOf+ ?ts . ?ts a sdo:Periodical -- de keten is niet altijd
    even lang, een vast aantal stappen mist het merendeel.

    Koppeling met de rest: onderwerpen (sdo:about) zijn deels CHT- en
    ABR-concepten met dezelfde URI's als in de CHO-dataset -- vind de URI met
    zoek_concept_termennetwerk(). Een deel van de titels verwijst via
    sdo:about naar een monumentknoop binnen de dataset, die het nummer draagt:
    ?id sdo:propertyID "rijksmonumentnummer" ; sdo:value "7882" .
    ?m sdo:identifier ?id . ?werk sdo:about ?m . Gebruik geen cho-kennis-URI
    als object van sdo:about: dat geeft nul resultaten.

    Geef in het antwoord de catalogus-link (sdo:url) mee.

    Geen validate_query()-voorcontrole en geen fallback-endpoint; de
    CHO-specifieke regels (ceo:-paden, taalgetagde labels, formeel standpunt)
    gelden hier niet.

    max_rows: beperkt alleen de weergave, niet wat de query zelf ophaalt.
    """
    data = post_sparql(BIBLIOTHEEK_SPARQL_ENDPOINT, sparql_query)
    return format_results(data, max_rows=max_rows)


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
@sparql_text_errors()
def query_sparql_gemeentegeschiedenis(
    sparql_query: str,
    max_rows: Annotated[int, Field(ge=1, le=10_000)] = 100,
) -> str:
    """Voer een SPARQL SELECT of ASK query uit op het RCE
    Gemeentegeschiedenis-endpoint: de officiele gemeentegeschiedenis van
    Nederland vanaf 1812.

    Gebruik deze tool voor vragen over de geschiedenis van gemeenten: wanneer
    een gemeente is ontstaan of opgeheven, waaruit zij is ontstaan en waarin
    zij is opgegaan, onder welke naam en code zij bekend was, tot welke
    provincie zij hoorde, en hoe de gemeentegrens op een bepaald moment liep.
    Dit is een aparte dataset
    (https://linkeddata.cultureelerfgoed.nl/rce/gemeentegeschiedenis) in de
    PLATO-ontologie (PREFIX plato: <https://w3id.org/plato#>), los van de
    CEO-ontologie. Raadpleeg eerst
    semantics_describe_topic('gemeentegeschiedenis') voor de querypaden: het
    model werkt met attestaties en wijkt sterk af van de andere datasets.

    Vier named graphs onder
    https://linkeddata.cultureelerfgoed.nl/erfgeo/gemeentegeschiedenis/graphs/:
    'gemeentegeschiedenis' (1.703 gemeenten, historie 1812 t/m 2021-01-01,
    grenzen), 'tooi' (TOOI-gemeenten, herindelingen t/m 2023-01-01, koppeling
    naar OWMS), 'identiteit' (koppeling gemeentegeschiedenis -> TOOI) en
    'plato-skos' (vocabulaire). Zet altijd een GRAPH-restrictie en een LIMIT.

    Koppeling met het CHO-endpoint: een monument hangt aan een
    OWMS-gemeente; via de keten OWMS -> TOOI (graph 'tooi') ->
    gemeentegeschiedenis (graph 'identiteit') kom je bij de historie van die
    gemeente. Doe dat in twee stappen, niet in een query over beide endpoints.

    Ruimtelijke query's (in welke gemeente lag dit punt in jaar X) werken
    met geof:sfIntersects; een query met een geof:-functie wordt automatisch
    op de Virtuoso-service van deze dataset uitgevoerd.

    Geen validate_query()-voorcontrole; de CHO-specifieke regels (ceo:-paden,
    taalgetagde labels, formeel standpunt) gelden hier niet.

    max_rows: beperkt alleen de weergave, niet wat de query zelf ophaalt.
    Selecteer geo:asWKT (grenspolygonen) alleen met een kleine LIMIT.
    """
    data = execute_on_dataset("gemeentegeschiedenis", sparql_query)
    return format_results(data, max_rows=max_rows)


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
@sparql_text_errors()
def grootste_monumenten_oppervlakte(
    limit: Annotated[int, Field(ge=1, le=LIST_MAX_LIMIT)] = 10,
    class_name: str = "Rijksmonument",
    monument_aard: str | None = None,
) -> str:
    """Vind de monumenten met de grootste oppervlakte, berekend uit hun polygoongeometrie.

    Beantwoordt vragen als "wat is het grootste rijksmonument qua
    oppervlakte" in één tool call, zonder dat je zelf WKT hoeft op te halen
    en te berekenen met bijvoorbeeld Shapely.

    Achtergrond: ceo:oppervlakteInVierkanteMeters bestaat alleen op de ~1.400
    Geometrie-objecten van historische buitenplaatsen/tuinen
    (ceo:heeftAanlegGeometrie). Voor de overige monumenten berekent deze tool
    de oppervlakte on-the-fly met de GeoSPARQL-functie geof:area() op
    ceo:heeftGeometrie -> geo:asWKT, en sorteert veilig met een
    tweetraps-subquery (vermijdt de bekende ORDER BY + OPTIONAL 504-valkuil
    op dit endpoint).

    BELANGRIJK: alleen monumenten met een POLYGON/MULTIPOLYGON-geometrie
    hebben een berekenbare oppervlakte. De meerderheid van de rijksmonumenten
    heeft alleen een POINT-geometrie (geen oppervlakte) en wordt hier dus
    niet in meegenomen -- dit is geen bug, maar een beperking van de
    brondata. Van de rijksmonumenten met een geometrie is ongeveer 38%
    polygoon/multipolygoon (geverifieerd 2026-11-06).

    limit: aantal resultaten (1-200, standaard 10).
    class_name: CEO-classnaam om op te filteren (standaard "Rijksmonument",
    bv. ook "ArcheologischTerrein", "Gezicht", "Complex" -- gebruik
    ontology_search() of ontology_describe_class() om classnamen te vinden).
    Let op: niet elke class heeft monumenten met polygoongeometrie; een lege
    uitkomst betekent dan geen bug maar afwezigheid van polygoondata voor die
    class.
    monument_aard: optioneel, "archeologisch" of "onroerend gebouwd" (zie
    semantics_describe_topic('monument_aard')) om binnen "Rijksmonument"
    verder te filteren op ceo:heeftMonumentAard -- gebruik dit voor vragen als
    "grootste archeologische rijksmonumenten qua oppervlakte" in plaats van
    zelf per monument de WKT op te halen: bij grotere aantallen (bv. de
    ~1.499 archeologische of ~61.500 onroerend-gebouwde rijksmonumenten)
    overschrijdt ruwe WKT al snel de tool-resultaatlimiet (zie query_sparql()).
    Deze property bestaat in de ontologie uitsluitend op ceo:Rijksmonument --
    bij elke andere class_name geeft monument_aard een foutmelding, laat het
    dan weg (None).
    """
    return format_largest_by_area(
        largest_by_area(limit=limit, class_name=class_name, monument_aard=monument_aard)
    )


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
@sparql_text_errors()
def percelen_via_spatial_join(
    rijksmonument: str,
    limit: Annotated[int, Field(ge=1, le=_MAX_CANDIDATE_ROWS)] = 20,
) -> str:
    """Vind alle kadastrale percelen die een rijksmonument daadwerkelijk
    overlapt, via een echte spatial join met het Kadaster KKG-endpoint --
    onafhankelijk van RCE's eigen BRK-relatie.

    BELANGRIJK, waarom deze tool bestaat: RCE's eigen ceo:BasisregistratieRelatie
    -> ceo:heeftBRKRelatie-koppeling is NIET gegarandeerd compleet -- het aantal
    BRKRelatie-triples varieert enorm en zonder duidelijk patroon (geverifieerd
    2026-11-06: minimum 1, maximum 760, gemiddeld ~2,2 per rijksmonument), en
    een niet-triviaal aantal kan nog altijd onvolledig zijn, zonder dat je dit
    vooraf aan de data kunt zien (zie semantics_describe_topic('kadaster')).
    Gebruik daarom deze tool (of controleer expliciet de aannemelijkheid van
    het aantal) in plaats van te vertrouwen op de eerste/enige BRK-treffer.

    Werking: haalt RCE's monumentgeometrie op (bij voorkeur POLYGON/
    MULTIPOLYGON voor volledige dekking, anders het beschikbare POINT), en
    zoekt daarmee via geof:sfIntersects welke Kadaster-percelen die geometrie
    overlappen, binnen de gemeente(n) die RCE aan het monument koppelt (nodig
    om een timeout te vermijden -- een scan zonder gemeente-restrictie over
    de ~8,4 miljoen percelen in de KKG time-out net als de bekende
    geof:sfWithin-timeout op het RCE-endpoint zelf).

    Retourneert per perceel de URI en oppervlakte (geosparql:hasMetricArea,
    al gematerialiseerd in de KKG), plus de som en een plausibiliteitscontrole
    tegen de monumentoppervlakte zelf (via geof:area, zie
    grootste_monumenten_oppervlakte()) indien een polygoon beschikbaar is.

    rijksmonument: rijksmonumentnummer (bv. "529782") of volledige
    rijksmonument-URI.
    limit: hoeveel percelen getoond worden in de resultatenlijst, gesorteerd
    op oppervlakte (aflopend). Het getoonde aantal_percelen/totale
    oppervlakte gelden voor de volledige gevonden set, niet alleen deze top.

    Let op: als een monument fysiek over een gemeentegrens heen ligt die
    RCE's eigen heeftGemeente-link niet toont, mist deze tool de percelen in
    de niet-vermelde gemeente -- een duidelijk te lage totale oppervlakte
    t.o.v. de monumentoppervlakte kan hierop wijzen.
    """
    return format_percelen_via_spatial_join(_percelen_via_spatial_join(rijksmonument, limit=limit))


@mcp.tool(annotations={"readOnlyHint": True, "idempotentHint": True})
def convert_rd_to_wgs84(x: float, y: float) -> dict:
    """Converteer een enkel RD New (EPSG:28992) coördinatenpaar naar WGS84.

    x: RD X-coördinaat (easting, ca. 0–300.000)
    y: RD Y-coördinaat (northing, ca. 300.000–625.000)

    Geeft {'lon': ..., 'lat': ...} terug in decimale graden.
    """
    lon, lat = rd_to_wgs84(x, y)
    return {"lon": lon, "lat": lat}


# ---------------------------------------------------------------------------
# Resources: statische referentiedata (geen SPARQL-call, geen argumenten op
# de twee eerste) die een client kan browsen/aanhechten zonder een tool aan
# te roepen -- hetzelfde onderliggende materiaal als graphs_list(),
# ontology_statistics(), semantics_list_topics() en semantics_describe_topic(),
# nu ook bereikbaar als MCP Resource i.p.v. uitsluitend als Tool.
# ---------------------------------------------------------------------------


@mcp.resource(
    "rce-cho://graphs",
    name="CHO-KENNIS graphs",
    description="Bekende named graphs op het RCE CHO SPARQL-endpoint.",
    mime_type="text/plain",
)
def graphs_resource() -> str:
    return format_graphs()


@mcp.resource(
    "rce-cho://verwijzingen",
    name="Verwijzingen (LDV en CEO-ontologie)",
    description=(
        "Links naar de Linked Data Voorziening van de RCE (frontend en "
        "SPARQL-endpoints) en naar de CEO-ontologie (CEO_RCE.ttl)."
    ),
    mime_type="text/plain",
)
def verwijzingen_resource() -> str:
    return format_references()


@mcp.resource(
    "rce-cho://ontology/statistics",
    name="CEO-ontologie statistieken",
    description="Aantal classes en properties in de gebundelde CEO-ontologie.",
    mime_type="text/plain",
)
def ontology_statistics_resource() -> str:
    stats = statistics()
    return f"Classes: {stats['classes']}\nProperties: {stats['properties']}"


@mcp.resource(
    "rce-cho://semantics/topics",
    name="Dataset-semantiek topics",
    description="Overzicht van beschikbare dataset-semantiek topics.",
    mime_type="text/plain",
)
def semantics_topics_resource() -> str:
    return format_topics()


@mcp.resource(
    "rce-cho://semantics/{topic}",
    name="Dataset-semantiek topic",
    description=(
        "Interpretatieregels voor één dataset-semantiek topic -- zie "
        "rce-cho://semantics/topics voor de beschikbare topic-namen."
    ),
    mime_type="text/plain",
)
def semantics_topic_resource(topic: str) -> str:
    return format_topic(topic)


# ---------------------------------------------------------------------------
# Prompts: herbruikbare, direct aanroepbare templates voor de meest
# voorkomende vraagpatronen. Bouwen bewust op de bestaande tools/semantiek
# (geen eigen logica) -- een prompt is hier puur een voorgesorteerde,
# benoemde workflow-starter.
# ---------------------------------------------------------------------------


@mcp.prompt(
    name="zoek_monumenten_in_gemeente",
    description="Zoek rijksmonumenten (of een andere CEO-class) in een gemeente.",
)
def zoek_monumenten_in_gemeente_prompt(
    gemeente: str,
    class_name: str = "Rijksmonument",
) -> str:
    return (
        f"Gebruik monumenten_in_gemeente(gemeente={gemeente!r}, "
        f"class_name={class_name!r}) om te zoeken, en vat het resultaat "
        "samen in begrijpelijk Nederlands. Raadpleeg bij twijfel over "
        "juridische_status of monument_aard eerst semantics_describe_topic()."
    )


@mcp.prompt(
    name="zoek_scheepswrak",
    description="Zoek een scheepswrak op naam in de RCE MASS-dataset (maritiem erfgoed).",
)
def zoek_scheepswrak_prompt(naam: str) -> str:
    return (
        f"Gebruik query_sparql_mass() om een vaartuig met naam {naam!r} te "
        "vinden (zie semantics_describe_topic('maritime') voor de "
        "querypaden: sdo:Vehicle/sdo:name, sdo:location/sdo:geo voor "
        "coördinaten, schema:additionalType voor het scheepstype). "
        "Vat het resultaat samen in begrijpelijk Nederlands, inclusief "
        "locatie en scheepstype als die bekend zijn."
    )


def main() -> None:
    mcp.run()

if __name__ == "__main__":
    main()
