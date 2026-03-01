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
