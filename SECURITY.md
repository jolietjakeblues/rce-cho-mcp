# Beveiliging / Security

**Nederlands** | [English](#english)

---

## Nederlands

Dit document beschrijft hoe je een beveiligingsprobleem in `rce-cho-mcp` meldt en wat je van ons mag verwachten.

> **Concept.** Dit bestand is opgesteld op basis van wat er over het project bekend is. Nog in te vullen zijn gemarkeerd met `[IN TE VULLEN]`.

### Een probleem melden

Meld een kwetsbaarheid **niet** via een openbaar GitHub-issue, maar per e-mail:

**thesauri@cultureelerfgoed.nl**

Zet “rce-cho-mcp beveiliging” in het onderwerp. Neem zo mogelijk op:

- de versie (zie `pyproject.toml` of de uitvoer van `pip show rce-cho-mcp`) en hoe je de server draait (lokaal via stdio, of de gehoste variant);
- wat je hebt gedaan, wat je verwachtte en wat er gebeurde;
- een minimale reproductie (een aanroep, query of verzoek);
- wat je denkt dat de impact is.

Je mag in het Nederlands of Engels schrijven.

### Wat je kunt verwachten

- Een bevestiging van ontvangst binnen **[IN TE VULLEN: bijvoorbeeld 5 werkdagen]**.
- Een inhoudelijke reactie en een inschatting binnen **[IN TE VULLEN: bijvoorbeeld 15 werkdagen]**.
- Overleg over het moment van publicatie. We vragen je een kwetsbaarheid pas openbaar te maken nadat er een oplossing beschikbaar is, of na onderling afgesproken termijn.
- Op verzoek noemen we je in de releasenotes.

Dit is een project dat door een klein team wordt onderhouden; de termijnen zijn een inspanning en geen garantie (zie `docs/architecture.md`, “Version 1.0”, voor de afspraken over beheer die nog worden vastgelegd).

### Welke versies worden ondersteund

Het project is in beta (0.x). Beveiligingsoplossingen komen in de **nieuwste release**; oudere 0.x-versies krijgen geen aparte patches.

### Wat onder beveiliging valt

Voorbeelden van zaken die we willen horen:

- een manier om via de server iets anders te bereiken dan de bedoelde publieke SPARQL-endpoints (bijvoorbeeld via een geconstrueerde URI of query);
- een manier om de gehoste server (`http_server.py`) te laten vastlopen of onevenredig te belasten met een kleine aanroep;
- onveilige afhandeling van invoer in een tool (escaping in SPARQL, URI’s, GraphQL);
- een kwetsbare of verouderde afhankelijkheid die door de server wordt gebruikt;
- gevoelige gegevens in logs, foutmeldingen of de container.

### Wat er niet onder valt

- **Onjuiste of ontbrekende antwoorden** door een modelleer- of querywaarschuwing die niet aanslaat. Meld dat via het sjabloon “Onjuist of leeg antwoord” in de issue-tracker.
- **Fouten in de brondata** van de RCE of het Kadaster. Die horen bij de beheerders van die data (via de Linked Data Voorziening van de RCE, https://linkeddata.cultureelerfgoed.nl/).
- Gedrag van een AI-client of taalmodel (bijvoorbeeld dat een model de richtlijnen van de server negeert).

### Context: wat de server doet en niet doet

Dit helpt bij het inschatten van de impact:

- Alle tools zijn **read-only** (`readOnlyHint`). De server schrijft niets naar de bronnen.
- Er worden geen geheimen, API-sleutels of accounts gebruikt: alle bronnen zijn publiek en niet-geauthenticeerd.
- De server bewaart geen brondata en geen gebruikersgegevens. Er wordt wel gelogd (endpoint, duur, foutcodes); de querytekst wordt niet expliciet gelogd.
- De gehoste HTTP-variant heeft op dit moment **geen authenticatie en geen rate limiting** en heeft DNS-rebinding-bescherming uitgeschakeld, omdat hij achter een reverse proxy draait (zie het commentaar in `src/rce_cho_mcp/http_server.py`). Verbeteringen hieraan staan op de routekaart naar 1.0.
- Tekst uit de bronnen (labels, omschrijvingen) komt ongecontroleerd bij het taalmodel terug. Prompt-injectie via brondata is daarmee een bekend aandachtspunt.

---

## English

This document describes how to report a security problem in `rce-cho-mcp` and what you can expect from us.

> **Draft.** This file was drafted from what is known about the project. Items still to be completed are marked `[TO BE FILLED IN]`.

### Reporting a problem

Do **not** report a vulnerability through a public GitHub issue, but by e-mail:

**thesauri@cultureelerfgoed.nl**

Put “rce-cho-mcp security” in the subject line. If possible, include:

- the version (see `pyproject.toml` or the output of `pip show rce-cho-mcp`) and how you run the server (locally via stdio, or the hosted variant);
- what you did, what you expected and what happened;
- a minimal reproduction (a call, query or request);
- what you think the impact is.

You may write in Dutch or English.

### What you can expect

- An acknowledgement of receipt within **[TO BE FILLED IN: for example 5 working days]**.
- A substantive response and an assessment within **[TO BE FILLED IN: for example 15 working days]**.
- Consultation on the moment of publication. We ask you to disclose a vulnerability only after a fix is available, or after a mutually agreed period.
- On request, we will credit you in the release notes.

This project is maintained by a small team; the response times are an effort and not a guarantee (see `docs/architecture.md`, “Version 1.0”, for the maintenance arrangements that are still to be set down).

### Supported versions

The project is in beta (0.x). Security fixes land in the **latest release**; older 0.x versions do not receive separate patches.

### What falls under security

Examples of things we want to hear about:

- a way to use the server to reach something other than the intended public SPARQL endpoints (for example via a crafted URI or query);
- a way to make the hosted server (`http_server.py`) hang or put a disproportionate load on it with a small call;
- unsafe handling of input in a tool (escaping in SPARQL, URIs, GraphQL);
- a vulnerable or outdated dependency used by the server;
- sensitive data in logs, error messages or the container.

### What does not fall under it

- **Incorrect or missing answers** caused by a modelling or query warning that does not trigger. Report those via the “Onjuist of leeg antwoord” (incorrect or empty answer) template in the issue tracker.
- **Errors in the source data** of the RCE or the Kadaster. Those belong with the maintainers of that data (via the RCE's Linked Data Voorziening, https://linkeddata.cultureelerfgoed.nl/).
- Behaviour of an AI client or language model (for example a model ignoring the server's guidelines).

### Context: what the server does and does not do

This helps in assessing the impact:

- All tools are **read-only** (`readOnlyHint`). The server writes nothing to the sources.
- No secrets, API keys or accounts are used: all sources are public and unauthenticated.
- The server stores no source data and no user data. It does log (endpoint, duration, error codes); the query text is not explicitly logged.
- The hosted HTTP variant currently has **no authentication and no rate limiting** and has DNS-rebinding protection switched off, because it runs behind a reverse proxy (see the comment in `src/rce_cho_mcp/http_server.py`). Improvements to this are on the roadmap to 1.0.
- Text from the sources (labels, descriptions) reaches the language model unchecked. Prompt injection via source data is therefore a known point of attention.
