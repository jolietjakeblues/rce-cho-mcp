import re

from rce_cho_mcp.config import DEFAULT_DATASET_GRAPH
from rce_cho_mcp.pitfalls import (
    CARTESIAN_PRODUCT_WARNING,
    LANGUAGE_TAG_WARNING,
    TWO_STAGE_SUBQUERY_REMEDY,
)
from rce_cho_mcp.semantics import FORMEEL_STANDPUNT_EXEMPT_CLASSES

FORBIDDEN_PREFIXES = [
    "ceosp:",
    "ceox:",
]

FORBIDDEN_LANGUAGE_FILTERS = [
    "lang(",
    "LANG(",
    "LANGMATCHES(",
    "langmatches(",
]

# Matches "skos:prefLabel ?varname", used to find variables bound to a
# (likely language-tagged) label literal.
LABEL_BINDING_PATTERN = re.compile(
    r"skos:prefLabel\s+\?(\w+)",
    re.IGNORECASE,
)

# Matches "FILTER(...)" blocks so we can inspect their contents in isolation.
FILTER_BLOCK_PATTERN = re.compile(
    r"FILTER\s*\((.*?)\)\s*(?=\.|\}|FILTER|$)",
    re.IGNORECASE | re.DOTALL,
)

# Detecteer GROUP BY in combinatie met variabelen die gebonden zijn via
# omschrijving- of naam-paden (lange tekstvelden die Virtuoso niet kan groeperen).
LONG_TEXT_BINDINGS = re.compile(
    r"ceo:(?:heeftOmschrijving|omschrijving|heeftNaam|naam)\s+\?(\w+)",
    re.IGNORECASE,
)

GEOSPARQL_RELATIONS = re.compile(
    r"geof:(?:sfWithin|sfContains|sfIntersects|sfOverlaps|sfTouches|sfCrosses)",
    re.IGNORECASE,
)

OPTIONAL_BLOCK_PATTERN = re.compile(r"\bOPTIONAL\b", re.IGNORECASE)

# Kennispaden waarvan de kennisnodes zowel ceo:formeelStandpunt true als
# false hebben (zie _find_missing_formeel_standpunt).
MIXED_FORMEEL_STANDPUNT_PATTERN = re.compile(
    r"ceo:(heeftOmschrijving|heeftType|heeftGebeurtenis|heeftStijlEnCultuur|"
    r"heeftMateriaal|heeftKennisregistratie)\b"
)
EXEMPT_CLASS_PATTERN = re.compile(
    r"(?:ceo:|ceo#)(?:" + "|".join(FORMEEL_STANDPUNT_EXEMPT_CLASSES) + r")\b"
)

# Properties die in deze dataset ongetypeerde string-literals zijn (bv. "19"),
# geen xsd:integer. Een kaal getal (ceo:huisnummer 19) matcht dan niets en
# geeft stil 0 resultaten, net als het skos:prefLabel-taalfilter-probleem hieronder.
UNTYPED_STRING_PROPERTIES = ("huisnummer", "perceelnummer")
UNTYPED_NUMERIC_LITERAL_PATTERN = re.compile(
    r"ceo:(" + "|".join(UNTYPED_STRING_PROPERTIES) + r")\s+(\d+)\b",
    re.IGNORECASE,
)

# Detecteert het plakken van een rijksmonument-/complex-/gezicht-/
# werelderfgoednummer direct in een CHO-URI-pad via CONCAT() (zie
# _find_monument_uri_concat_risk). Vangt niet de legitieme variant die naar
# het publieke monumentenregister linkt (die domeinnaam wordt in de match
# zelf uitgesloten, zie SAFE_REGISTER_DOMAIN hieronder).
MONUMENT_URI_CONCAT_PATTERN = re.compile(
    r'CONCAT\(\s*"([^"]*?)(rijksmonument|complex|gezicht|werelderfgoed)/"\s*,\s*\?(\w*nummer)\b',
    re.IGNORECASE,
)

SAFE_REGISTER_DOMAIN = "monumentenregister.cultureelerfgoed.nl"
# Ankert op de exacte host (direct na het schema, direct gevolgd door "/" of
# einde string) i.p.v. een kale substring-check. Een kale "SAFE_REGISTER_DOMAIN
# in literal_prefix"-check (de vorige implementatie) liet een
# subdomain-/padtruc stil door, bv.
# "https://monumentenregister.cultureelerfgoed.nl.evil.com/rijksmonument/"
# (bevat de substring, maar de werkelijke host is evil.com) of
# "https://evil.com/monumentenregister.cultureelerfgoed.nl/rijksmonument/"
# (substring zit in het pad, niet de host) -- beide zouden onterecht als
# veilig zijn aangemerkt. Live geverifieerd (2026-11-06) dat deze anchored
# regex beide trucs wel vlagt, en de legitieme
# "https://monumentenregister.cultureelerfgoed.nl/rijksmonument/..." nog
# steeds correct overslaat.
_SAFE_REGISTER_URL_RE = re.compile(
    r"^https?://" + re.escape(SAFE_REGISTER_DOMAIN) + r"(/|$)",
    re.IGNORECASE,
)

# Detecteert sdo:about met een cho-kennis-URI als object (zie
# _find_images_cho_uri_about_risk): direct, of via een variabele.
CHO_KENNIS_URI = r"<https?://linkeddata\.cultureelerfgoed\.nl/cho-kennis/"
_ABOUT = r"(?:\w+:about|<https?://schema\.org/about>)"
ABOUT_CHO_URI_PATTERN = re.compile(_ABOUT + r"\s+" + CHO_KENNIS_URI, re.IGNORECASE)
ABOUT_VAR_PATTERN = re.compile(_ABOUT + r"\s+\?(\w+)", re.IGNORECASE)

# Detecteert een variabele gebonden via geo:asWKT (polygoongeometrie kan
# duizenden tekens per rij zijn -- zie _find_large_wkt_result_risk).
WKT_BINDING_PATTERN = re.compile(r"geo:asWKT\s+\?(\w+)", re.IGNORECASE)
LIMIT_PATTERN = re.compile(r"\bLIMIT\s+(\d+)", re.IGNORECASE)

# Detecteert een niet-aliaste COUNT direct na SELECT (bv. "SELECT COUNT(...)"),
# ongeacht hoeveel/welk whitespace ertussen staat (spatie, tab, newline --
# \s dekt ze allemaal). Een kale "SELECT COUNT(" in q_upper-substringcheck
# (de vorige implementatie) miste dezelfde fout zodra ze over meerdere
# regels of met dubbele spatie geschreven was. Matcht bewust NIET de
# veilige, aliaste vorm "SELECT (COUNT(...) AS ?n)" -- daar staat een "("
# vóór "COUNT", dus COUNT volgt niet direct op SELECT + whitespace.
UNALIASED_SELECT_COUNT_PATTERN = re.compile(r"SELECT\s+COUNT\s*\(", re.IGNORECASE)

# Gemeten 2026-09-03: 100 rijen polygoon-WKT van archeologische
# rijksmonumenten was al >500.000 tekens en overschreed de tool-
# resultaatlimiet ("Tool result too large"). 30 rijen is een ruime marge
# onder die grens, ook bij complexere polygonen dan het gemeten gemiddelde.
_SAFE_WKT_LIMIT = 30


def _find_order_by_optional_timeout_risk(query: str) -> list[str]:
    """Detecteer ORDER BY gecombineerd met OPTIONAL-joins op een NOG
    onbeperkte resultatenset.

    Bevestigd (2026-07): dit combinatiepatroon veroorzaakt consistent een
    HTTP 504 op dit endpoint, zelfs met een kleine LIMIT -- de triplestore
    lijkt eerst de volledige gejoinde resultatenset te sorteren voordat
    LIMIT/OFFSET wordt toegepast. Niet opnieuw per-endpoint geverifieerd
    tussen SPARQL_ENDPOINT ("Speedy") en SPARQL_FALLBACK_ENDPOINT
    ("Virtuoso") -- zie config.py.

    Vlagt NIET het door dit bestand elders aanbevolen tweetraps-patroon
    (TWO_STAGE_SUBQUERY_REMEDY zelf, zie o.a. grootste_monumenten_oppervlakte()
    in area.py en build_name_lookup_query() in queries.py): een binnenste
    "{ SELECT ... ORDER BY ... LIMIT N }" die zelf geen OPTIONAL bevat,
    gevolgd door OPTIONAL-joins in de buitenste query op de al-beperkte set.
    Dat patroon veroorzaakt geen 504 -- het risico zit in ORDER BY over een
    nog onbeperkte OPTIONAL-gejoinde set, niet in de combinatie ORDER BY +
    OPTIONAL op zich. Live herbevestigd (2026-11-06) met de exacte query
    van grootste_monumenten_oppervlakte(): voorheen gaf deze validator daar
    zelf ten onrechte een 504-waarschuwing op.

    Heuristiek (geen echte SPARQL-parser): als de EERSTE LIMIT in de query
    textueel vóór de EERSTE OPTIONAL staat, gaan we ervan uit dat die LIMIT
    een begrenzende subquery afsluit die aan de OPTIONALs voorafgaat, en
    waarschuwen we niet. Dit kan in theorie een LIMIT missen die toevallig
    voor een OPTIONAL staat zonder die daadwerkelijk te begrenzen (bv. in
    een ongerelateerde UNION-tak) -- net als de andere heuristieken in dit
    bestand is dit een praktische benadering, geen garantie.
    """
    if "ORDER BY" not in query.upper():
        return []
    optional_match = OPTIONAL_BLOCK_PATTERN.search(query)
    if not optional_match:
        return []
    limit_match = LIMIT_PATTERN.search(query)
    if limit_match and limit_match.start() < optional_match.start():
        return []
    return [TWO_STAGE_SUBQUERY_REMEDY]


def _find_cartesian_product_risk(query: str) -> list[str]:
    """Detecteer meerdere onafhankelijke OPTIONAL-blokken in dezelfde query.

    Bevestigd (2026-07): twee of meer multi-valued OPTIONAL-blokken in
    dezelfde WHERE leveren een cartesisch product op (bv. 5 relaties x 3
    relaties = 15 rijen i.p.v. de werkelijke 5+3=8 losse feiten), inclusief
    onzinnige combinaties tussen de twee relaties. Dit valt niet op bij een
    klein testresultaat en wordt pas zichtbaar bij entiteiten met echt
    meerdere relaties van beide soorten.
    """
    count = len(OPTIONAL_BLOCK_PATTERN.findall(query))
    if count < 2:
        return []
    return [f"{count} OPTIONAL-blokken gevonden in dezelfde query. {CARTESIAN_PRODUCT_WARNING}"]


def _find_monument_uri_concat_risk(query: str) -> list[str]:
    """Detecteer het plakken van een rijksmonument-/complex-/gezicht-/
    werelderfgoednummer direct in een CHO-URI-pad via CONCAT().

    Bevestigd (zie prompts.py): het numerieke padsegment in een URI als
    .../rijksmonument/{N} is het interne cultuurhistorischObjectnummer, niet
    het rijksmonumentnummer -- deze twee nummers verschillen meestal, en de
    fout geeft geen foutmelding, alleen het verkeerde monument (bevestigd:
    rijksmonumentnummer "16388" hoort bij .../rijksmonument/31287). Vlagt
    niet de legitieme variant die naar het publieke monumentenregister
    linkt (monumentenregister.cultureelerfgoed.nl), alleen een CONCAT die
    een eigen CHO-linked-data-URI opbouwt.
    """
    warnings = []
    for match in MONUMENT_URI_CONCAT_PATTERN.finditer(query):
        literal_prefix, segment, var = match.groups()
        if _SAFE_REGISTER_URL_RE.match(literal_prefix):
            continue
        warnings.append(
            f'CONCAT bouwt een URI-pad ".../{segment}/" op door ?{var} direct '
            "achter de padnaam te plakken. Het numerieke padsegment in zo'n "
            "URI is het interne cultuurhistorischObjectnummer, niet het "
            f"{var} -- deze twee nummers verschillen meestal, en de fout "
            "geeft geen foutmelding, alleen het verkeerde monument. Filter "
            f"in plaats daarvan op ceo:{var} en laat de query de URI opzoeken."
        )
    return warnings


def _find_images_cho_uri_about_risk(query: str) -> list[str]:
    """Detecteer een Afbeeldingen- of Bibliotheek-query waarin sdo:about een
    cho-kennis-URI als object heeft.

    Sinds de hermodellering van de Beeldbank (november 2026, gemeten
    2026-11-24) verwijst sdo:about in de graph photos naar een monumentknoop
    binnen de dataset zelf (.../rce/afbeeldingen/id/monument/<uuid>); geen
    enkele sdo:about wijst nog buiten de afbeeldingen-namespace. Het oude
    patroon geeft dus stil nul resultaten. Vangt de URI direct als object en
    via een VALUES-lijst op de objectvariabele. Geldt ook voor de dataset
    Bibliotheek: gemeten 2026-11-24 wijst daar evenmin een sdo:about naar een
    cho-kennis-URI, de monumentkoppeling loopt er via hetzelfde soort knoop.
    """
    direct = ABOUT_CHO_URI_PATTERN.search(query)
    via_values = any(
        re.search(
            rf"VALUES\s*\(?\s*\?{re.escape(var)}\b[^{{]*\{{[^}}]*{CHO_KENNIS_URI}",
            query,
            re.IGNORECASE,
        )
        for var in ABOUT_VAR_PATTERN.findall(query)
    )
    if not (direct or via_values):
        return []
    return [
        "sdo:about heeft een cho-kennis-URI als object. In de datasets "
        "Afbeeldingen (sinds de hermodellering van november 2026) en "
        "Bibliotheek verwijst een foto of titel naar een monumentknoop binnen "
        "de dataset zelf, niet naar de CHO-URI: deze query geeft altijd nul "
        "resultaten, zonder foutmelding. Zoek op het "
        'rijksmonumentnummer: ?id sdo:propertyID "rijksmonumentnummer" ; '
        'sdo:value "<nummer>" . ?monument sdo:identifier ?id . ?foto sdo:about '
        "?monument . Zie semantics_describe_topic('images') en ('library')."
    ]


def _find_untyped_numeric_literal_risk(query: str) -> list[str]:
    """Detecteer een kaal getal-literal bij properties die in deze dataset
    ongetypeerde string-literals zijn (bv. ceo:huisnummer "19", geen
    ceo:huisnummer 19). Een numerieke vergelijking matcht hier stil niets,
    zonder foutmelding -- net zo verraderlijk als het taalgetagde-labelfilter-
    probleem hierboven."""
    warnings = []
    seen = set()
    for match in UNTYPED_NUMERIC_LITERAL_PATTERN.finditer(query):
        prop = match.group(1).lower()
        if prop in seen:
            continue
        seen.add(prop)
        warnings.append(
            f"ceo:{prop} gebruikt met een kaal getal ({match.group(2)}). "
            f"ceo:{prop} is in deze data een ongetypeerd string-literal, geen "
            f'xsd:integer. Gebruik ceo:{prop} "{match.group(2)}" (met '
            "aanhalingstekens) -- zonder aanhalingstekens matcht de query stil "
            "niets, ook als het object gegarandeerd bestaat."
        )
    return warnings


def _find_missing_formeel_standpunt(query: str) -> list[str]:
    """Detecteer een kennispad met gemengde formeelStandpunt-waarden dat
    zonder ceo:formeelStandpunt wordt gebruikt.

    Afspraak met RCE (2026-11-17): standaard mag alleen kennis met
    ceo:formeelStandpunt true getoond worden. Live geteld (2026-11-17) is
    het merendeel van deze kennisregistraties false (bv. ceo:Type 878.046
    false tegenover 29.569 true), dus een query zonder dit filter toont
    vooral niet-formele kennis zonder dat dat zichtbaar is. Vlagt bewust
    NIET heeftNaam en de functiepaden: die zijn in de data 100% true, het
    filter verandert daar niets aan.
    """
    if "formeelstandpunt" in query.lower():
        return []
    # Bij de archeologische classes heeft de boolean geen betekenis (RCE,
    # 2026-11-17): daar hoort juist NIET gefilterd te worden, dus geen
    # waarschuwing zodra de query zo'n class noemt.
    if EXEMPT_CLASS_PATTERN.search(query):
        return []
    found = sorted({m.group(1) for m in MIXED_FORMEEL_STANDPUNT_PATTERN.finditer(query)})
    if not found:
        return []
    paden = ", ".join(f"ceo:{name}" for name in found)
    return [
        f"{paden} gebruikt zonder ceo:formeelStandpunt. Deze kennisregistraties "
        "zijn deels (of grotendeels) GEEN formeel standpunt van de RCE. Toon "
        "standaard alleen het formele standpunt: voeg op de kennisnode "
        "'ceo:formeelStandpunt true' toe (bv. ?cho ceo:heeftOmschrijving ?k . "
        "?k ceo:formeelStandpunt true ; ceo:omschrijving ?tekst). Wil de "
        "gebruiker uitdrukkelijk ook niet-formele kennis zien, selecteer dan "
        "ceo:formeelStandpunt als kolom mee en vermeld het per waarde. Gaat "
        "de query over een archeologische class (ArcheologischOnderzoeksgebied, "
        "Vondstlocatie, Vondsten, Grondsporen, ArcheologischTerrein, "
        "ArcheologischComplex)? Dan heeft de boolean geen betekenis: negeer "
        "deze waarschuwing en filter NIET. Zie "
        "semantics_describe_topic('formeel_standpunt')."
    ]


def _find_geosparql_timeout_risk(query: str) -> list[str]:
    """Detecteer GeoSPARQL-relaties die structureel timeout veroorzaken op dit endpoint."""
    matches = GEOSPARQL_RELATIONS.findall(query)
    if not matches:
        return []
    found = ", ".join(set(matches))
    return [
        f"Gevonden: {found}. Ruimtelijke joins met geof:sfWithin e.d. lopen "
        "structureel vast op dit endpoint (timeout). "
        "Gebruik een tweetraps-aanpak: haal WKT-geometrieën eerst op via query_sparql(), "
        "voer de ruimtelijke join daarna lokaal uit (bijv. met Shapely in Python). "
        "Zie ook: semantics_describe_topic('geometry')."
    ]

def _find_large_wkt_result_risk(query: str) -> list[str]:
    """Detecteer geo:asWKT geselecteerd zonder voldoende kleine LIMIT.

    Polygoongeometrie is tekstueel groot. Gemeten (2026-09-03): 100 rijen
    polygoon-WKT van archeologische rijksmonumenten was al ruim 500.000
    tekens en overschreed de resultaatlimiet van een tool-aanroep, ook al
    was het maar 100 rijen -- de bottleneck is hier tekstlengte per rij, niet
    het aantal rijen. Dit treft alleen SELECT-queries; ASK-queries geven
    sowieso maar een boolean terug.
    """
    wkt_vars = set(WKT_BINDING_PATTERN.findall(query))
    if not wkt_vars:
        return []

    select_match = re.search(r"SELECT\b(.*?)\bWHERE\b", query, re.IGNORECASE | re.DOTALL)
    if not select_match:
        return []

    select_clause = select_match.group(1)
    selected_wkt = "*" in select_clause or any(
        re.search(rf"\?{re.escape(var)}\b", select_clause) for var in wkt_vars
    )
    if not selected_wkt:
        return []

    limit_matches = LIMIT_PATTERN.findall(query)
    limit_value = int(limit_matches[-1]) if limit_matches else None

    if limit_value is not None and limit_value <= _SAFE_WKT_LIMIT:
        return []

    limit_desc = f"met LIMIT {limit_value}" if limit_value is not None else "zonder LIMIT"
    return [
        f"Query selecteert geo:asWKT {limit_desc}. Polygoongeometrie kan "
        "enkele duizenden tekens per rij zijn -- 100 van zulke rijen "
        "overschreed in test al ruim 500.000 tekens en de tool-resultaatlimiet "
        f"('Tool result too large'). Gebruik LIMIT <= {_SAFE_WKT_LIMIT} als je "
        "de ruwe WKT echt nodig hebt, of gebruik "
        "grootste_monumenten_oppervlakte() als je eigenlijk de oppervlakte "
        "wilt weten -- die berekent server-side met geof:area() en stuurt "
        "nooit ruwe WKT terug, ongeacht het aantal monumenten."
    ]


def _find_groupby_overflow_risk(query: str) -> list[str]:
    """Detecteer GROUP BY met lange tekstvelden die Virtuoso niet kan verwerken."""
    if "GROUP BY" not in query.upper():
        return []

    risky_vars = set(LONG_TEXT_BINDINGS.findall(query))
    if not risky_vars:
        return []

    warnings = []
    for var in risky_vars:
        groupby_pattern = re.compile(
            rf"GROUP\s+BY\b.*\?{re.escape(var)}\b", re.IGNORECASE | re.DOTALL
        )
        if groupby_pattern.search(query):
            warnings.append(
                f"?{var} is gebonden via een omschrijving- of naampad en staat in GROUP BY. "
                "Virtuoso geeft hier de fout 'Value of ANY type column too long'. "
                f"Herschrijf: haal ?{var} op buiten de GROUP BY via een subquery op twee niveaus."
            )
    return warnings

def _find_unsafe_label_filters(query: str) -> list[str]:
    """Detect FILTER expressions that compare a skos:prefLabel-bound
    variable directly to a string literal, without STR().

    Labels in this dataset are frequently language-tagged (e.g. "Zwolle"@nl).
    Comparing such a variable to a plain string in a FILTER (e.g.
    FILTER(?label = "Zwolle") or FILTER(?label IN ("Zwolle", "Amersfoort")))
    does not match the language-tagged RDF term and silently returns zero
    results, with no error. Wrapping in STR(), or resolving the label to a
    URI first via resolve_concept_label(), avoids this.
    """
    label_vars = set(LABEL_BINDING_PATTERN.findall(query))

    if not label_vars:
        return []

    warnings: list[str] = []

    for filter_body in FILTER_BLOCK_PATTERN.findall(query):
        for var in label_vars:
            var_pattern = re.compile(rf"\?{re.escape(var)}\b")

            if not var_pattern.search(filter_body):
                continue

            # If STR() already wraps the variable somewhere in this filter,
            # treat it as safe.
            str_wrapped = re.search(
                rf"STR\s*\(\s*\?{re.escape(var)}\s*\)", filter_body, re.IGNORECASE
            )

            if str_wrapped:
                continue

            warnings.append(
                f"FILTER gebruikt ?{var}, dat gebonden is via skos:prefLabel, "
                f"zonder STR(). {LANGUAGE_TAG_WARNING}"
            )

    return warnings


def validate_sparql(query: str) -> dict:
    """Validate a SPARQL query against known RCE CHO pitfalls.

    This validator does not validate domain classes or properties.
    Use ontology tools for that.
    """
    errors: list[str] = []
    warnings: list[str] = []

    q = query
    q_upper = q.upper()

    for prefix in FORBIDDEN_PREFIXES:
        if prefix in q:
            warnings.append(
                f"Verdachte prefix gevonden: {prefix}. "
                "Controleer met ontology_search() of deze prefix echt bestaat."
            )

    for term in FORBIDDEN_LANGUAGE_FILTERS:
        if term in q:
            warnings.append(
                f"Taalfilter gevonden: {term}. "
                "Controleer of labels in deze data daadwerkelijk taalgetagd zijn."
            )

    warnings.extend(_find_unsafe_label_filters(q))
    warnings.extend(_find_monument_uri_concat_risk(q))
    warnings.extend(_find_images_cho_uri_about_risk(q))
    warnings.extend(_find_large_wkt_result_risk(q))
    warnings.extend(_find_groupby_overflow_risk(q))
    warnings.extend(_find_geosparql_timeout_risk(q))
    warnings.extend(_find_order_by_optional_timeout_risk(q))
    warnings.extend(_find_cartesian_product_risk(q))
    warnings.extend(_find_untyped_numeric_literal_risk(q))
    warnings.extend(_find_missing_formeel_standpunt(q))

    select_pos = q_upper.find("SELECT")
    from_pos = q_upper.find("FROM")
    where_pos = q_upper.find("WHERE")
    is_ask = bool(re.search(r"\bASK\b", q_upper))

    if select_pos == -1 and not is_ask:
        errors.append("SELECT ontbreekt.")

    if where_pos == -1:
        errors.append("WHERE ontbreekt.")

    uses_named_graph = "GRAPH " in q_upper

    if from_pos == -1 and not uses_named_graph:
        warnings.append(
            "Geen FROM of GRAPH gevonden. Dit kan bewust zijn bij queries "
            "over meerdere named graphs. Controleer of dit gewenst is. "
            f"Gebruik anders FROM <{DEFAULT_DATASET_GRAPH}> of expliciete GRAPH-blokken."
        )

    if select_pos != -1 and from_pos != -1 and from_pos < select_pos:
        errors.append(
            "FROM staat vóór SELECT. Gebruik: SELECT ... FROM ... WHERE ..."
        )

    if select_pos != -1 and from_pos != -1 and where_pos != -1:
        if not (select_pos < from_pos < where_pos):
            errors.append(
                "Onjuiste SPARQL-volgorde. Gebruik: "
                "SELECT ... FROM ... WHERE ..."
            )

    expected_from = f"FROM <{DEFAULT_DATASET_GRAPH}>"

    if "FROM" in q_upper and expected_from not in q:
        warnings.append(
            f"Controleer de graph. Verwacht vaak: {expected_from}. "
            "Bij cross-graph queries kan een andere aanpak nodig zijn."
        )

    if UNALIASED_SELECT_COUNT_PATTERN.search(q):
        errors.append(
            "Gebruik een alias bij COUNT: "
            "SELECT (COUNT(DISTINCT ?rm) AS ?aantal)"
        )

    if "COUNT(" in q_upper and "DISTINCT" not in q_upper:
        warnings.append(
            "Gebruik meestal COUNT(DISTINCT ?var) bij tellingen met joins."
        )

    if (
        "SELECT " in q_upper
        and "DISTINCT" not in q_upper
        and "COUNT(" not in q_upper
    ):
        warnings.append(
            "Overweeg SELECT DISTINCT bij lijstqueries met joins."
        )

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
    }


def format_validation_report(query: str) -> str:
    """Return a human-readable validation report."""
    result = validate_sparql(query)

    if result["valid"] and not result["warnings"]:
        return "OK: geen bekende fouten gevonden."

    lines = ["Validatierapport:"]

    for error in result["errors"]:
        lines.append(f"ERROR: {error}")

    for warning in result["warnings"]:
        lines.append(f"WARNING: {warning}")

    return "\n".join(lines)


def has_blocking_errors(query: str) -> bool:
    result = validate_sparql(query)
    return not result["valid"]