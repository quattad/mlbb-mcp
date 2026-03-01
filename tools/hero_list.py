from models.hero import HeroSummary


def parse_hero_list_response(raw: dict) -> list[HeroSummary]:
    """Transform raw GMS API hero list response into clean HeroSummary models."""
    records = raw.get("data", {}).get("records", [])
    heroes = []
    for record in records:
        # Direct [] access here; errors propagate up intentionally (error handling added in Task 8)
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
