# Referentie-client / Reference client

**Nederlands** | [English](#english)

---

## Nederlands

Dit is een uitgewerkt voorbeeld van één manier om de RCE CHO MCP te gebruiken — een Nederlandstalige
vraagparser, querybouwer en pipeline. Het is **geen onderdeel van de MCP-server**
en wordt niet als tool aangeboden.

De taak van de server is generieke Linked Data-mogelijkheden aan te bieden (ontologie-inspectie,
labelresolutie, validatie, het uitvoeren van ruwe SPARQL). Een Nederlandse zin omzetten in een query
is een zaak van de client — elke LLM-client kan die redenering uitvoeren met de tools van de server.
Deze map laat zien hoe dat ook zonder LLM kan, voor test- en benchmarkdoeleinden (zie `tests/benchmark_*.md`).

Status: dit is een klein, illustratief voorbeeld (ongeveer 130 regels) dat niet samen met de server
wordt onderhouden en geen eigen tests heeft. Het stamt uit het eerdere op een planner gebaseerde ontwerp en
dekt de sindsdien toegevoegde datasets en tools (Afbeeldingen, Bibliotheek, Gemeentegeschiedenis, routering)
niet. Gebruik het als inspiratie, niet als referentie voor de huidige toolset; zie
`docs/CAPABILITIES.md` daarvoor.

Voeg om het te draaien de repo-root toe aan `PYTHONPATH`, zodat zowel `reference_client` als het
geïnstalleerde pakket `rce_cho_mcp` vindbaar zijn.

---

## English

This is a worked example of one way to consume the RCE CHO MCP — a Dutch-language
question parser, query builder, and pipeline. It is **not part of the MCP server**
and is not exposed as a tool.

The server's job is to expose generic Linked Data capabilities (ontology
introspection, label resolution, validation, raw SPARQL execution). Turning a
Dutch sentence into a query is a client-side concern — any LLM client can do
this reasoning using the server's tools. This folder shows one way to do it
without an LLM, for testing/benchmarking purposes (see `tests/benchmark_*.md`).

Status: this is a small, illustrative example (about 130 lines) that is not
maintained alongside the server and has no tests of its own. It dates from the
earlier planner-based design and does not cover the datasets and tools added
since (Afbeeldingen, Bibliotheek, Gemeentegeschiedenis, routing). Use it for
inspiration, not as a reference for the current tool set; see
`docs/CAPABILITIES.md` for that.

To run it, add the repo root to `PYTHONPATH` so `reference_client` and the
installed `rce_cho_mcp` package both resolve.
