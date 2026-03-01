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
        if role_filter is not None:
            filters.append({"field": "<hero.data.sortid>", "operator": "hasAnyOf", "value": role_filter})
        if lane_filter is not None:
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
        # No "fields" key — intentionally fetch all fields for the detail view.
        # The parser in tools/hero_detail.py needs the full nested hero data.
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

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        await self.close()

    async def close(self):
        await self._http.aclose()
