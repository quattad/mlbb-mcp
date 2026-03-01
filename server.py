import os
import json
import logging

from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP  # internal path; public surface does not expose FastMCP directly

from api.client import GmsApiClient
from tools.hero_list import parse_hero_list_response
from tools.hero_detail import parse_hero_detail_response

logger = logging.getLogger(__name__)

load_dotenv()

ROLE_MAP = {"tank": 1, "fighter": 2, "assassin": 3, "mage": 4, "marksman": 5, "support": 6}
LANE_MAP = {"exp": 1, "jungle": 2, "roam": 3, "mid": 4, "gold": 5}

mcp = FastMCP("mlbb")

token = os.environ.get("MLBB_API_TOKEN", "")
api_client = GmsApiClient(token=token)
# api_client is intentionally held for the process lifetime (no explicit close needed for a stdio MCP server)


@mcp.tool()
async def get_hero_list(
    role: str | None = None,
    lane: str | None = None,
    page: int = 1,
    page_size: int = 21,
) -> str:
    """List MLBB heroes with optional filtering by role and lane.

    Args:
        role: Filter by role (tank, fighter, assassin, mage, marksman, support)
        lane: Filter by lane (exp, jungle, roam, mid, gold)
        page: Page number (default 1)
        page_size: Results per page (default 21)
    """
    try:
        warnings = []
        role_filter = None
        if role:
            if role.lower() in ROLE_MAP:
                role_filter = [ROLE_MAP[role.lower()]]
            else:
                warnings.append(f"Unknown role '{role}'. Valid roles: {', '.join(ROLE_MAP)}")

        lane_filter = None
        if lane:
            if lane.lower() in LANE_MAP:
                lane_filter = [LANE_MAP[lane.lower()]]
            else:
                warnings.append(f"Unknown lane '{lane}'. Valid lanes: {', '.join(LANE_MAP)}")

        raw = await api_client.get_hero_list(
            page_size=page_size,
            page_index=page,
            role_filter=role_filter,
            lane_filter=lane_filter,
        )
        heroes = parse_hero_list_response(raw)
        result = [h.model_dump() for h in heroes]
        if warnings:
            return json.dumps({"heroes": result, "warnings": warnings}, indent=2)
        return json.dumps(result, indent=2)
    except Exception as e:
        logger.exception("Error in get_hero_list")
        return json.dumps({"error": f"Failed to fetch hero list: {e}"})


@mcp.tool()
async def get_hero_detail(hero_id: int) -> str:
    """Get detailed information about a specific MLBB hero.

    Args:
        hero_id: The hero's numeric ID (use get_hero_list to find IDs)
    """
    try:
        raw = await api_client.get_hero_detail(hero_id=hero_id)
        if not raw.get("data", {}).get("records"):
            return json.dumps({"error": f"Hero with ID {hero_id} not found"})
        hero = parse_hero_detail_response(raw)
        return json.dumps(hero.model_dump(), indent=2)
    except Exception as e:
        logger.exception("Error in get_hero_detail")
        return json.dumps({"error": f"Failed to fetch hero detail: {e}"})


if __name__ == "__main__":
    mcp.run()
