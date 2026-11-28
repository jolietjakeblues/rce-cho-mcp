# Bijdragen / Contributing

**Nederlands** | [English](#english)

---

## Nederlands

Fijn dat je wilt meewerken. Dit document legt uit hoe je dat doet.

> **Concept.** Opgesteld op basis van de bestaande werkwijze in de repository. Nog in te vullen zijn gemarkeerd met `[IN TE VULLEN]`.

### Beheer

Het project wordt beheerd door Joop Vanderheiden (`jolietjakeblues`) en Ruben Schalk. Voor beveiligingsproblemen zie [SECURITY.md](SECURITY.md); meld die niet in een openbaar issue.

Het project is niet geaffilieerd met de Rijksdienst voor het Cultureel Erfgoed, maar de interpretatieregels voor het CHO-endpoint zijn met de RCE afgestemd (zie `docs/CAPABILITIES.md`, “Vaste interpretatieregels”).

### Een issue aanmaken

Kies bij een nieuw issue het sjabloon dat past:

- **Bug**: de server crasht, een tool geeft een foutmelding, of iets werkt niet zoals beschreven.
- **Onjuist of leeg antwoord**: de MCP geeft een verkeerd antwoord of stil niets terug (bijvoorbeeld een telling die niet klopt, een lege uitkomst of een pad dat niet werkt). Dit is het belangrijkste soort melding: het gaat in dit project vaak om fouten die *geen* foutmelding geven.
- **Verzoek of idee**: een nieuwe tool, een documentatiewens of een verbetering.

Zoek eerst of er al een vergelijkbaar issue bestaat. De route naar versie 1.0 staat als issues met het label `v1.0` en per thema in een overkoepelend issue; zie ook `docs/architecture.md` (“Version 1.0”).

### Lokaal ontwikkelen

Vereisten: Python 3.11 of nieuwer en Git. Zie [docs/INSTALL.md](docs/INSTALL.md) voor de volledige installatie.

```bash
git clone https://github.com/jolietjakeblues/rce-cho-mcp.git
cd rce-cho-mcp
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"
```

Controleer je werk voordat je een pull request opent:

```bash
ruff check .
pytest
```

De tests draaien volledig offline. CI draait dezelfde controles op Python 3.11 t/m 3.14 en moet slagen voordat een pull request wordt samengevoegd.

### Een pull request indienen

1. Maak een branch vanaf een actuele `main`. Werk niet rechtstreeks op `main`.
2. Houd een pull request klein en gericht op één onderwerp.
3. Voeg tests toe of pas ze aan. Een nieuwe tool, parameter of validatorcontrole hoort een test te hebben.
4. Werk de documentatie bij als het gedrag verandert (zie hieronder).
5. Open de pull request en vul het sjabloon in. Koppel het aan een issue.

Commitberichten volgen de bestaande stijl met een voorvoegsel: `add:`, `fix:` of `chore:`, gevolgd door een korte omschrijving (bijvoorbeeld `fix: issue #29`).

### Regels voor dit project

Deze regels komen uit de ontwerpprincipes (`docs/architecture.md`) en gelden voor elke wijziging.

- **Verzin geen classes, properties of paden.** De ontologie (`CEO_RCE.ttl`) is de bron van waarheid. Wat de ontologie niet dekt, controleer je op de live data (`explore_class`, `explore_incoming`).
- **Kennis in `semantics.py` of in een tool-beschrijving moet live geverifieerd zijn.** Zet bij een telling of bewering de datum van controle (zoals in de bestaande tekst: “geverifieerd 2026-11-06”). Gok niet.
- **Een stille fout is erger dan een foutmelding.** Ontdek je een query die niets of iets verkeerds teruggeeft zonder foutmelding, voeg dan een validatorcontrole toe (`validator.py`) of leg het vast in het juiste topic.
- **Alle tools blijven read-only** (`readOnlyHint`). Een tool die iets schrijft hoort hier niet.
- **Houd de server vrij van geheimen.** Alle bronnen zijn publiek; er horen geen sleutels of accounts in de code of de configuratie.
- **Documenteer hardgecodeerde kennis expliciet.** De voorkeur gaat naar Linked Data (resolver, URI) boven een vaste lijst in Python.
- **Het contract kan nog wijzigen tot 1.0**, maar wijzig toolnamen, parameters en foutcodes niet zonder dat in de pull request te benoemen en de releasenotes aan te passen.

### Documentatie bijwerken

Dezelfde feiten staan op meerdere plekken. Controleer bij een wijziging in elk geval:

- `README.md` (Nederlands en Engels) en `docs/CAPABILITIES.md` bij een nieuwe of gewijzigde tool, dataset of topic;
- `docs/architecture.md` bij een nieuwe module;
- `docs/releasenotesv<versie>.md` bij een release;
- de versie in `pyproject.toml` en `config.py` (`USER_AGENT`); die staat nu nog op meerdere plekken (zie issue over één bron voor het versienummer).

### Afhankelijkheden

`mcp` staat bewust op `>=1.30,<2` (Dependabot slaat 2.x over: dat vraagt een migratie van FastMCP). Voeg nieuwe afhankelijkheden alleen toe als het echt nodig is en leg uit waarom.

### Branches, versies en releases

- **`main` is altijd releasebaar.** Werk in een kortlevende branch vanaf een actuele `main` met een korte naam (bijvoorbeeld `fix-validator` of `add-secdocs`). GitHub verwijdert de branch bij het mergen automatisch; ruim lokale restanten op met `git branch -d <naam>`. Laat geen oude branches staan.
- **Versies** volgen semantisch versiebeheer met een pre-releasesuffix: `0.7.0b1` in `pyproject.toml` hoort bij de tag en release `v0.7.0-beta`. Tot 1.0 is een minor-versie (0.x.0) nieuwe functionaliteit of een wijziging van het contract, en een patch-versie (0.x.y) een bugfix.
- **Een release maken** (alleen de beheerders):
  1. Schrijf `docs/releasenotesv<versie>beta.md`, tweetalig.
  2. Werk `CHANGELOG.md` bij.
  3. Zet het versienummer in `pyproject.toml` en `src/rce_cho_mcp/config.py` (`USER_AGENT`) en in de documentatie die het noemt.
  4. Merge de pull request naar `main`; CI moet slagen.
  5. Maak de tag en de GitHub-release als pre-release op `main`, met de releasenotes als tekst: `gh release create v0.x.y-beta --target main --prerelease --title "rce-cho-mcp v0.x.y-beta" --notes-file docs/releasenotesv0.x.ybeta.md`.
- **Elke versie met releasenotes krijgt een tag en een release.** Een bestaande tag of release wijzig je niet achteraf (niet hernoemen, niet verplaatsen); maak bij een fout een nieuwe patch-versie.

### Licentie

Door bij te dragen ga je ermee akkoord dat je bijdrage onder de [EUPL-1.2](LICENSE) wordt gepubliceerd, zoals de rest van het project.

### Vragen

Heb je een vraag over het gebruik of een idee dat nog geen issue verdient? Open dan een issue met het sjabloon “Verzoek of idee”. Voor contact buiten GitHub: **[IN TE VULLEN: algemeen contactadres of kanaal]**. Beveiligingsmeldingen gaan naar thesauri@cultureelerfgoed.nl.

---

## English

Thank you for wanting to contribute. This document explains how.

> **Draft.** Drafted from the existing way of working in the repository. Items still to be completed are marked `[TO BE FILLED IN]`.

### Maintainers

The project is maintained by Joop Vanderheiden (`jolietjakeblues`) and Ruben Schalk. For security problems see [SECURITY.md](SECURITY.md); do not report those in a public issue.

The project is not affiliated with the Rijksdienst voor het Cultureel Erfgoed, but the interpretation rules for the CHO endpoint have been aligned with the RCE (see `docs/CAPABILITIES.md`, “Vaste interpretatieregels” (fixed interpretation rules)).

### Creating an issue

When creating a new issue, choose the template that fits:

- **Bug**: the server crashes, a tool returns an error message, or something does not work as described.
- **Onjuist of leeg antwoord** (incorrect or empty answer): the MCP gives a wrong answer or silently returns nothing (for example a count that is wrong, an empty result or a path that does not work). This is the most important kind of report: in this project it is often about failures that give *no* error message.
- **Verzoek of idee** (request or idea): a new tool, a documentation wish or an improvement.

First check whether a similar issue already exists. The route to version 1.0 is tracked as issues with the label `v1.0` and per theme in an umbrella issue; see also `docs/architecture.md` (“Version 1.0”).

### Developing locally

Requirements: Python 3.11 or newer and Git. See [docs/INSTALL.md](docs/INSTALL.md) for the full installation.

```bash
git clone https://github.com/jolietjakeblues/rce-cho-mcp.git
cd rce-cho-mcp
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"
```

Check your work before opening a pull request:

```bash
ruff check .
pytest
```

The tests run entirely offline. CI runs the same checks on Python 3.11 through 3.14 and must pass before a pull request is merged.

### Submitting a pull request

1. Create a branch from an up-to-date `main`. Do not work directly on `main`.
2. Keep a pull request small and focused on a single topic.
3. Add or adjust tests. A new tool, parameter or validator check should have a test.
4. Update the documentation if behaviour changes (see below).
5. Open the pull request and fill in the template. Link it to an issue.

Commit messages follow the existing style with a prefix: `add:`, `fix:` or `chore:`, followed by a short description (for example `fix: issue #29`).

### Rules for this project

These rules come from the design principles (`docs/architecture.md`) and apply to every change.

- **Do not invent classes, properties or paths.** The ontology (`CEO_RCE.ttl`) is the source of truth. What the ontology does not cover, you check against the live data (`explore_class`, `explore_incoming`).
- **Knowledge in `semantics.py` or in a tool description must be verified live.** For a count or claim, state the date of verification (as in the existing text: “geverifieerd 2026-11-06”, i.e. verified 2026-11-06). Do not guess.
- **A silent failure is worse than an error message.** If you discover a query that returns nothing or something wrong without an error message, add a validator check (`validator.py`) or record it in the right topic.
- **All tools remain read-only** (`readOnlyHint`). A tool that writes something does not belong here.
- **Keep the server free of secrets.** All sources are public; no keys or accounts belong in the code or the configuration.
- **Document hard-coded knowledge explicitly.** Linked Data (resolver, URI) is preferred over a fixed list in Python.
- **The contract may still change until 1.0**, but do not change tool names, parameters and error codes without stating that in the pull request and adjusting the release notes.

### Updating the documentation

The same facts appear in several places. When making a change, check at least:

- `README.md` (Dutch and English) and `docs/CAPABILITIES.md` for a new or changed tool, dataset or topic;
- `docs/architecture.md` for a new module;
- `docs/releasenotesv<versie>.md` for a release (`<versie>` is the version number);
- the version in `pyproject.toml` and `config.py` (`USER_AGENT`); it currently still appears in several places (see the issue about a single source for the version number).

### Dependencies

`mcp` is deliberately pinned to `>=1.30,<2` (Dependabot skips 2.x: that requires a FastMCP migration). Only add new dependencies when truly necessary and explain why.

### Branches, versions and releases

- **`main` is always releasable.** Work in a short-lived branch from an up-to-date `main` with a short name (for example `fix-validator` or `add-secdocs`). GitHub deletes the branch automatically on merge; clean up local leftovers with `git branch -d <name>`. Do not leave old branches around.
- **Versions** follow semantic versioning with a pre-release suffix: `0.7.0b1` in `pyproject.toml` belongs to the tag and release `v0.7.0-beta`. Until 1.0 a minor version (0.x.0) means new functionality or a change to the contract, and a patch version (0.x.y) a bug fix.
- **Making a release** (maintainers only):
  1. Write `docs/releasenotesv<version>beta.md`, bilingual.
  2. Update `CHANGELOG.md`.
  3. Set the version number in `pyproject.toml` and `src/rce_cho_mcp/config.py` (`USER_AGENT`) and in the documentation that mentions it.
  4. Merge the pull request into `main`; CI must pass.
  5. Create the tag and the GitHub release as a pre-release on `main`, with the release notes as text: `gh release create v0.x.y-beta --target main --prerelease --title "rce-cho-mcp v0.x.y-beta" --notes-file docs/releasenotesv0.x.ybeta.md`.
- **Every version with release notes gets a tag and a release.** You do not change an existing tag or release afterwards (no renaming, no moving); for a mistake, make a new patch version.

### License

By contributing you agree that your contribution is published under the [EUPL-1.2](LICENSE), like the rest of the project.

### Questions

Do you have a question about usage or an idea that does not yet merit an issue? Then open an issue with the “Verzoek of idee” (request or idea) template. For contact outside GitHub: **[TO BE FILLED IN: general contact address or channel]**. Security reports go to thesauri@cultureelerfgoed.nl.
