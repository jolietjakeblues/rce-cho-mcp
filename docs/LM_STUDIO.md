# LM Studio-configuratie / LM Studio configuration

**Nederlands** | [English](#english)

---

## Nederlands

De RCE CHO MCP-server kan rechtstreeks met LM Studio worden verbonden via het Model Context Protocol (MCP).

Hierdoor kunnen lokale modellen de Nederlandse Linked Data-omgeving voor cultureel erfgoed van de RCE bevragen, zonder dat het model vooraf de CEO-ontologie, thesauri of graphstructuur hoeft te kennen.

### Vereisten

* LM Studio 0.3 of nieuwer
* Python 3.11 of nieuwer
* Een lokale installatie van `rce-cho-mcp`

### Installeer de MCP-server

Kloon de repository:

```bash
git clone https://github.com/jolietjakeblues/rce-cho-mcp.git
cd rce-cho-mcp
```

Maak een virtuele omgeving:

#### Windows

```powershell
python -m venv .venv
.venv\Scripts\activate
```

#### Linux en macOS

```bash
python -m venv .venv
source .venv/bin/activate
```

Installeer het pakket:

```bash
pip install -e .
```

Controleer de installatie:

```bash
python -m rce_cho_mcp.server
```

Als de server zonder fouten start, stop je hem met:

```text
Ctrl+C
```

### Voeg de MCP-server toe aan LM Studio

Open:

```text
Developer → MCP Servers
```

Voeg een nieuwe server toe.

#### Voorbeeld voor Windows

```json
{
  "name": "rce-cho",
  "command": "C:\\AI\\rce-cho-mcp\\.venv\\Scripts\\python.exe",
  "args": [
    "-m",
    "rce_cho_mcp.server"
  ],
  "cwd": "C:\\AI\\rce-cho-mcp"
}
```

#### Voorbeeld voor Linux

```json
{
  "name": "rce-cho",
  "command": "/home/user/rce-cho-mcp/.venv/bin/python",
  "args": [
    "-m",
    "rce_cho_mcp.server"
  ],
  "cwd": "/home/user/rce-cho-mcp"
}
```

#### Voorbeeld voor macOS

```json
{
  "name": "rce-cho",
  "command": "/Users/user/rce-cho-mcp/.venv/bin/python",
  "args": [
    "-m",
    "rce_cho_mcp.server"
  ],
  "cwd": "/Users/user/rce-cho-mcp"
}
```

### Controleer de verbinding

Probeer na het verbinden van de MCP-server:

```text
Hoeveel ontologieklassen zijn beschikbaar?
```

of:

```text
Los het conceptlabel "Utrecht" op.
```

of:

```text
Welke archeologische rijksmonumenten liggen in de gemeente Houten?
```

LM Studio zou de beschikbare MCP-tools automatisch moeten ontdekken en aanroepen.

### Wat deze MCP toevoegt

De RCE CHO MCP biedt mogelijkheden die lokale modellen meestal niet hebben:

* Kennis van de CEO-ontologie
* SKOS-conceptresolutie
* OWMS-resolutie van gemeenten en provincies
* Kennis van named graphs
* Datasetsemantiek (17 topics)
* SPARQL-validatie
* Het uitvoeren van query's op de publieke RCE-endpoints: CHO, en de aparte datasets MASS (maritiem erfgoed), Afbeeldingen (Beeldbank), Bibliotheek en Gemeentegeschiedenis
* Gemeentelijsten, oppervlakteberekening en een spatial join met het Kadaster

Dit beperkt hallucinaties bij het bevragen van Nederlandse Linked Data over cultureel erfgoed.

### Huidig transport

Standaard gebruikt de MCP-server lokaal `stdio`-transport: LM Studio start hem als lokaal proces op de machine van de gebruiker, met de bovenstaande configuratie.

### Remote HTTP-implementatie

De server ondersteunt ook Streamable HTTP-transport via `python -m rce_cho_mcp.http_server`, zodat hij remote gehost kan worden in plaats van lokaal te draaien — zie `render.yaml` voor een kant-en-klare uitrol op Render. Configureer LM Studio in dat geval met de URL van de server (voor de gehoste instantie: `https://rce-cho-mcp.onrender.com/mcp`) in plaats van een lokale `command`/`cwd`; raadpleeg de documentatie van LM Studio voor de exacte syntaxis voor remote servers. Zie [INSTALL.md](INSTALL.md) voor het zelf draaien en voor de configuratievariabelen.

---

## English

The RCE CHO MCP server can be connected directly to LM Studio using the Model Context Protocol (MCP).

This allows local models to query the Dutch RCE Cultural Heritage Linked Data environment without requiring the model to know the CEO ontology, thesauri or graph structure beforehand.

### Requirements

* LM Studio 0.3 or newer
* Python 3.11 or newer
* A local installation of `rce-cho-mcp`

### Install the MCP server

Clone the repository:

```bash
git clone https://github.com/jolietjakeblues/rce-cho-mcp.git
cd rce-cho-mcp
```

Create a virtual environment:

#### Windows

```powershell
python -m venv .venv
.venv\Scripts\activate
```

#### Linux and macOS

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the package:

```bash
pip install -e .
```

Verify the installation:

```bash
python -m rce_cho_mcp.server
```

If the server starts without errors, stop it with:

```text
Ctrl+C
```

### Add the MCP server to LM Studio

Open:

```text
Developer → MCP Servers
```

Add a new server.

#### Windows example

```json
{
  "name": "rce-cho",
  "command": "C:\\AI\\rce-cho-mcp\\.venv\\Scripts\\python.exe",
  "args": [
    "-m",
    "rce_cho_mcp.server"
  ],
  "cwd": "C:\\AI\\rce-cho-mcp"
}
```

#### Linux example

```json
{
  "name": "rce-cho",
  "command": "/home/user/rce-cho-mcp/.venv/bin/python",
  "args": [
    "-m",
    "rce_cho_mcp.server"
  ],
  "cwd": "/home/user/rce-cho-mcp"
}
```

#### macOS example

```json
{
  "name": "rce-cho",
  "command": "/Users/user/rce-cho-mcp/.venv/bin/python",
  "args": [
    "-m",
    "rce_cho_mcp.server"
  ],
  "cwd": "/Users/user/rce-cho-mcp"
}
```

### Verify the connection

After connecting the MCP server, try:

```text
How many ontology classes are available?
```

or:

```text
Resolve the concept label "Utrecht".
```

or:

```text
Which archaeological rijksmonuments are located in the municipality of Houten?
```

LM Studio should automatically discover and invoke the available MCP tools.

### What this MCP adds

The RCE CHO MCP provides capabilities that local models usually do not possess:

* CEO ontology knowledge
* SKOS concept resolution
* OWMS municipality and province resolution
* Named graph knowledge
* Dataset semantics (17 topics)
* SPARQL validation
* Query execution against the public RCE endpoints: CHO, and the separate datasets MASS (maritime heritage), Afbeeldingen (images), Bibliotheek (library) and Gemeentegeschiedenis (municipal history)
* Municipality lists, area calculation and a spatial join with the Kadaster

This reduces hallucinations when querying Dutch cultural heritage linked data.

### Current transport

By default, the MCP server uses local `stdio` transport: LM Studio starts it as a local process on the user's machine, using the configuration above.

### Remote HTTP deployment

The server also supports Streamable HTTP transport via `python -m rce_cho_mcp.http_server`, so it can be hosted remotely instead of run locally — see `render.yaml` for a ready-to-use Render deployment. In that case, configure LM Studio with the server's URL (for the hosted instance: `https://rce-cho-mcp.onrender.com/mcp`) instead of a local `command`/`cwd`; consult LM Studio's documentation for the exact remote-server configuration syntax. See [INSTALL.md](INSTALL.md) for running it yourself and for the configuration variables.
