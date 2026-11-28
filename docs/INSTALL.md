# INSTALL.md

# Installation

## Requirements

* Python 3.11 or newer (CI runs on 3.11, 3.12, 3.13 and 3.14)
* Git
* Internet access to the public RCE Linked Data endpoints (no account or API key is needed)

## Clone the repository

```bash
git clone https://github.com/jolietjakeblues/rce-cho-mcp.git
cd rce-cho-mcp
```

## Create a virtual environment

### Windows

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### Linux and macOS

```bash
python -m venv .venv
source .venv/bin/activate
```

## Install the package

```bash
pip install -e .
```

This installs the MCP server in editable mode. For development (tests and linting) install the extra dependencies:

```bash
pip install -e ".[dev]"
```

## Verify the installation

Start the MCP server:

```bash
python -m rce_cho_mcp.server
```

If the installation succeeded, the server starts and waits for MCP connections over stdio.

Stop the server with:

```text
Ctrl+C
```

The package also installs the command `rce-cho-mcp`, which does the same.

## Connect a client

* Claude Desktop: see [CLAUDE_DESKTOP.md](CLAUDE_DESKTOP.md)
* LM Studio: see [LM_STUDIO.md](LM_STUDIO.md)
* Other MCP clients (Claude Code, Cursor, ...): add a server that runs `python -m rce_cho_mcp.server` (stdio) in the project directory, or point a remote-capable client at a hosted instance (see below).

## Run over HTTP (hosted use)

The same server can run as a web service over Streamable HTTP instead of stdio:

```bash
PORT=8000 python -m rce_cho_mcp.http_server
```

`PORT` is required; `HOST` defaults to `0.0.0.0`. The server runs stateless and answers with JSON. The repository contains a `Dockerfile` (Python 3.12, listens on port 8000) and a `render.yaml` for a Render deployment:

```bash
docker build -t rce-cho-mcp .
docker run --rm -e PORT=8000 -p 8000:8000 rce-cho-mcp
```

The MCP endpoint is then `http://localhost:8000/mcp`. A hosted instance is described in [CLAUDE_DESKTOP.md](CLAUDE_DESKTOP.md#remote-deployment).

Note that the HTTP variant has no authentication or rate limiting and has DNS-rebinding protection switched off, because it is meant to run behind a reverse proxy (see the comment in `http_server.py`). Do not expose it directly to the internet without a proxy in front of it.

## Configuration

All settings are optional environment variables; the defaults point to the public RCE endpoints.

| Variable | Default / meaning |
|---|---|
| `SPARQL_ENDPOINT` | CHO "Speedy" endpoint (first choice for CHO queries) |
| `SPARQL_FALLBACK_ENDPOINT` | CHO "Virtuoso" service, used after a gateway error or when Speedy is unreachable |
| `CHO_DATASET_ENDPOINT`, `CHO_SERVICE_ENDPOINT` | The two CHO endpoints that the two variables above default to |
| `RCE_CHO_GRAPH` | Default graph `https://linkeddata.cultureelerfgoed.nl/graph/instanties-rce` |
| `MASS_SPARQL_ENDPOINT` | RCE MASS (maritime heritage) |
| `AFBEELDINGEN_SPARQL_ENDPOINT` | RCE Afbeeldingen (image library) |
| `BIBLIOTHEEK_SPARQL_ENDPOINT` | RCE Bibliotheek (library catalogue) |
| `GEMEENTEGESCHIEDENIS_SPARQL_ENDPOINT` | RCE Gemeentegeschiedenis (municipal history) |
| `GEMEENTEGESCHIEDENIS_SERVICE_ENDPOINT` | Virtuoso service of Gemeentegeschiedenis (fallback, and first choice for `geof:` functions) |
| `KKG_SPARQL_ENDPOINT` | Kadaster Knowledge Graph (spatial join) |
| `TERMENNETWERK_ENDPOINT` | NDE Network of Terms (GraphQL) |
| `HOST`, `PORT` | Only for `http_server.py` |

## Run the tests

```bash
pytest
ruff check .
```

The test suite runs entirely offline.

## Compile all source files

Optional but useful during development:

```bash
python -m compileall src/rce_cho_mcp
```

## Development workflow

Typical development cycle:

```bash
git pull
pip install -e ".[dev]"
ruff check .
pytest
python -m rce_cho_mcp.server
```

A running local server does not reload code automatically: restart it (or disconnect and reconnect it in the client) after editing the source.

## Current status

The project is currently in beta stage (v0.7.0-beta).

The API, tool names and capabilities may still change between releases. The route to version 1.0 (criteria and work packages) is described in [architecture.md](architecture.md).
