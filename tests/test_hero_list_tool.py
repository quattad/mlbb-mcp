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

    sortid.append("")  # API also appends empty string to sortid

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
