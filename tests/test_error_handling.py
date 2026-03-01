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
        content_items = result[0] if isinstance(result, tuple) else result
        item = content_items[0]
        result_text = item.text if hasattr(item, "text") else str(item)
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
        content_items = result[0] if isinstance(result, tuple) else result
        item = content_items[0]
        result_text = item.text if hasattr(item, "text") else str(item)
        assert "error" in result_text.lower()
