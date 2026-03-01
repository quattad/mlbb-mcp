import json
import pytest
from unittest.mock import AsyncMock, patch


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
                                "sortid": [{"data": {"sort_title": "marksman"}}, ""],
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
        assert len(result) > 0
        # Verify the content is valid JSON with hero data
        content_items = result[0] if isinstance(result, tuple) else result
        item = content_items[0]
        content_text = item.text if hasattr(item, "text") else str(item)
        heroes = json.loads(content_text)
        assert isinstance(heroes, list)
        assert len(heroes) == 1
        assert heroes[0]["hero_id"] == 1
        assert heroes[0]["name"] == "Miya"


@pytest.mark.asyncio
async def test_get_hero_detail_tool_returns_hero():
    """Test the get_hero_detail tool end-to-end with a mocked API client."""
    fake_response = {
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
                                "sortid": [{"data": {"sort_title": "support"}}, ""],
                                "roadsort": [{"data": {"road_sort_title": "Roam"}}, ""],
                                "speciality": ["Control", "Regen"],
                                "story": "With her serpent tail...",
                                "heroskilllist": [],
                            },
                        },
                        "relation": {
                            "strong": {"desc": "", "target_hero_id": []},
                            "weak": {"desc": "", "target_hero_id": []},
                            "assist": {"desc": "", "target_hero_id": []},
                        },
                    }
                }
            ],
            "total": 1,
        },
    }

    with patch("server.api_client") as mock_client:
        mock_client.get_hero_detail = AsyncMock(return_value=fake_response)
        from server import mcp
        result = await mcp.call_tool("get_hero_detail", {"hero_id": 128})
        assert len(result) > 0
        content_items = result[0] if isinstance(result, tuple) else result
        item = content_items[0]
        content_text = item.text if hasattr(item, "text") else str(item)
        hero = json.loads(content_text)
        assert hero["hero_id"] == 128
        assert hero["name"] == "Kalea"
        assert hero["specialities"] == ["Control", "Regen"]
