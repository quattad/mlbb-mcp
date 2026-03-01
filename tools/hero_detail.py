import re

from models.hero import CounterInfo, HeroDetail, Skill


def strip_html_tags(text: str) -> str:
    """Remove HTML tags from skill descriptions."""
    return re.sub(r"<[^>]+>", "", text)


def parse_hero_detail_response(raw: dict) -> HeroDetail:
    """Transform raw GMS API hero detail response into a clean HeroDetail model.

    Precondition: raw["data"]["records"] must be non-empty. The caller (server.py)
    is responsible for checking this before calling this function.
    """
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
        # Use hero_data["difficulty"] as canonical source; abilityshow[3] is a fallback only
        "difficulty": int(hero_data.get("difficulty", ability[3] if len(ability) > 3 else "0")),
    }

    # Skills
    skills = []
    for skill_group in hero_data.get("heroskilllist", []):
        for s in skill_group.get("skilllist", []):
            skills.append(
                Skill(
                    name=s.get("skillname", ""),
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
