from dataclasses import dataclass
from enum import Enum

from .effects import StatusEffect
from .abilities import Ability


class Team(Enum):
    HERO = "hero"
    ENEMY = "enemy"


@dataclass
class Combatant:
    id: int
    name: str
    max_hp: int
    hp: int
    attack: int
    initiative: int
    team: Team
    abilities: list[str]
    effects: list["StatusEffect"]
    alive: bool = True

