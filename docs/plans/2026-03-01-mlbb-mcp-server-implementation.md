# MLBB MCP Server Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a Python MCP server that exposes MLBB hero data (list + detail) as tools for LLM clients.

**Architecture:** Package-based Python project using the official MCP Python SDK's FastMCP. An async API client wraps Moonton's GMS API. Pydantic models define clean response shapes. Tools transform raw API responses into LLM-friendly output.

**Tech Stack:** Python 3.11+, `mcp[cli]` (FastMCP), `httpx`, `pydantic`, `python-dotenv`, `pytest`, `pytest-asyncio`

---

### Task 1: Project Scaffolding

**Files:**
- Create: `pyproject.toml`
- Create: `.env.example`
- Create: `__init__.py`
- Create: `api/__init__.py`
- Create: `models/__init__.py`
- Create: `tools/__init__.py`
- Create: `tests/__init__.py`

**Step 1: Create `pyproject.toml`**

```toml
[project]
name = "mlbb-mcp"
version = "0.1.0"
description = "MLBB MCP Server - Mobile Legends hero data for LLM clients"
requires-python = ">=3.11"
dependencies = [
    "mcp[cli]>=1.2.0",
    "httpx>=0.27.0",
    "pydantic>=2.0.0",
    "python-dotenv>=1.0.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "pytest-asyncio>=0.24.0",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

**Step 2: Create `.env.example`**

```
MLBB_API_TOKEN=your_token_here
```

**Step 3: Create package `__init__.py` files**

Create empty `__init__.py` in: root, `api/`, `models/`, `tools/`, `tests/`.

**Step 4: Install dependencies**

Run: `pip install -e ".[dev]"`

**Step 5: Commit**

```bash
git init
git add pyproject.toml .env.example __init__.py api/__init__.py models/__init__.py tools/__init__.py tests/__init__.py
git commit -m "chore: scaffold mlbb-mcp project structure"
```

---

### Task 2: Pydantic Models

**Files:**
- Create: `models/hero.py`
- Create: `tests/test_models.py`

**Step 1: Write the test**

```python
# tests/test_models.py
from models.hero import HeroSummary, HeroDetail, Skill, CounterInfo


def test_hero_summary_from_dict():
    data = {
        "hero_id": 128,
        "name": "Kalea",
        "roles": ["Support", "Fighter"],
        "lanes": ["Roam"],
        "icon_url": "https://example.com/icon.png",
    }
    hero = HeroSummary(**data)
    assert hero.hero_id == 128
    assert hero.name == "Kalea"
    assert hero.roles == ["Support", "Fighter"]
    assert hero.lanes == ["Roam"]


def test_skill_from_dict():
    data = {
        "name": "Wavebreaker",
        "description": "Kalea slams her fist into the ground.",
        "cooldown": "CD: 4",
        "tags": ["AOE"],
    }
    skill = Skill(**data)
    assert skill.name == "Wavebreaker"
    assert skill.tags == ["AOE"]


def test_hero_detail_from_dict():
    data = {
        "hero_id": 128,
        "name": "Kalea",
        "roles": ["Support", "Fighter"],
        "lanes": ["Roam"],
        "specialities": ["Control", "Regen"],
        "story": "With her serpent tail...",
        "stats": {"durability": 60, "offense": 20, "ability_effects": 90, "difficulty": 50},
        "skills": [
            {
                "name": "Wavebreaker",
                "description": "Kalea slams her fist.",
                "cooldown": "CD: 4",
                "tags": ["AOE"],
            }
        ],
        "counters": {
            "strong_against": {"description": "Counters immobile heroes.", "hero_ids": [18, 61]},
            "weak_against": {"description": "Cannot grab immune heroes.", "hero_ids": [48, 19]},
            "works_well_with": {"description": "Works with burst heroes.", "hero_ids": [15, 42, 13]},
        },
    }
    hero = HeroDetail(**data)
    assert hero.hero_id == 128
    assert len(hero.skills) == 1
    assert hero.counters["strong_against"].hero_ids == [18, 61]
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_models.py -v`
Expected: FAIL — `ModuleNotFoundError: No module named 'models.hero'`

**Step 3: Implement models**

```python
# models/hero.py
from pydantic import BaseModel


class HeroSummary(BaseModel):
    hero_id: int
    name: str
    roles: list[str]
    lanes: list[str]
    icon_url: str


class Skill(BaseModel):
    name: str
    description: str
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
    stats: dict[str, int]
    skills: list[Skill]
    counters: dict[str, CounterInfo]
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_models.py -v`
Expected: PASS (3 tests)

**Step 5: Commit**

```bash
git add models/hero.py tests/test_models.py
git commit -m "feat: add Pydantic models for hero data"
```

---

### Task 3: API Client

**Files:**
- Create: `api/client.py`
- Create: `tests/test_api_client.py`

**Step 1: Write the test**

The API client makes real HTTP calls, so we mock `httpx`. The test verifies the client sends the correct request body and headers.

```python
# tests/test_api_client.py
import pytest
from unittest.mock import AsyncMock, patch, MagicMock
from api.client import GmsApiClient


@pytest.fixture
def client():
    return GmsApiClient(token="test-token", lang="en")


@pytest.mark.asyncio
async def test_get_hero_list_sends_correct_request(client):
    mock_response = MagicMock()
    mock_response.json.return_value = {"code": 0, "message": "OK", "data": {"records": [], "total": 0}}
    mock_response.raise_for_status = MagicMock()

    with patch.object(client._http, "post", new_callable=AsyncMock, return_value=mock_response) as mock_post:
        result = await client.get_hero_list(page_size=10, page_index=1)

        mock_post.assert_called_once()
        call_kwargs = mock_post.call_args
        body = call_kwargs.kwargs["json"]
        assert body["pageSize"] == 10
        assert body["pageIndex"] == 1
        assert "hero.data.name" in body["fields"]
        assert result == {"code": 0, "message": "OK", "data": {"records": [], "total": 0}}


@pytest.mark.asyncio
async def test_get_hero_list_with_role_filter(client):
    mock_response = MagicMock()
    mock_response.json.return_value = {"code": 0, "message": "OK", "data": {"records": [], "total": 0}}
    mock_response.raise_for_status = MagicMock()

    with patch.object(client._http, "post", new_callable=AsyncMock, return_value=mock_response) as mock_post:
        await client.get_hero_list(role_filter=[2, 3])

        body = mock_post.call_args.kwargs["json"]
        role_filter = next(f for f in body["filters"] if f["field"] == "<hero.data.sortid>")
        assert role_filter["value"] == [2, 3]


@pytest.mark.asyncio
async def test_get_hero_detail_sends_correct_request(client):
    mock_response = MagicMock()
    mock_response.json.return_value = {"code": 0, "message": "OK", "data": {"records": [{}], "total": 1}}
    mock_response.raise_for_status = MagicMock()

    with patch.object(client._http, "post", new_callable=AsyncMock, return_value=mock_response) as mock_post:
        result = await client.get_hero_detail(hero_id=128)

        body = mock_post.call_args.kwargs["json"]
        hero_filter = next(f for f in body["filters"] if f["field"] == "hero_id")
        assert hero_filter["value"] == 128


@pytest.mark.asyncio
async def test_client_sends_auth_header(client):
    mock_response = MagicMock()
    mock_response.json.return_value = {"code": 0, "message": "OK", "data": {"records": [], "total": 0}}
    mock_response.raise_for_status = MagicMock()

    with patch.object(client._http, "post", new_callable=AsyncMock, return_value=mock_response):
        await client.get_hero_list()

    assert client._http.headers["authorization"] == "test-token"
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_api_client.py -v`
Expected: FAIL — `ModuleNotFoundError`

**Step 3: Implement the API client**

```python
# api/client.py
import httpx

BASE_URL = "https://api.gms.moontontech.com/api/gms/source/2669606"
HERO_SOURCE_ID = "2756564"


class GmsApiClient:
    def __init__(self, token: str, lang: str = "en"):
        self._http = httpx.AsyncClient(
            base_url=BASE_URL,
            headers={
                "authorization": token,
                "content-type": "application/json;charset=UTF-8",
                "origin": "https://www.mobilelegends.com",
                "referer": "https://www.mobilelegends.com/",
                "x-actid": "2669607",
                "x-appid": "2669606",
                "x-lang": lang,
            },
        )

    async def get_hero_list(
        self,
        page_size: int = 21,
        page_index: int = 1,
        role_filter: list[int] | None = None,
        lane_filter: list[int] | None = None,
    ) -> dict:
        filters = []
        if role_filter:
            filters.append({"field": "<hero.data.sortid>", "operator": "hasAnyOf", "value": role_filter})
        if lane_filter:
            filters.append({"field": "<hero.data.roadsort>", "operator": "hasAnyOf", "value": lane_filter})

        body = {
            "pageSize": page_size,
            "pageIndex": page_index,
            "filters": filters,
            "sorts": [{"data": {"field": "hero_id", "order": "desc"}, "type": "sequence"}],
            "fields": [
                "id", "hero_id",
                "hero.data.name", "hero.data.smallmap",
                "hero.data.sortid", "hero.data.roadsort",
            ],
            "object": [],
        }

        response = await self._http.post(f"/{HERO_SOURCE_ID}", json=body)
        response.raise_for_status()
        return response.json()

    async def get_hero_detail(self, hero_id: int) -> dict:
        body = {
            "pageSize": 20,
            "pageIndex": 1,
            "filters": [{"field": "hero_id", "operator": "eq", "value": hero_id}],
            "sorts": [],
            "object": [],
        }

        response = await self._http.post(f"/{HERO_SOURCE_ID}", json=body)
        response.raise_for_status()
        return response.json()

    async def close(self):
        await self._http.aclose()
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_api_client.py -v`
Expected: PASS (4 tests)

**Step 5: Commit**

```bash
git add api/client.py tests/test_api_client.py
git commit -m "feat: add GMS API client with hero list and detail endpoints"
```

---

### Task 4: Data Transformation — Hero List

**Files:**
- Create: `tools/hero_list.py`
- Create: `tests/test_hero_list_tool.py`

**Step 1: Write the test**

Use a realistic fixture based on the actual API response structure from `docs/official_api/get_hero_list.md`.

```python
# tests/test_hero_list_tool.py
import pytest
from tools.hero_list import parse_hero_list_response


def _make_raw_record(hero_id, name, sortid_titles, roadsort_titles, icon_url):
    """Build a raw API record matching the GMS response structure."""
    sortid = []
    for title in sortid_titles:
        sortid.append({"data": {"sort_title": title}})

    roadsort = []
    for title in roadsort_titles:
        roadsort.append({"data": {"road_sort_title": title}})
    roadsort.append("")  # API always appends empty string

    return {
        "data": {
            "hero": {
                "data": {
                    "name": name,
                    "smallmap": icon_url,
                    "sortid": sortid,
                    "roadsort": roadsort,
                }
            },
            "hero_id": hero_id,
        }
    }


def test_parse_hero_list_single_hero():
    raw = {
        "code": 0,
        "message": "OK",
        "data": {
            "records": [
                _make_raw_record(128, "Kalea", ["support", "fighter"], ["Roam"], "https://example.com/icon.png"),
            ],
            "total": 1,
        },
    }
    result = parse_hero_list_response(raw)
    assert len(result) == 1
    hero = result[0]
    assert hero.hero_id == 128
    assert hero.name == "Kalea"
    assert hero.roles == ["support", "fighter"]
    assert hero.lanes == ["Roam"]
    assert hero.icon_url == "https://example.com/icon.png"


def test_parse_hero_list_filters_empty_lanes():
    raw = {
        "code": 0,
        "message": "OK",
        "data": {
            "records": [
                _make_raw_record(1, "Miya", ["marksman"], ["Gold"], "https://example.com/miya.png"),
            ],
            "total": 1,
        },
    }
    result = parse_hero_list_response(raw)
    # The empty string at end of roadsort should be filtered out
    assert result[0].lanes == ["Gold"]


def test_parse_hero_list_empty_records():
    raw = {"code": 0, "message": "OK", "data": {"records": [], "total": 0}}
    result = parse_hero_list_response(raw)
    assert result == []
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_hero_list_tool.py -v`
Expected: FAIL — `ModuleNotFoundError`

**Step 3: Implement the parser**

```python
# tools/hero_list.py
from models.hero import HeroSummary


def parse_hero_list_response(raw: dict) -> list[HeroSummary]:
    """Transform raw GMS API hero list response into clean HeroSummary models."""
    records = raw.get("data", {}).get("records", [])
    heroes = []
    for record in records:
        hero_data = record["data"]["hero"]["data"]
        hero_id = record["data"]["hero_id"]

        roles = [s["data"]["sort_title"] for s in hero_data.get("sortid", []) if isinstance(s, dict)]
        lanes = [r["data"]["road_sort_title"] for r in hero_data.get("roadsort", []) if isinstance(r, dict)]

        heroes.append(
            HeroSummary(
                hero_id=hero_id,
                name=hero_data["name"],
                roles=roles,
                lanes=lanes,
                icon_url=hero_data.get("smallmap", ""),
            )
        )
    return heroes
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_hero_list_tool.py -v`
Expected: PASS (3 tests)

**Step 5: Commit**

```bash
git add tools/hero_list.py tests/test_hero_list_tool.py
git commit -m "feat: add hero list response parser"
```

---

### Task 5: Data Transformation — Hero Detail

**Files:**
- Create: `tools/hero_detail.py`
- Create: `tests/test_hero_detail_tool.py`

**Step 1: Write the test**

Use a realistic fixture based on the actual API response from `docs/official_api/get_hero_detail.md`.

```python
# tests/test_hero_detail_tool.py
import pytest
from tools.hero_detail import parse_hero_detail_response, strip_html_tags


def test_strip_html_tags():
    html = 'Deals 200<font color="fba51f"> (+100% Total Physical Attack)</font> <font color="fb1f1f">Physical Damage</font>.'
    result = strip_html_tags(html)
    assert result == "Deals 200 (+100% Total Physical Attack) Physical Damage."
    assert "<font" not in result
    assert "</font>" not in result


def test_strip_html_tags_no_tags():
    assert strip_html_tags("Plain text") == "Plain text"


def _make_raw_detail():
    """Build a raw API response matching the GMS hero detail structure."""
    return {
        "code": 0,
        "message": "OK",
        "data": {
            "records": [
                {
                    "data": {
                        "hero_id": 128,
                        "hero": {
                            "data": {
                                "name": "Kalea",
                                "abilityshow": ["60", "20", "90", "50"],
                                "difficulty": "50",
                                "sortid": [
                                    {"data": {"sort_title": "support"}},
                                    {"data": {"sort_title": "fighter"}},
                                ],
                                "roadsort": [
                                    {"data": {"road_sort_title": "Roam"}},
                                    "",
                                ],
                                "speciality": ["Control", "Regen"],
                                "story": "With her serpent tail...",
                                "heroskilllist": [
                                    {
                                        "skilllist": [
                                            {
                                                "skillname": "Wavebreaker",
                                                "skilldesc": 'Deals 200<font color="fba51f"> (+100%)</font> damage.',
                                                "skillcd&cost": "CD: 4",
                                                "skilltag": [{"tagname": "AOE"}],
                                            },
                                            {
                                                "skillname": "Tidal Strike",
                                                "skilldesc": "Charges forward.",
                                                "skillcd&cost": "CD: 13",
                                                "skilltag": [{"tagname": "Mobility"}, {"tagname": "CC"}],
                                            },
                                        ]
                                    }
                                ],
                            },
                        },
                        "relation": {
                            "strong": {
                                "desc": "Counters immobile heroes.",
                                "target_hero_id": [18, 61],
                            },
                            "weak": {
                                "desc": "Cannot grab immune heroes.",
                                "target_hero_id": [48, 19],
                            },
                            "assist": {
                                "desc": "Works with burst heroes.",
                                "target_hero_id": [15, 42, 13],
                            },
                        },
                    }
                }
            ],
            "total": 1,
        },
    }


def test_parse_hero_detail_basic_fields():
    raw = _make_raw_detail()
    result = parse_hero_detail_response(raw)
    assert result.hero_id == 128
    assert result.name == "Kalea"
    assert result.roles == ["support", "fighter"]
    assert result.lanes == ["Roam"]
    assert result.specialities == ["Control", "Regen"]
    assert result.story == "With her serpent tail..."


def test_parse_hero_detail_stats():
    raw = _make_raw_detail()
    result = parse_hero_detail_response(raw)
    assert result.stats["durability"] == 60
    assert result.stats["offense"] == 20
    assert result.stats["ability_effects"] == 90
    assert result.stats["difficulty"] == 50


def test_parse_hero_detail_skills():
    raw = _make_raw_detail()
    result = parse_hero_detail_response(raw)
    assert len(result.skills) == 2
    assert result.skills[0].name == "Wavebreaker"
    assert "<font" not in result.skills[0].description
    assert result.skills[0].cooldown == "CD: 4"
    assert result.skills[0].tags == ["AOE"]
    assert result.skills[1].tags == ["Mobility", "CC"]


def test_parse_hero_detail_counters():
    raw = _make_raw_detail()
    result = parse_hero_detail_response(raw)
    assert result.counters["strong_against"].hero_ids == [18, 61]
    assert result.counters["weak_against"].hero_ids == [48, 19]
    assert result.counters["works_well_with"].hero_ids == [15, 42, 13]
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_hero_detail_tool.py -v`
Expected: FAIL — `ModuleNotFoundError`

**Step 3: Implement the parser**

```python
# tools/hero_detail.py
import re

from models.hero import CounterInfo, HeroDetail, Skill


def strip_html_tags(text: str) -> str:
    """Remove HTML tags from skill descriptions."""
    return re.sub(r"<[^>]+>", "", text)


def parse_hero_detail_response(raw: dict) -> HeroDetail:
    """Transform raw GMS API hero detail response into a clean HeroDetail model."""
    record = raw["data"]["records"][0]["data"]
    hero_data = record["hero"]["data"]
    hero_id = record["hero_id"]

    # Roles and lanes
    roles = [s["data"]["sort_title"] for s in hero_data.get("sortid", []) if isinstance(s, dict)]
    lanes = [r["data"]["road_sort_title"] for r in hero_data.get("roadsort", []) if isinstance(r, dict)]

    # Stats from abilityshow: [durability, offense, ability_effects, difficulty]
    ability = hero_data.get("abilityshow", ["0", "0", "0", "0"])
    stats = {
        "durability": int(ability[0]),
        "offense": int(ability[1]),
        "ability_effects": int(ability[2]),
        "difficulty": int(hero_data.get("difficulty", ability[3] if len(ability) > 3 else "0")),
    }

    # Skills
    skills = []
    for skill_group in hero_data.get("heroskilllist", []):
        for s in skill_group.get("skilllist", []):
            skills.append(
                Skill(
                    name=s["skillname"],
                    description=strip_html_tags(s.get("skilldesc", "")),
                    cooldown=s.get("skillcd&cost", ""),
                    tags=[t["tagname"] for t in s.get("skilltag", [])],
                )
            )

    # Counters
    relation = record.get("relation", {})
    counters = {}
    mapping = {"strong": "strong_against", "weak": "weak_against", "assist": "works_well_with"}
    for api_key, model_key in mapping.items():
        rel = relation.get(api_key, {})
        counters[model_key] = CounterInfo(
            description=rel.get("desc", ""),
            hero_ids=rel.get("target_hero_id", []),
        )

    return HeroDetail(
        hero_id=hero_id,
        name=hero_data["name"],
        roles=roles,
        lanes=lanes,
        specialities=hero_data.get("speciality", []),
        story=hero_data.get("story", ""),
        stats=stats,
        skills=skills,
        counters=counters,
    )
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_hero_detail_tool.py -v`
Expected: PASS (5 tests)

**Step 5: Commit**

```bash
git add tools/hero_detail.py tests/test_hero_detail_tool.py
git commit -m "feat: add hero detail response parser with HTML stripping"
```

---

### Task 6: MCP Server with Tools

**Files:**
- Create: `server.py`
- Create: `tests/test_server.py`

**Step 1: Write the test**

Test that the server registers both tools and they return the expected shapes when called.

```python
# tests/test_server.py
import pytest
from unittest.mock import AsyncMock, patch, MagicMock


@pytest.mark.asyncio
async def test_server_has_tools():
    """Verify the MCP server registers the expected tools."""
    from server import mcp
    tools = await mcp.list_tools()
    tool_names = [t.name for t in tools]
    assert "get_hero_list" in tool_names
    assert "get_hero_detail" in tool_names


@pytest.mark.asyncio
async def test_get_hero_list_tool_returns_heroes():
    """Test the get_hero_list tool end-to-end with a mocked API client."""
    fake_response = {
        "code": 0,
        "message": "OK",
        "data": {
            "records": [
                {
                    "data": {
                        "hero": {
                            "data": {
                                "name": "Miya",
                                "smallmap": "https://example.com/miya.png",
                                "sortid": [{"data": {"sort_title": "marksman"}}],
                                "roadsort": [{"data": {"road_sort_title": "Gold"}}, ""],
                            }
                        },
                        "hero_id": 1,
                    }
                }
            ],
            "total": 1,
        },
    }

    with patch("server.api_client") as mock_client:
        mock_client.get_hero_list = AsyncMock(return_value=fake_response)
        from server import mcp
        result = await mcp.call_tool("get_hero_list", {"page": 1})
        # Result from FastMCP is a list of content objects
        assert len(result) > 0
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_server.py -v`
Expected: FAIL — `ModuleNotFoundError`

**Step 3: Implement the server**

```python
# server.py
import os
import json

from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

from api.client import GmsApiClient
from tools.hero_list import parse_hero_list_response
from tools.hero_detail import parse_hero_detail_response

load_dotenv()

ROLE_MAP = {"tank": 1, "fighter": 2, "assassin": 3, "mage": 4, "marksman": 5, "support": 6}
LANE_MAP = {"exp": 1, "jungle": 2, "roam": 3, "mid": 4, "gold": 5}

mcp = FastMCP("mlbb")

token = os.environ.get("MLBB_API_TOKEN", "")
api_client = GmsApiClient(token=token)


@mcp.tool()
async def get_hero_list(
    role: str | None = None,
    lane: str | None = None,
    page: int = 1,
    page_size: int = 21,
) -> str:
    """List MLBB heroes with optional filtering by role and lane.

    Args:
        role: Filter by role (tank, fighter, assassin, mage, marksman, support)
        lane: Filter by lane (exp, jungle, roam, mid, gold)
        page: Page number (default 1)
        page_size: Results per page (default 21)
    """
    role_filter = [ROLE_MAP[role.lower()]] if role and role.lower() in ROLE_MAP else None
    lane_filter = [LANE_MAP[lane.lower()]] if lane and lane.lower() in LANE_MAP else None

    raw = await api_client.get_hero_list(
        page_size=page_size,
        page_index=page,
        role_filter=role_filter,
        lane_filter=lane_filter,
    )
    heroes = parse_hero_list_response(raw)
    return json.dumps([h.model_dump() for h in heroes], indent=2)


@mcp.tool()
async def get_hero_detail(hero_id: int) -> str:
    """Get detailed information about a specific MLBB hero.

    Args:
        hero_id: The hero's numeric ID (use get_hero_list to find IDs)
    """
    raw = await api_client.get_hero_detail(hero_id=hero_id)
    hero = parse_hero_detail_response(raw)
    return json.dumps(hero.model_dump(), indent=2)


if __name__ == "__main__":
    mcp.run()
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_server.py -v`
Expected: PASS (2 tests)

**Step 5: Commit**

```bash
git add server.py tests/test_server.py
git commit -m "feat: add MCP server with get_hero_list and get_hero_detail tools"
```

---

### Task 7: Integration Test and Manual Verification

**Files:**
- Modify: `tests/test_server.py` (add integration marker)

**Step 1: Run full test suite**

Run: `pytest tests/ -v`
Expected: All tests pass (14 total across 4 test files)

**Step 2: Manual smoke test with MCP dev tools**

Run: `mcp dev server.py`

This opens the MCP Inspector in the browser. Test:
1. Call `get_hero_list` with no args — should return a JSON list of heroes
2. Call `get_hero_list` with `role: "support"` — should return only support heroes
3. Call `get_hero_detail` with `hero_id: 128` — should return Kalea's full detail

Note: Requires `MLBB_API_TOKEN` to be set in `.env`.

**Step 3: Commit any fixes**

```bash
git add -A
git commit -m "test: verify full integration and fix any issues"
```

---

### Task 8: Error Handling

**Files:**
- Modify: `server.py`
- Modify: `api/client.py`
- Create: `tests/test_error_handling.py`

**Step 1: Write the test**

```python
# tests/test_error_handling.py
import pytest
from unittest.mock import AsyncMock, patch, MagicMock
import httpx


@pytest.mark.asyncio
async def test_get_hero_detail_not_found():
    """Test that a missing hero returns a clear error message."""
    fake_response = {"code": 0, "message": "OK", "data": {"records": [], "total": 0}}

    with patch("server.api_client") as mock_client:
        mock_client.get_hero_detail = AsyncMock(return_value=fake_response)
        from server import mcp
        result = await mcp.call_tool("get_hero_detail", {"hero_id": 99999})
        result_text = result[0].text if hasattr(result[0], "text") else str(result[0])
        assert "not found" in result_text.lower() or "error" in result_text.lower()


@pytest.mark.asyncio
async def test_get_hero_list_api_error():
    """Test that API errors return descriptive messages."""
    with patch("server.api_client") as mock_client:
        mock_client.get_hero_list = AsyncMock(side_effect=httpx.HTTPStatusError(
            "Server Error", request=MagicMock(), response=MagicMock(status_code=500)
        ))
        from server import mcp
        result = await mcp.call_tool("get_hero_list", {})
        result_text = result[0].text if hasattr(result[0], "text") else str(result[0])
        assert "error" in result_text.lower()
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_error_handling.py -v`
Expected: FAIL — tools crash instead of returning error messages

**Step 3: Add error handling to server tools**

Update `server.py` — wrap each tool body in try/except:

```python
# In get_hero_list, wrap the body:
@mcp.tool()
async def get_hero_list(...) -> str:
    ...
    try:
        raw = await api_client.get_hero_list(...)
        heroes = parse_hero_list_response(raw)
        return json.dumps([h.model_dump() for h in heroes], indent=2)
    except Exception as e:
        return json.dumps({"error": f"Failed to fetch hero list: {e}"})


# In get_hero_detail, add empty-records check:
@mcp.tool()
async def get_hero_detail(hero_id: int) -> str:
    ...
    try:
        raw = await api_client.get_hero_detail(hero_id=hero_id)
        records = raw.get("data", {}).get("records", [])
        if not records:
            return json.dumps({"error": f"Hero with ID {hero_id} not found"})
        hero = parse_hero_detail_response(raw)
        return json.dumps(hero.model_dump(), indent=2)
    except Exception as e:
        return json.dumps({"error": f"Failed to fetch hero detail: {e}"})
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_error_handling.py -v`
Expected: PASS (2 tests)

**Step 5: Commit**

```bash
git add server.py tests/test_error_handling.py
git commit -m "feat: add error handling to MCP tools"
```

---

### Task 9: Final Cleanup

**Step 1: Run full test suite**

Run: `pytest tests/ -v`
Expected: All tests pass (16 total)

**Step 2: Create `.gitignore`**

```
# .gitignore
__pycache__/
*.pyc
.env
*.egg-info/
dist/
build/
.pytest_cache/
```

**Step 3: Final commit**

```bash
git add .gitignore
git commit -m "chore: add .gitignore"
```
