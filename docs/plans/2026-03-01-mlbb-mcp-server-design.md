# MLBB MCP Server Design

## Overview

A Python MCP (Model Context Protocol) server that exposes Mobile Legends: Bang Bang hero data as tools for LLM clients (Claude Desktop, Claude Code, etc.). The server wraps Moonton's official GMS API and returns clean, LLM-friendly data.

## Scope

**In scope (v1):**
- `get_hero_list` tool — list/filter heroes by role and lane
- `get_hero_detail` tool — detailed hero info (skills, stats, counters, lore)

**Out of scope (future):**
- Skill combos (`get_skill_combos`)
- Other game data (items, equipment, meta, etc.)

## Project Structure

```
mlbb_mcp/                       # project root (current directory)
├── __init__.py
├── server.py                   # FastMCP server setup + tool registration
├── tools/
│   ├── __init__.py
│   ├── hero_list.py            # get_hero_list tool
│   └── hero_detail.py          # get_hero_detail tool
├── models/
│   ├── __init__.py
│   └── hero.py                 # Pydantic models for clean responses
├── api/
│   ├── __init__.py
│   └── client.py               # GMS API HTTP client
├── pyproject.toml
├── .env.example
└── docs/
    └── official_api/           # existing API documentation
```

## Dependencies

- `mcp[cli]` — Official MCP Python SDK with FastMCP
- `httpx` — Async HTTP client
- `pydantic` — Data validation and response models
- `python-dotenv` — Environment variable loading

## API Client (`api/client.py`)

Wraps the Moonton GMS API at `https://api.gms.moontontech.com/api/gms/source/2669606/`.

### Configuration

- **Auth token:** Loaded from `MLBB_API_TOKEN` environment variable (static token)
- **Language:** Configurable, defaults to `"en"`
- **Source ID:** `2756564` for hero list and hero detail

### Interface

```python
class GmsApiClient:
    def __init__(self, token: str, lang: str = "en"): ...

    async def get_hero_list(
        self,
        page_size: int = 21,
        page_index: int = 1,
        role_filter: list[int] | None = None,
        lane_filter: list[int] | None = None,
    ) -> dict: ...

    async def get_hero_detail(self, hero_id: int) -> dict: ...
```

### Shared Headers

All requests include: `authorization`, `content-type`, `origin`, `referer`, `x-actid` (2669607), `x-appid` (2669606), `x-lang`.

### Role and Lane Mappings

**Roles:** 1=tank, 2=fighter, 3=assassin, 4=mage, 5=marksman, 6=support

**Lanes:** 1=exp, 2=jungle, 3=roam, 4=mid, 5=gold

## MCP Tools

### `get_hero_list`

List MLBB heroes with optional filtering.

**Parameters:**
| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| role | string | no | - | Filter: tank, fighter, assassin, mage, marksman, support |
| lane | string | no | - | Filter: exp, jungle, roam, mid, gold |
| page | int | no | 1 | Page number |
| page_size | int | no | 21 | Results per page |

**Returns:** List of `HeroSummary` objects.

### `get_hero_detail`

Get detailed information about a specific hero.

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| hero_id | int | yes | The hero's numeric ID |

**Returns:** A `HeroDetail` object.

## Data Models (`models/hero.py`)

```python
class HeroSummary(BaseModel):
    hero_id: int
    name: str
    roles: list[str]
    lanes: list[str]
    icon_url: str

class Skill(BaseModel):
    name: str
    description: str        # HTML tags stripped
    cooldown: str
    tags: list[str]

class CounterInfo(BaseModel):
    description: str
    hero_ids: list[int]

class HeroDetail(BaseModel):
    hero_id: int
    name: str
    roles: list[str]
    lanes: list[str]
    specialities: list[str]
    story: str
    stats: dict[str, int]           # durability, offense, ability_effects, difficulty
    skills: list[Skill]
    counters: dict[str, CounterInfo] # strong_against, weak_against, works_well_with
```

## Server Setup (`server.py`)

- Creates a `FastMCP` server instance named `"mlbb"`
- Loads `MLBB_API_TOKEN` from environment
- Registers tools from `tools/` modules
- Uses stdio transport

### Running

```bash
python -m mlbb_mcp.server
# or
mcp run mlbb_mcp/server.py
```

### Claude Desktop Configuration

```json
{
  "mcpServers": {
    "mlbb": {
      "command": "python",
      "args": ["-m", "mlbb_mcp.server"],
      "env": { "MLBB_API_TOKEN": "..." }
    }
  }
}
```

## Error Handling

- API errors return clear error messages to the LLM rather than crashing
- Missing/invalid `MLBB_API_TOKEN` raises a startup error
- Network timeouts handled gracefully with descriptive messages

## Data Transformation

The tools layer transforms raw GMS API responses:
- Strip HTML tags from skill descriptions (e.g., `<font color="...">` wrappers)
- Map numeric role/lane IDs to human-readable strings
- Flatten deeply nested response structures
- Omit internal metadata fields (`_id`, `configId`, `createdAt`, etc.)
