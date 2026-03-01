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
