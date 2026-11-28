# Maakt de v1.0-issues aan op GitHub. Zonder -Create gebeurt er niets (proefrun).
# Vereist: gh (GitHub CLI), ingelogd met schrijfrechten op de repository.
param([switch]$Create)
$ErrorActionPreference = 'Stop'
$repo = 'jolietjakeblues/rce-cho-mcp'
$tmp = Join-Path $env:TEMP 'rce-cho-issue-body.md'
$utf8 = New-Object System.Text.UTF8Encoding($false)

function Run([string[]]$ghArgs) {
  if ($Create) { & gh @ghArgs } else { Write-Host ('[proefrun] gh ' + ($ghArgs -join ' ')) }
}

Write-Host "== Labels"
$labels = @(
  @('v1.0','0E8A16','Hoort bij de route naar versie 1.0'),
  @('besluit','D93F0B','Resultaat is een keuze, geen code'),
  @('prio:moet','B60205','Moet voor 1.0'),
  @('prio:zou','FBCA04','Zou moeten voor 1.0'),
  @('prio:kan','C5DEF5','Kan, ook na 1.0'),
  @('omvang:S','EDEDED','Minder dan een dag'),
  @('omvang:M','EDEDED','Een paar dagen'),
  @('omvang:L','EDEDED','Meer dan een paar dagen of afstemming met derden'),
  @('epic','5319E7','Thema-issue met checklist'),
  @('thema:contract','1D76DB','Thema 1: Contract en stabiliteit'),
  @('thema:juistheid','1D76DB','Thema 2: Juistheid en kennisborging'),
  @('thema:robuustheid','1D76DB','Thema 3: Technische robuustheid en performance'),
  @('thema:security','1D76DB','Thema 4: Security en hosting'),
  @('thema:release','1D76DB','Thema 5: Release, packaging en CI'),
  @('thema:documentatie','1D76DB','Thema 6: Documentatie'),
  @('thema:governance','1D76DB','Thema 7: Beheer en governance')
)

foreach ($l in $labels) {
  Run @('label','create',$l[0],'--color',$l[1],'--description',$l[2],'--repo',$repo,'--force')
}

Write-Host "== Milestones"
$milestones = @('v0.7.0','v0.8.0','v0.9.0','v1.0.0-rc','v1.0.0','na 1.0')
foreach ($m in $milestones) {
  if ($Create) {
    try { & gh api "repos/$repo/milestones" -f title="$m" | Out-Null } catch { Write-Host "milestone $m bestaat al of kon niet worden aangemaakt" }
  } else { Write-Host "[proefrun] milestone $m" }
}

$numbers = @{}
function New-Issue([string]$id, [string]$title, [string]$labels, [string]$milestone, [string]$body) {
  [System.IO.File]::WriteAllText($tmp, $body, $utf8)
  $a = @('issue','create','--repo',$repo,'--title',$title,'--label',$labels,'--milestone',$milestone,'--body-file',$tmp)
  if ($Create) {
    $url = & gh @a
    $numbers[$id] = ($url -split '/')[-1]
    Write-Host "$id -> $url"
  } else {
    Write-Host "[proefrun] issue $title  [$labels]  milestone=$milestone"
    $numbers[$id] = '?'
  }
}

Write-Host "== Issues"

New-Issue '1.1' '[1.1] Publiek contract vastleggen en bevriezen' 'v1.0,thema:contract,prio:moet,omvang:M' 'v0.8.0' @'
**Werkpakket 1.1**, thema 1: Contract en stabiliteit.

Leg per tool, resource en prompt de naam, parameters, resultaatvorm en foutcodes vast als contract. Semver en deprecatiebeleid (bijvoorbeeld: minimaal één minor-release waarschuwing vóór verwijderen).

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 1 (geen vastgelegd, bewaakt publiek contract)

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '1.2' '[1.2] Contracttest' 'v1.0,thema:contract,prio:moet,omvang:S' 'v0.8.0' @'
**Werkpakket 1.2**, thema 1: Contract en stabiliteit.

Snapshot van toolnamen, JSON-schema’s en annotaties; faalt bij een wijziging zonder bewuste update. Nu wordt alleen het aantal getest.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 1 (geen vastgelegd, bewaakt publiek contract)

**Hangt samen met:** WP 1.1

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '1.3' '[1.3] Naamgeving harmoniseren' 'v1.0,thema:contract,prio:moet,omvang:M,besluit' 'v0.8.0' @'
**Werkpakket 1.3**, thema 1: Contract en stabiliteit.

Mix van Nederlands en Engels (`ontology_search`, `zoek_concept_termennetwerk`, `resolve_gemeente`, `grootste_monumenten_oppervlakte`). Besluit: laten staan, of nieuwe namen met oude als alias en deprecatie. Moet vóór de freeze.

**Prioriteit:** moet voor 1.0 · **Omvang:** S–M · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '1.4' '[1.4] Uniforme resultaat- en foutvorm' 'v1.0,thema:contract,prio:zou,omvang:L' 'v0.9.0' @'
**Werkpakket 1.4**, thema 1: Contract en stabiliteit.

Nu: tekst met `[CODE]`, vrije tekst (“Fout bij …”) of dict met `error`. Eén foutenveloppe; voor datatools overwegen om MCP structured output te gebruiken. Onderzoek eerst wat clients ondersteunen.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 1 (geen vastgelegd, bewaakt publiek contract)

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** L · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '1.5' '[1.5] Contextgewicht meten en begrenzen' 'v1.0,thema:contract,prio:zou,omvang:M' 'v0.9.0' @'
**Werkpakket 1.5**, thema 1: Contract en stabiliteit.

Meet de tokens van alle tool-beschrijvingen plus `WORKFLOW_INSTRUCTIONS`, stel een budget vast en verplaats details naar topics/resources die het model op verzoek ophaalt.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 11 (het contextgewicht groeit)

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '1.6' '[1.6] Eén bron voor het versienummer' 'v1.0,thema:contract,prio:moet,omvang:S' 'v0.8.0' @'
**Werkpakket 1.6**, thema 1: Contract en stabiliteit.

Nu handmatig in `pyproject.toml`, `config.USER_AGENT`, README (2x), INSTALL en architecture. Lees uit `importlib.metadata`; test dat de rest meeloopt.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 8 (geen release- en publicatieproces)

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '1.7' '[1.7] Stabiel versus experimenteel' 'v1.0,thema:contract,prio:zou,omvang:S' 'v1.0.0-rc' @'
**Werkpakket 1.7**, thema 1: Contract en stabiliteit.

Markeer in de documentatie (en eventueel in de tool-beschrijving) wat stabiel is en wat experimenteel blijft, bijvoorbeeld de nieuwe Gemeentegeschiedenis-tool.

**Hangt samen met:** WP 1.1

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** S · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '2.1' '[2.1] Live-regressiesuite' 'v1.0,thema:juistheid,prio:moet,omvang:L' 'v0.9.0' @'
**Werkpakket 2.1**, thema 2: Juistheid en kennisborging.

Zet de handmatige benchmarks om in uitvoerbare scenario’s (pytest-marker `live`, nachtelijke GitHub Action, met toleranties): gemeenteaantal, formeel standpunt, herindelingen (Voorne aan Zee), foto’s via rijksmonumentnummer, boeken en artikelen, gemeentegeschiedenis, spatial join, routering.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 3 (geen live-regressietests)

**Prioriteit:** moet voor 1.0 · **Omvang:** L · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '2.2' '[2.2] Drift-bewaking van kennisclaims' 'v1.0,thema:juistheid,prio:moet,omvang:L' 'v0.9.0' @'
**Werkpakket 2.2**, thema 2: Juistheid en kennisborging.

Script dat de geteste aantallen in `semantics.py` en docstrings opnieuw telt en afwijkingen meldt. Verplaats aantallen uit tool-docstrings naar topics met een datumveld.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 4 (kennis met datum in de code veroudert)

**Hangt samen met:** WP 2.1

**Prioriteit:** moet voor 1.0 · **Omvang:** L · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '2.3' '[2.3] Ontologie-actualiteit en consistentie' 'v1.0,thema:juistheid,prio:moet,omvang:M' 'v0.8.0' @'
**Werkpakket 2.3**, thema 2: Juistheid en kennisborging.

Nachtelijke vergelijking van de gebundelde `CEO_RCE.ttl` (nu 1.5.1, 24-06-2026) met de upstream-versie; test dat alle `ceo:`-classes en -properties in `semantics.py`, validator, `gemeente.py` en `area.py` in de ontologie bestaan. Beschrijf de updateprocedure.

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '2.4' '[2.4] Validator verbeteren' 'v1.0,thema:juistheid,prio:zou,omvang:L' 'v0.9.0' @'
**Werkpakket 2.4**, thema 2: Juistheid en kennisborging.

(a) Echte SPARQL-parsing (rdflib) voor syntax en structuur in plaats van tekstzoeken. (b) Optionele controle op onbekende `ceo:`-termen. (c) Generieke controles voor MASS, Afbeeldingen, Bibliotheek en Gemeentegeschiedenis (GRAPH-restrictie, LIMIT, WKT).

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 6 (validator is tekstgebaseerd)

**Hangt samen met:** WP 2.5

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** L · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '2.5' '[2.5] Besluit: valideren afdwingen of adviseren' 'v1.0,thema:juistheid,prio:moet,omvang:S,besluit' 'v0.8.0' @'
**Werkpakket 2.5**, thema 2: Juistheid en kennisborging.

Nu aan de client; de achtergrondnotitie zegt dat het niet wordt afgedwongen. Optie: `query_sparql` voegt waarschuwingen toe aan het resultaat zonder te blokkeren. Leg de keuze vast.

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '2.6' '[2.6] `describe_resource_uri` repareren' 'v1.0,thema:juistheid,prio:moet,omvang:S' 'v0.8.0' @'
**Werkpakket 2.6**, thema 2: Juistheid en kennisborging.

Optionele `graph`-parameter, of zoeken over de bekende graphs. Nu 0 feiten voor concepten in OWMS en thesauri.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 5 (`describe_resource_uri` zoekt alleen in de default graph)

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '2.7' '[2.7] Taalbeleid' 'v1.0,thema:juistheid,prio:zou,omvang:M,besluit' 'v1.0.0-rc' @'
**Werkpakket 2.7**, thema 2: Juistheid en kennisborging.

Tooluitvoer en instructies zijn Nederlands, docs zijn Nederlands en Engels door elkaar. Kies: Nederlands-only uitvoer, of ook Engels voor internationale clients.

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** S–M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '2.8' '[2.8] Gemeentegeschiedenis in `monumenten_in_gemeente`?' 'v1.0,thema:juistheid,prio:kan,omvang:M' 'v1.0.0-rc' @'
**Werkpakket 2.8**, thema 2: Juistheid en kennisborging.

Bewust niet gedaan in 0.7.0 (eigen historie stopt 2021-01-01; 2022–2023 alleen in TOOI-graph; extra cross-endpoint-afhankelijkheid). Bevestig of herzie dat voor 1.0.

**Prioriteit:** kan voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '2.9' '[2.9] Ideeën uit eerder verbetervoorstel' 'v1.0,thema:juistheid,prio:kan,omvang:M' 'na 1.0' @'
**Werkpakket 2.9**, thema 2: Juistheid en kennisborging.

Query-cache, `resolve_image` (Beeldbank-bestandsnaam naar afbeeldings-URL), query-bibliotheek: niet gebouwd. Beoordelen of ze in 1.0 of daarna horen.

**Prioriteit:** kan voor 1.0 · **Omvang:** M · **Fase:** na 1.0

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '3.1' '[3.1] Niet-blokkerende tools' 'v1.0,thema:robuustheid,prio:moet,omvang:M' 'v0.9.0' @'
**Werkpakket 3.1**, thema 3: Technische robuustheid en performance.

Draai synchrone netwerkaanroepen in een thread (`asyncio.to_thread`) of stap over op een async HTTP-client, zodat één trage query niet alle gebruikers van de gedeelde server ophoudt.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 2 (sync-tools blokkeren de HTTP-server)

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '3.2' '[3.2] Caching en snelheid' 'v1.0,thema:robuustheid,prio:zou,omvang:M' 'v0.9.0' @'
**Werkpakket 3.2**, thema 3: Technische robuustheid en performance.

De statistiektools duren 21–114 s en de data wordt dagelijks ververst: in-process TTL-cache of voorberekende snapshot. Controleer wat de typische client-time-out is (aanname: ca. 60 s).

**Hangt samen met:** WP 3.1

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '3.3' '[3.3] Time-outs en herstel' 'v1.0,thema:robuustheid,prio:zou,omvang:M' 'v0.9.0' @'
**Werkpakket 3.3**, thema 3: Technische robuustheid en performance.

Nu één fallbackpoging, en geen fallback voor MASS, Afbeeldingen en Bibliotheek. Overweeg beperkte retries met backoff en duidelijke melding bij brononbereikbaarheid.

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '3.4' '[3.4] Typecontrole en coverage' 'v1.0,thema:robuustheid,prio:zou,omvang:M' 'v0.9.0' @'
**Werkpakket 3.4**, thema 3: Technische robuustheid en performance.

mypy of pyright in CI en een coverage-ondergrens.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 12 (testdekking heeft gaten)

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '3.5' '[3.5] Ontbrekende tests en end-to-end-test' 'v1.0,thema:robuustheid,prio:moet,omvang:M' 'v0.8.0' @'
**Werkpakket 3.5**, thema 3: Technische robuustheid en performance.

Tests voor `termennetwerk.py` en `http_server.py`; een test die de server via het MCP-protocol start (list tools, `ping`, `graphs_list`).

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 12 (testdekking heeft gaten)

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '3.6' '[3.6] Afhankelijkheden vastzetten' 'v1.0,thema:robuustheid,prio:moet,omvang:L,besluit' 'v0.9.0' @'
**Werkpakket 3.6**, thema 3: Technische robuustheid en performance.

Lockfile of constraints voor reproduceerbare builds; matrix met laagste en nieuwste toegestane `mcp`. Besluit: 1.0 op `mcp` 1.x of eerst migreren naar 2.x (FastMCP wordt MCPServer).

**Prioriteit:** moet voor 1.0 · **Omvang:** M–L · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '3.7' '[3.7] Kennis uit Python naar data-bestanden' 'v1.0,thema:robuustheid,prio:zou,omvang:L' 'v1.0.0-rc' @'
**Werkpakket 3.7**, thema 3: Technische robuustheid en performance.

Splits `semantics.py` (één groot Python-bestand) in bestanden per topic met een vast schema (bijvoorbeeld YAML of Markdown met frontmatter) en schema-test. Beter te reviewen door RCE-domeinexperts en past bij het eigen principe “zo min mogelijk hardgecodeerde kennis”.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 4 (kennis met datum in de code veroudert)

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** L · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '4.1' '[4.1] Besluit over publieke toegang' 'v1.0,thema:security,prio:moet,omvang:M,besluit' 'v0.9.0' @'
**Werkpakket 4.1**, thema 4: Security en hosting.

Nu anoniem en zonder limiet. De server is read-only op publieke bronnen, maar kan zware queries (tot 60–120 s) naar de RCE-endpoints doorgeven. Opties: rate limiting aan de rand, optionele API-key, Host/Origin-allowlist.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 7 (gehoste server zonder toegangs- of belastingsbeperking)

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '4.2' '[4.2] DNS-rebinding-bescherming weer aan' 'v1.0,thema:security,prio:zou,omvang:S' 'v0.9.0' @'
**Werkpakket 4.2**, thema 4: Security en hosting.

`TransportSecuritySettings` ondersteunt `allowed_hosts` en `allowed_origins`: zet alleen het eigen domein toe in plaats van de bescherming uit te zetten.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 7 (gehoste server zonder toegangs- of belastingsbeperking)

**Hangt samen met:** WP 4.1

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** S · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '4.3' '[4.3] Container hardenen' 'v1.0,thema:security,prio:zou,omvang:S' 'v0.9.0' @'
**Werkpakket 4.3**, thema 4: Security en hosting.

Niet-root gebruiker, `.dockerignore`, `HEALTHCHECK`, vastgepinde basisimage, kwetsbaarhedenscan (pip-audit of Trivy) in CI.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 7 (gehoste server zonder toegangs- of belastingsbeperking)

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** S · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '4.4' '[4.4] Observability' 'v1.0,thema:security,prio:zou,omvang:M' 'v1.0.0-rc' @'
**Werkpakket 4.4**, thema 4: Security en hosting.

Gestructureerde logs met request-id, tellers per tool (aantal, duur, foutcode, fallback-percentage), uptime-monitoring met alarm, en een beleid voor wat gelogd mag worden. Raakt de open privacyvraag uit de achtergrondnotitie.

**Hangt samen met:** WP 4.1

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '4.5' '[4.5] `SECURITY.md` en meldroute' 'v1.0,thema:security,prio:moet,omvang:S' 'v0.8.0' @'
**Werkpakket 4.5**, thema 4: Security en hosting.

Hoe meld je een kwetsbaarheid, wat is de reactietijd; Dependabot security updates en secret scanning aan.

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '4.6' '[4.6] Dreigingsmodel in één pagina' 'v1.0,thema:security,prio:kan,omvang:S' 'v1.0.0-rc' @'
**Werkpakket 4.6**, thema 4: Security en hosting.

Beschrijf o.a. dat tekst uit de bron (labels, omschrijvingen) als ongecontroleerde tekst bij het model terugkomt (prompt-injectie via data) en dat alle tools read-only zijn.

**Prioriteit:** kan voor 1.0 · **Omvang:** S · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '5.1' '[5.1] Releaseproces' 'v1.0,thema:release,prio:moet,omvang:M' 'v0.7.0' @'
**Werkpakket 5.1**, thema 5: Release, packaging en CI.

Vaste regels voor branches en tags (nu ca. 16 oude branches naast `main`; v0.6.1 zonder tag), één `CHANGELOG.md` in plaats van losse notes per versie, GitHub Releases per tag. Bepaal ook wat er met v0.6.1 gebeurt (alsnog taggen of opgaan in 0.7.0).

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 8 (geen release- en publicatieproces)

**Prioriteit:** moet voor 1.0 · **Omvang:** S–M · **Fase:** 0.7

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '5.2' '[5.2] Publicatie' 'v1.0,thema:release,prio:zou,omvang:M' 'v1.0.0-rc' @'
**Werkpakket 5.2**, thema 5: Release, packaging en CI.

PyPI (trusted publishing) zodat `uvx rce-cho-mcp` werkt; container-image op GHCR; vermelding in een MCP-registry; eventueel een installeerbare bundel voor Claude Desktop. Werk bij 1.0 de `pyproject.toml` bij: omschrijving noemt nog één endpoint, auteur alleen “Joop”, classifier Development Status.

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '5.3' '[5.3] CI uitbreiden' 'v1.0,thema:release,prio:zou,omvang:M' 'v0.9.0' @'
**Werkpakket 5.3**, thema 5: Release, packaging en CI.

Windows en macOS in de matrix, `python -m build` en `twine check`, coverage, typecontrole, de nachtelijke live-suite (2.1) en een linkcheck op de docs.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 12 (testdekking heeft gaten)

**Hangt samen met:** WP 2.1

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '6.1' '[6.1] Eén bron van waarheid' 'v1.0,thema:documentatie,prio:zou,omvang:M' 'v0.9.0' @'
**Werkpakket 6.1**, thema 6: Documentatie.

Genereer de toolreferentie en de topiclijst uit de code (script dat README- en CAPABILITIES-tabellen vult). Nu moet elke wijziging op vier plekken worden doorgevoerd.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 10 (documentatie niet consistent met de code)

**Hangt samen met:** WP 1.1

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** M · **Fase:** 0.9

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '6.2' '[6.2] Inconsistenties herstellen' 'v1.0,thema:documentatie,prio:moet,omvang:S' 'v0.7.0' @'
**Werkpakket 6.2**, thema 6: Documentatie.

Zie Bijlage A. Per 28-11-2026 grotendeels hersteld; open blijven de omschrijving in `pyproject.toml` en de release-administratie (tags, notes).

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.7

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '6.3' '[6.3] Gebruikersdocumentatie voor 1.0' 'v1.0,thema:documentatie,prio:moet,omvang:M' 'v1.0.0-rc' @'
**Werkpakket 6.3**, thema 6: Documentatie.

Quickstart per client (Claude Desktop, Claude Code, ChatGPT, LM Studio, Cursor), gebruik van de gehoste variant met publieke URL, voorbeeldvragen uit de benchmarks, probleemoplossing, en een eerlijke pagina over beperkingen en wat je zelf moet controleren.

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '6.4' '[6.4] Architectuurdocument actualiseren' 'v1.0,thema:documentatie,prio:moet,omvang:S' 'v0.8.0' @'
**Werkpakket 6.4**, thema 6: Documentatie.

Vervang roadmap 0.3 en 0.4 door de 1.0-criteria uit hoofdstuk 2, verwijder de verwijzing naar de verdwenen planner, voeg `routing.py` en `references.py` en alle vijf datasets toe. De systeembeschrijving kan als basis dienen.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 10 (documentatie niet consistent met de code)

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '6.5' '[6.5] Referentie-client' 'v1.0,thema:documentatie,prio:kan,omvang:S' 'v1.0.0-rc' @'
**Werkpakket 6.5**, thema 6: Documentatie.

Onderhouden en testen, of verwijderen. Nu een klein, nergens getest voorbeeld dat bij de oude benchmark-opzet hoort.

**Prioriteit:** kan voor 1.0 · **Omvang:** S · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '6.6' '[6.6] Beheerhoofdstuk invullen' 'v1.0,thema:documentatie,prio:moet,omvang:M' 'v1.0.0-rc' @'
**Werkpakket 6.6**, thema 6: Documentatie.

§10 “Beheer en randvoorwaarden” van de achtergrondnotitie (repository, licentie, eigenaar, status, bijdragen, versiebeheer). Volgt uit thema 7.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 9 (beheer en governance niet vastgelegd)

**Hangt samen met:** WP 7.1, WP 7.2, WP 7.3, WP 7.4, WP 7.5

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '7.1' '[7.1] Eigenaar, status, bus-factor' 'v1.0,thema:governance,prio:moet,omvang:M' 'v1.0.0-rc' @'
**Werkpakket 7.1**, thema 7: Beheer en governance.

Wie beheert de MCP, de tools, wijzigingen? Prototype, pilot of productie? Nu staat de repository op een persoonlijk account en komen vrijwel alle commits van één persoon. Overweeg een organisatie-account, een tweede beheerder, branch protection en `CODEOWNERS`.

**Bevinding(en) uit het route-document (hoofdstuk 1.2):** 9 (beheer en governance niet vastgelegd)

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '7.2' '[7.2] Relatie met de RCE' 'v1.0,thema:governance,prio:moet,omvang:L,besluit' 'v1.0.0-rc' @'
**Werkpakket 7.2**, thema 7: Beheer en governance.

Het project meldt overal “niet geaffilieerd met de RCE”, terwijl de interpretatieregels met de RCE zijn afgestemd en collega’s het gebruiken. Besluit of het een community-project blijft of een door de RCE gedragen product wordt. Dit bepaalt hosting, naam, disclaimer en support.

**Prioriteit:** moet voor 1.0 · **Omvang:** L · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '7.3' '[7.3] Afspraak over bronwijzigingen' 'v1.0,thema:governance,prio:moet,omvang:L' 'v1.0.0-rc' @'
**Werkpakket 7.3**, thema 7: Beheer en governance.

De hermodellering van Afbeeldingen (november 2026) maakte een bestaand pad stil leeg. Maak afspraken met de beheerders van de LDV: aankondiging van modelwijzigingen, een changelog of testomgeving, en een aanspreekpunt. Koppel aan de live-suite (2.1).

**Hangt samen met:** WP 2.1

**Prioriteit:** moet voor 1.0 · **Omvang:** L · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '7.4' '[7.4] Beschikbaarheid en support' 'v1.0,thema:governance,prio:moet,omvang:M' 'v1.0.0-rc' @'
**Werkpakket 7.4**, thema 7: Beheer en governance.

Formuleer een haalbaar doel (bijvoorbeeld “best effort”), onderhoudsvenster, supportkanaal en reactietermijn. Het is een afhankelijkheidsketen: de MCP is niet beschikbaarder dan de LDV-endpoints en Render.

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '7.5' '[7.5] Gebruiksvoorwaarden en beslisinformatie' 'v1.0,thema:governance,prio:moet,omvang:M' 'v1.0.0-rc' @'
**Werkpakket 7.5**, thema 7: Beheer en governance.

Welke resultaten mogen als beslisinformatie dienen? Verplicht vermelden van het formele standpunt; attributie en licenties van bronnen (bijvoorbeeld de Beeldbank, overwegend CC BY-SA); privacy van gelogde vragen.

**Prioriteit:** moet voor 1.0 · **Omvang:** M · **Fase:** RC

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '7.6' '[7.6] Projectbestanden' 'v1.0,thema:governance,prio:moet,omvang:S' 'v0.8.0' @'
**Werkpakket 7.6**, thema 7: Beheer en governance.

`SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, issue- en PR-templates, `CODEOWNERS`.

**Prioriteit:** moet voor 1.0 · **Omvang:** S · **Fase:** 0.8

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

New-Issue '7.7' '[7.7] Backlog en opruiming' 'v1.0,thema:governance,prio:zou,omvang:S' 'v0.7.0' @'
**Werkpakket 7.7**, thema 7: Beheer en governance.

Zet dit overzicht om in GitHub-issues met een milestone “1.0” (nu bestaat er één issue in totaal) en ruim oude branches op.

**Prioriteit:** zou moeten voor 1.0 · **Omvang:** S · **Fase:** 0.7

Bron: `docs/RCE-CHO-MCP-route-naar-v1.0.docx`.
'@

Write-Host "== Thema-issues"
$lines = @()
$lines += "- [ ] #$($numbers['1.1']) 1.1 Publiek contract vastleggen en bevriezen"
$lines += "- [ ] #$($numbers['1.2']) 1.2 Contracttest"
$lines += "- [ ] #$($numbers['1.3']) 1.3 Naamgeving harmoniseren"
$lines += "- [ ] #$($numbers['1.4']) 1.4 Uniforme resultaat- en foutvorm"
$lines += "- [ ] #$($numbers['1.5']) 1.5 Contextgewicht meten en begrenzen"
$lines += "- [ ] #$($numbers['1.6']) 1.6 Eén bron voor het versienummer"
$lines += "- [ ] #$($numbers['1.7']) 1.7 Stabiel versus experimenteel"
New-Issue 'T1' 'Thema 1: Contract en stabiliteit' 'v1.0,epic,thema:contract' 'v1.0.0' ("Overzicht van de werkpakketten van thema 1 (Contract en stabiliteit) op de route naar v1.0.`n`n" + ($lines -join "`n") + "`n`nBron: docs/RCE-CHO-MCP-route-naar-v1.0.docx")

$lines = @()
$lines += "- [ ] #$($numbers['2.1']) 2.1 Live-regressiesuite"
$lines += "- [ ] #$($numbers['2.2']) 2.2 Drift-bewaking van kennisclaims"
$lines += "- [ ] #$($numbers['2.3']) 2.3 Ontologie-actualiteit en consistentie"
$lines += "- [ ] #$($numbers['2.4']) 2.4 Validator verbeteren"
$lines += "- [ ] #$($numbers['2.5']) 2.5 Besluit: valideren afdwingen of adviseren"
$lines += "- [ ] #$($numbers['2.6']) 2.6 describe_resource_uri repareren"
$lines += "- [ ] #$($numbers['2.7']) 2.7 Taalbeleid"
$lines += "- [ ] #$($numbers['2.8']) 2.8 Gemeentegeschiedenis in monumenten_in_gemeente?"
$lines += "- [ ] #$($numbers['2.9']) 2.9 Ideeën uit eerder verbetervoorstel"
New-Issue 'T2' 'Thema 2: Juistheid en kennisborging' 'v1.0,epic,thema:juistheid' 'v1.0.0' ("Overzicht van de werkpakketten van thema 2 (Juistheid en kennisborging) op de route naar v1.0.`n`n" + ($lines -join "`n") + "`n`nBron: docs/RCE-CHO-MCP-route-naar-v1.0.docx")

$lines = @()
$lines += "- [ ] #$($numbers['3.1']) 3.1 Niet-blokkerende tools"
$lines += "- [ ] #$($numbers['3.2']) 3.2 Caching en snelheid"
$lines += "- [ ] #$($numbers['3.3']) 3.3 Time-outs en herstel"
$lines += "- [ ] #$($numbers['3.4']) 3.4 Typecontrole en coverage"
$lines += "- [ ] #$($numbers['3.5']) 3.5 Ontbrekende tests en end-to-end-test"
$lines += "- [ ] #$($numbers['3.6']) 3.6 Afhankelijkheden vastzetten"
$lines += "- [ ] #$($numbers['3.7']) 3.7 Kennis uit Python naar data-bestanden"
New-Issue 'T3' 'Thema 3: Technische robuustheid en performance' 'v1.0,epic,thema:robuustheid' 'v1.0.0' ("Overzicht van de werkpakketten van thema 3 (Technische robuustheid en performance) op de route naar v1.0.`n`n" + ($lines -join "`n") + "`n`nBron: docs/RCE-CHO-MCP-route-naar-v1.0.docx")

$lines = @()
$lines += "- [ ] #$($numbers['4.1']) 4.1 Besluit over publieke toegang"
$lines += "- [ ] #$($numbers['4.2']) 4.2 DNS-rebinding-bescherming weer aan"
$lines += "- [ ] #$($numbers['4.3']) 4.3 Container hardenen"
$lines += "- [ ] #$($numbers['4.4']) 4.4 Observability"
$lines += "- [ ] #$($numbers['4.5']) 4.5 SECURITY.md en meldroute"
$lines += "- [ ] #$($numbers['4.6']) 4.6 Dreigingsmodel in één pagina"
New-Issue 'T4' 'Thema 4: Security en hosting' 'v1.0,epic,thema:security' 'v1.0.0' ("Overzicht van de werkpakketten van thema 4 (Security en hosting) op de route naar v1.0.`n`n" + ($lines -join "`n") + "`n`nBron: docs/RCE-CHO-MCP-route-naar-v1.0.docx")

$lines = @()
$lines += "- [ ] #$($numbers['5.1']) 5.1 Releaseproces"
$lines += "- [ ] #$($numbers['5.2']) 5.2 Publicatie"
$lines += "- [ ] #$($numbers['5.3']) 5.3 CI uitbreiden"
New-Issue 'T5' 'Thema 5: Release, packaging en CI' 'v1.0,epic,thema:release' 'v1.0.0' ("Overzicht van de werkpakketten van thema 5 (Release, packaging en CI) op de route naar v1.0.`n`n" + ($lines -join "`n") + "`n`nBron: docs/RCE-CHO-MCP-route-naar-v1.0.docx")

$lines = @()
$lines += "- [ ] #$($numbers['6.1']) 6.1 Eén bron van waarheid"
$lines += "- [ ] #$($numbers['6.2']) 6.2 Inconsistenties herstellen"
$lines += "- [ ] #$($numbers['6.3']) 6.3 Gebruikersdocumentatie voor 1.0"
$lines += "- [ ] #$($numbers['6.4']) 6.4 Architectuurdocument actualiseren"
$lines += "- [ ] #$($numbers['6.5']) 6.5 Referentie-client"
$lines += "- [ ] #$($numbers['6.6']) 6.6 Beheerhoofdstuk invullen"
New-Issue 'T6' 'Thema 6: Documentatie' 'v1.0,epic,thema:documentatie' 'v1.0.0' ("Overzicht van de werkpakketten van thema 6 (Documentatie) op de route naar v1.0.`n`n" + ($lines -join "`n") + "`n`nBron: docs/RCE-CHO-MCP-route-naar-v1.0.docx")

$lines = @()
$lines += "- [ ] #$($numbers['7.1']) 7.1 Eigenaar, status, bus-factor"
$lines += "- [ ] #$($numbers['7.2']) 7.2 Relatie met de RCE"
$lines += "- [ ] #$($numbers['7.3']) 7.3 Afspraak over bronwijzigingen"
$lines += "- [ ] #$($numbers['7.4']) 7.4 Beschikbaarheid en support"
$lines += "- [ ] #$($numbers['7.5']) 7.5 Gebruiksvoorwaarden en beslisinformatie"
$lines += "- [ ] #$($numbers['7.6']) 7.6 Projectbestanden"
$lines += "- [ ] #$($numbers['7.7']) 7.7 Backlog en opruiming"
New-Issue 'T7' 'Thema 7: Beheer en governance' 'v1.0,epic,thema:governance' 'v1.0.0' ("Overzicht van de werkpakketten van thema 7 (Beheer en governance) op de route naar v1.0.`n`n" + ($lines -join "`n") + "`n`nBron: docs/RCE-CHO-MCP-route-naar-v1.0.docx")

Write-Host "Klaar."