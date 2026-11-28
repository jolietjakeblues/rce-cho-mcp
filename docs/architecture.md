# Architecture

## RCE CHO MCP

Version: 0.7.0-beta

---

# Vision

The RCE CHO MCP project provides a natural language interface to the Dutch Cultural Heritage Objects (CHO) Linked Data endpoint.

The goal is not simply to generate SPARQL queries. The goal is to enable researchers, heritage professionals, information specialists and software developers to explore Dutch cultural heritage data without requiring detailed knowledge of SPARQL or the CEO ontology.

The MCP server acts as an intelligent bridge between a Large Language Model and the RCE CHO SPARQL endpoint.

---

# Design Principles

The project follows several principles.

## Domain first

The ontology is the source of truth.

The language model must never invent classes, properties or query paths.

---

## Small responsibilities

Every module has exactly one responsibility.

Examples:

* endpoint communication
* validation
* ontology knowledge
* query planning
* result formatting

---

## Explainable behaviour

Every SPARQL query should be understandable.

The system should always be able to explain:

* why a class was chosen
* why a property was chosen
* why a UNION was used
* why DISTINCT was required

Nothing should be "magic".

---

## Safe by default

The MCP should prevent common mistakes before they reach the endpoint.

Examples include:

* missing FROM clause
* invalid query order
* forbidden prefixes
* invalid properties
* unsupported ontology paths

---

## Reusable

The project should not depend on one specific LLM.

Claude may currently provide the best results, but the architecture should also support future MCP clients such as ChatGPT, Gemini or others.

---

# System Architecture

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

# Project Structure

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

# Responsibilities

## server.py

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

## http_server.py

Runs the server over Streamable HTTP (used in production, e.g. on
Render) instead of stdio.

---

## config.py

Environment-driven configuration: the endpoint URLs of all datasets (CHO
with its fallback service, MASS, Afbeeldingen, Bibliotheek,
Gemeentegeschiedenis with its service, Kadaster KKG), the default graph,
the Network of Terms endpoint and the `User-Agent`. Twelve environment
variables in total; `PORT` and `HOST` are read by `http_server.py` only.

---

## ontology/ (loader.py, registry.py, api.py)

Loads and queries the bundled CEO ontology (`CEO_RCE.ttl`): classes,
properties, domains/ranges, labels and comments. Static -- describes
what the ontology *defines*, not what the live data contains.

---

## references.py

Single source for the `verwijzingen` tool, the `rce-cho://verwijzingen`
resource and the README table: links to the Linked Data Voorziening (LDV)
of the RCE (frontend, SPARQL editor and endpoint per dataset) and to the
CEO ontology. Reads the version and date from the header of the bundled
`CEO_RCE.ttl` so the reference cannot drift from the file.

---

## routing.py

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

## stats.py

Live dataset statistics and empirical path exploration: dataset-wide
totals, per-class/per-property instance counts, and forward/backward
predicate discovery sampled from live instances. Complements `ontology/`
with what is *actually present* in the data.

---

## resolver.py

Resolves SKOS `prefLabel`s to concept URIs within known named graphs,
and describes an arbitrary resource URI (all its predicates and values).

---

## gemeente.py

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

## area.py

Computes monument surface area on the fly from polygon geometry
(`geof:area()`), for the subset of monuments without a materialized
area field, using a two-stage subquery (via `queries.py`) to avoid the
`ORDER BY` + `OPTIONAL` timeout.

---

## brk_spatial.py

Spatial join between RCE monument geometry and Kadaster KKG parcels,
as a geometrically verified alternative to RCE's own (not guaranteed
complete) BRK relation.

---

## queries.py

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

## pitfalls.py

Canonical Dutch warning snippets for recurring query pitfalls (language-
tagged labels, the `ORDER BY`+`OPTIONAL` two-stage-subquery remedy, the
cartesian-product warning), shared by `validator.py`, `sparql.py`,
`resolver.py` and `prompts.py` instead of each repeating its own copy.

---

## limits.py

Shared result-limit tiers (e.g. `LIST_MAX_LIMIT`) for tools that return
a bounded sample/list, so similarly-weighted tools don't end up with
arbitrarily different limits.

---

## semantics.py

Interpretation rules for dataset semantics, as 17 topics: functions, legal
status, monument aard, names, descriptions, identifiers, addresses, geometry,
kadaster, archaeology, formeel standpunt, municipalities, municipal history,
maritime heritage, images, library and REST wrappers -- the paths and
pitfalls a client needs to query these correctly. Also the source of the
known value URIs used by `gemeente.py` and `area.py`. This is the largest
module (about 1,800 lines) and the main place where hard-coded, dated
knowledge lives.

---

## graphs.py

Registry of the known CHO named graphs (29, of which 2 are not queryable)
and of the graphs of the other datasets (Afbeeldingen, Bibliotheek, MASS,
Gemeentegeschiedenis), which exist on their own endpoint only.

---

## termennetwerk.py

Client for the public NDE Network of Terms GraphQL API: fuzzy,
synonym-aware concept search (CHT, ABR, Wikidata, AAT) and reverse
URI-to-label lookup.

---

## validator.py

Checks a SPARQL query against known RCE CHO pitfalls before execution:
unsafe label filters, forbidden prefixes, untyped numeric literals,
`ORDER BY`+`OPTIONAL` timeouts, cartesian-product risk, `GROUP BY`
overflow, GeoSPARQL timeout patterns, and query-clause ordering. Does
not validate classes or properties against the ontology.

---

## sparql.py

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

## prompts.py

Contains `WORKFLOW_INSTRUCTIONS`, the server-level guidance (passed to
FastMCP's `instructions=`) covering the role of the server, routing per
dataset, the three fixed interpretation rules (formeel standpunt, Archis2
numbers, municipal mergers), tool ordering, dataset-semantics patterns and
SPARQL design rules.

---

# Processing Pipeline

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

# Development Strategy

The project evolves in small stable releases. Release notes per version
are in `docs/releasenotesv*.md`.

## Delivered

| Version | Content |
|---|---|
| 0.1 (alpha) | Stable MCP server, basic ontology, basic validator, basic query execution |
| 0.2 (beta) | POST-based execution, Speedy default with Virtuoso fallback, dataset semantics, improved validation, live statistics and path exploration, Network of Terms, GeoJSON export |
| 0.5 (beta) | Audit release: municipality, area and BRK spatial-join tools, MASS dataset, MCP Resources and Prompts, structured logging, schema-level parameter constraints, offline pytest suite |
| 0.6 (beta) | Afbeeldingen and Bibliotheek datasets, `verwijzingen`, the fixed rule on formeel standpunt (31 tools) |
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

## Version 1.0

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

# Testing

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

# Open Source

The project is developed as an open-source reference implementation.

Goals:

* readable code

* clear documentation

* reproducible examples

* transparent development

The project is not affiliated with the Rijksdienst voor het Cultureel Erfgoed.

It uses the publicly available RCE CHO Linked Data endpoint.

---

# Long-term Vision

The long-term goal is not simply an MCP server.

The goal is to create a reusable architecture for interacting with Linked Open Data through natural language.

Although the first implementation targets the Dutch Cultural Heritage Objects dataset, the same architecture should eventually support additional cultural heritage datasets by replacing the ontology and dataset-semantics modules while keeping the validator, routing and execution layers unchanged.
