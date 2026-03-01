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
