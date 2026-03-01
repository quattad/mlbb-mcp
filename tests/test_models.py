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
    assert hero.icon_url == "https://example.com/icon.png"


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
    assert skill.description == "Kalea slams her fist into the ground."
    assert skill.cooldown == "CD: 4"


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
    assert hero.roles == ["Support", "Fighter"]
    assert hero.stats == {"durability": 60, "offense": 20, "ability_effects": 90, "difficulty": 50}
    assert hero.story == "With her serpent tail..."
