# Claude Desktop-configuratie / Claude Desktop configuration

**Nederlands** | [English](#english)

---

## Nederlands

De RCE CHO MCP-server kan met Claude Desktop worden verbonden via het Model Context Protocol (MCP).

### Zoek het configuratiebestand van Claude Desktop

#### Windows

```text
%APPDATA%\Claude\claude_desktop_config.json
```

#### macOS

```text
~/Library/Application Support/Claude/claude_desktop_config.json
```

### Voorbeeldconfiguratie

Pas de paden aan op je lokale installatie.

```json
{
  "mcpServers": {
    "rce-cho": {
      "command": "C:\\AI\\rce-cho-mcp\\.venv\\Scripts\\python.exe",
      "args": [
        "-m",
        "rce_cho_mcp.server"
      ],
      "cwd": "C:\\AI\\rce-cho-mcp"
    }
  }
}
```

### Alternatieve configuratie

Als het pakket globaal is geïnstalleerd:

```json
{
  "mcpServers": {
    "rce-cho": {
      "command": "rce-cho-mcp"
    }
  }
}
```

### Controleer de verbinding

Herstart Claude Desktop.

Open een nieuw gesprek en vraag:

```text
Welke ontologieklassen zijn beschikbaar?
```

of:

```text
Los het conceptlabel "Utrecht" op.
```

Als de MCP-server goed is verbonden, ontdekt en gebruikt Claude de beschikbare tools automatisch (32 tools in v0.7.0-beta). De tool `ping` is de snelste controle: vraag Claude hem aan te roepen, en hij antwoordt "RCE CHO MCP werkt.".

Let op: een client kan de toollijst bewaren die hij zag toen de connector werd toegevoegd. Verbreek na een upgrade naar een versie met nieuwe tools (bijvoorbeeld `query_sparql_gemeentegeschiedenis` in 0.7.0) de verbinding met de server en maak die opnieuw, of start een nieuw gesprek, om ze zichtbaar te maken. `query_sparql` stuurt ook query's op de graphs van de andere datasets naar het juiste endpoint, zodat die datasets bereikbaar blijven.

### Probleemoplossing

#### Module niet gevonden

Controleer of de virtuele omgeving actief is en of het pakket is geïnstalleerd met:

```bash
pip install -e .
```

#### Server stopt direct

Draai hem handmatig vanuit de projectmap:

```bash
python -m rce_cho_mcp.server
```

#### Claude toont geen MCP-tools

* Herstart Claude Desktop.
* Controleer de JSON-syntaxis.
* Controleer de bestandspaden.
* Controleer de logs van Claude op opstartfouten.

### Remote-implementatie

De bovenstaande configuratie draait een lokale MCP-server via stdio -- handig voor
ontwikkeling, of om lokale wijzigingen in de broncode direct op te pakken (een draaiende
lokale server laadt code **niet** automatisch opnieuw; herstart hem, of
verbreek de verbinding met de server in Claude Desktop en maak die opnieuw, na het bewerken van de
broncode).

Er is ook een gehoste versie van deze server uitgerold op Render op
`https://rce-cho-mcp.onrender.com`, die MCP spreekt via Streamable HTTP
(zie `render.yaml`, `Dockerfile` en `http_server.py`). Verbind een client
ermee door hem toe te voegen als remote MCP-connector die naar die URL wijst --
in Claude via Settings > Connectors, in plaats van dit JSON-bestand te bewerken
(het JSON-bestand hierboven is alleen voor lokaal gedraaide, commandogebaseerde servers).
Het tegelijk gebruiken van de lokale `rce-cho`-vermelding hierboven en een remote connector naar
de gehoste URL is normaal en laat je beide vergelijken:
een lokale server weerspiegelt wat er nu op schijf staat, de gehoste weerspiegelt
wat er het laatst op Render is uitgerold.

---

## English

The RCE CHO MCP server can be connected to Claude Desktop using the Model Context Protocol (MCP).

### Locate the Claude Desktop configuration file

#### Windows

```text
%APPDATA%\Claude\claude_desktop_config.json
```

#### macOS

```text
~/Library/Application Support/Claude/claude_desktop_config.json
```

### Example configuration

Adjust the paths to match your local installation.

```json
{
  "mcpServers": {
    "rce-cho": {
      "command": "C:\\AI\\rce-cho-mcp\\.venv\\Scripts\\python.exe",
      "args": [
        "-m",
        "rce_cho_mcp.server"
      ],
      "cwd": "C:\\AI\\rce-cho-mcp"
    }
  }
}
```

### Alternative configuration

If the package was installed globally:

```json
{
  "mcpServers": {
    "rce-cho": {
      "command": "rce-cho-mcp"
    }
  }
}
```

### Verify the connection

Restart Claude Desktop.

Open a new conversation and ask:

```text
What ontology classes are available?
```

or:

```text
Resolve the concept label "Utrecht".
```

If the MCP server is connected correctly, Claude will discover and call the available tools automatically (32 tools in v0.7.0-beta). The tool `ping` is the quickest check: ask Claude to call it, and it answers "RCE CHO MCP werkt.".

Note: a client may keep the tool list it saw when the connector was added. After upgrading to a version with new tools (for example `query_sparql_gemeentegeschiedenis` in 0.7.0), disconnect and reconnect the server, or start a new conversation, to make them visible. `query_sparql` also routes queries on the graphs of the other datasets to the right endpoint, so those datasets stay reachable.

### Troubleshooting

#### Module not found

Verify that the virtual environment is active and that the package was installed using:

```bash
pip install -e .
```

#### Server immediately exits

Run manually from the project directory:

```bash
python -m rce_cho_mcp.server
```

#### Claude does not show MCP tools

* Restart Claude Desktop.
* Verify the JSON syntax.
* Verify the file paths.
* Check the Claude logs for startup errors.

### Remote deployment

The configuration above runs a local MCP server over stdio -- useful for
development, or to pick up local source changes immediately (a running
local server does **not** reload code automatically; restart it, or
disconnect/reconnect the server in Claude Desktop, after editing the
source).

A hosted version of this server is also deployed on Render at
`https://rce-cho-mcp.onrender.com`, speaking MCP over Streamable HTTP
(see `render.yaml`, `Dockerfile` and `http_server.py`). Connect a client
to it by adding it as a remote MCP connector pointing at that URL --
in Claude, via Settings > Connectors rather than editing this JSON file
(the JSON file above is for locally-run, command-based servers only).
Running both the local `rce-cho` entry above and a remote connector to
the hosted URL at the same time is normal and lets you compare the two:
a local server reflects whatever is on disk right now, the hosted one
reflects whatever was last deployed to Render.
