from pydantic import BaseModel


class HeroSummary(BaseModel):
    hero_id: int
    name: str
    roles: list[str]
    lanes: list[str]
    icon_url: str


class Skill(BaseModel):
    name: str
    description: str
    cooldown: str
    tags: list[str]


class CounterInfo(BaseModel):
    description: str
    hero_ids: list[int]


class HeroDetail(BaseModel):
    hero_id: int
    name: str
    roles: list[str]
    lanes: list[str]
    specialities: list[str]
    story: str
    stats: dict[str, int]
    skills: list[Skill]
    counters: dict[str, CounterInfo]
