import os

from rce_cho_mcp.graphs import KNOWN_GRAPH_ROWS, NON_QUERYABLE_GRAPH_KEYS

# "Virtuoso" endpoint. Live getest (2026-10-30): mist de GeoSPARQL-functie
# geof:area() (HTTP 400 "Unknown function ...geosparql/area()") -- dus NIET
# het endpoint waar de geof:area()/geof:sfIntersects()-aanroepen in area.py/
# brk_spatial.py tegen draaien (die lopen standaard via CHO_DATASET_ENDPOINT
# hieronder). Wel nog in gebruik als fallback-endpoint; de query-valkuilen
# die elders in deze codebase (validator.py/semantics.py) aan "Virtuoso"
# worden toegeschreven (GROUP BY-overflow, ORDER BY + OPTIONAL 504s,
# geof:sfWithin-timeouts) zijn niet opnieuw per-endpoint herverifieerd, dus
# behandel die toeschrijving als een naam, niet als een geverifieerd feit
# over welk van de twee endpoints hieronder de fout daadwerkelijk geeft.
CHO_SERVICE_ENDPOINT = os.getenv(
    "CHO_SERVICE_ENDPOINT",
    "https://api.linkeddata.cultureelerfgoed.nl/datasets/rce/cho/services/cho/sparql",
)

# "Speedy" endpoint: standards-compliant SPARQL 1.1. Live getest
# (2026-10-30): ondersteunt geof:area() wel (HTTP 200, correct resultaat) --
# dit is het endpoint dat area.py/brk_spatial.py in de praktijk gebruiken,
# want dit is ook de standaard SPARQL_ENDPOINT hieronder.
CHO_DATASET_ENDPOINT = os.getenv(
    "CHO_DATASET_ENDPOINT",
    "https://api.linkeddata.cultureelerfgoed.nl/datasets/rce/cho/sparql",
)

# Speedy is the default; Virtuoso is used as a fallback by execute_sparql()
# when Speedy is unreachable or returns a gateway-level error (502/503/504).
SPARQL_ENDPOINT = os.getenv(
    "SPARQL_ENDPOINT",
    CHO_DATASET_ENDPOINT,
)

SPARQL_FALLBACK_ENDPOINT = os.getenv(
    "SPARQL_FALLBACK_ENDPOINT",
    CHO_SERVICE_ENDPOINT,
)

DEFAULT_DATASET_GRAPH = os.getenv(
    "RCE_CHO_GRAPH",
    "https://linkeddata.cultureelerfgoed.nl/graph/instanties-rce",
)

# Short, stable aliases kept for backward compatibility with existing callers.
KNOWN_GRAPHS = {
    "owms": "https://linkeddata.cultureelerfgoed.nl/graph/owms",
    "instanties-rce": "https://linkeddata.cultureelerfgoed.nl/graph/instanties-rce",
    "abr": "https://data.cultureelerfgoed.nl/term/id/abr/2/thesaurus",
    "cht": "https://data.cultureelerfgoed.nl/term/id/cht/thesaurus",
    "bebouwdeomgeving": "https://linkeddata.cultureelerfgoed.nl/graph/bebouwdeomgeving",
}

# Fill in every other graph known to graphs_list() so a graph_name a client
# just discovered there is guaranteed to also work in resolve_concept_label().
for _row in KNOWN_GRAPH_ROWS:
    if _row["key"] not in KNOWN_GRAPHS and _row["key"] not in NON_QUERYABLE_GRAPH_KEYS:
        KNOWN_GRAPHS[_row["key"]] = _row["uri"]

del _row

USER_AGENT = "rce-cho-mcp/0.7.0b1"

# Kadaster Kennisgraph (KKG) SPARQL-endpoint, gebruikt door brk_spatial.py voor
# de spatial join tussen RCE-monumentgeometrie en Kadaster-percelen. Zelfde
# endpoint als de losse kadaster-kkg-mcp server (mcp__kadaster-kkg__*); hier
# rechtstreeks aangeroepen zodat brk_spatial geen afhankelijkheid heeft op die
# losse MCP-server-runtime.
KKG_SPARQL_ENDPOINT = os.getenv(
    "KKG_SPARQL_ENDPOINT",
    "https://api.labs.kadaster.nl/datasets/kadaster/kkg/services/kkg/sparql",
)

# RCE MASS: "Maritiem Archeologische Scheepswrakken database" -- aparte
# dataset/endpoint voor maritiem erfgoed (scheepswrakken wereldwijd), met
# een eigen schema.org-achtige vocabulaire (sdo:Vehicle/Place/GeoCoordinates),
# los van de CEO-ontologie en los van het CHO-endpoint hierboven. Zie
# semantics_describe_topic('maritime'). Live getest (2026-10-30): de data
# zit in het default-graph van dit endpoint, geen GRAPH-restrictie nodig.
MASS_SPARQL_ENDPOINT = os.getenv(
    "MASS_SPARQL_ENDPOINT",
    "https://api.linkeddata.cultureelerfgoed.nl/datasets/rce/mass/sparql",
)

# RCE Afbeeldingen (Beeldbank): aparte dataset/endpoint met foto's,
# bouwtekeningen en prenten in schema.org-vocabulaire (sdo:Photograph /
# ImageObject), gekoppeld aan rijksmonumenten via sdo:about -> monumentknoop
# met het rijksmonumentnummer als sdo:identifier (sinds november 2026). Zie
# semantics_describe_topic('images'). Live getest (2026-11-17): de hoofddata
# staat in de named graph .../rce/afbeeldingen/graphs/photos (~18,9 miljoen
# triples, 565.170 foto's).
AFBEELDINGEN_SPARQL_ENDPOINT = os.getenv(
    "AFBEELDINGEN_SPARQL_ENDPOINT",
    "https://api.linkeddata.cultureelerfgoed.nl/datasets/rce/afbeeldingen/sparql",
)

# RCE Bibliotheek: aparte dataset/endpoint met de bibliotheekcatalogus
# (boeken en tijdschriftartikelen) in schema.org-vocabulaire. Zie
# semantics_describe_topic('library'). Live geteld (2026-11-24, na de
# vernieuwing van de dataset): named graphs
# .../rce/bibliotheek/graphs/books (216.866 boeken) en .../graphs/article
# (120.461 artikelen).
BIBLIOTHEEK_SPARQL_ENDPOINT = os.getenv(
    "BIBLIOTHEEK_SPARQL_ENDPOINT",
    "https://api.linkeddata.cultureelerfgoed.nl/datasets/rce/bibliotheek/sparql",
)

# RCE Gemeentegeschiedenis: de officiele gemeentegeschiedenis als linked data
# (opvolger van gemeentegeschiedenis.nl / ErfGeo; HG2 bestaat niet meer), in
# de PLATO-ontologie (https://w3id.org/plato#). Zie
# semantics_describe_topic('gemeentegeschiedenis'). Live getest (2026-11-20):
# vier named graphs (.../erfgeo/gemeentegeschiedenis/graphs/...), 1.703
# gemeenten vanaf 1812 met 3.247 historische grensgeometrieen.
GEMEENTEGESCHIEDENIS_SPARQL_ENDPOINT = os.getenv(
    "GEMEENTEGESCHIEDENIS_SPARQL_ENDPOINT",
    "https://api.linkeddata.cultureelerfgoed.nl/datasets/rce/gemeentegeschiedenis/sparql",
)

# Virtuoso-service van dezelfde dataset. Twee rollen: fallback als het
# endpoint hierboven niet bereikbaar is, en EERSTE keus voor ruimtelijke
# query's -- live getest (2026-11-20): geof:sfIntersects werkt hier wel,
# op het Speedy-endpoint hierboven niet ("Unknown function").
GEMEENTEGESCHIEDENIS_SERVICE_ENDPOINT = os.getenv(
    "GEMEENTEGESCHIEDENIS_SERVICE_ENDPOINT",
    "https://api.linkeddata.cultureelerfgoed.nl/datasets/rce/gemeentegeschiedenis"
    "/services/gemeentegeschiedenis/sparql",
)

# Public, unauthenticated GraphQL API of the NDE Network of Terms
# (https://termennetwerk.netwerkdigitaalerfgoed.nl/), used for fuzzy
# concept search with synonyms across published thesauri (CHT, ABR, ...).
TERMENNETWERK_ENDPOINT = os.getenv(
    "TERMENNETWERK_ENDPOINT",
    "https://termennetwerk-api.netwerkdigitaalerfgoed.nl/graphql",
)
