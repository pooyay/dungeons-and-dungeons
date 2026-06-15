from dataclasses import dataclass, field

from ..items.items_data import ItemData


@dataclass(frozen=True)
class EnemyBlueprint:
    enemy_type: str
    level: int


@dataclass
class RoomBlueprint:
    room_id: int
    difficulty: int
    enemies: list[EnemyBlueprint] = field(default_factory=list)


@dataclass
class AdventureBlueprint:
    difficulty: int
    party_strength: int
    rooms: list[RoomBlueprint] = field(default_factory=list)


@dataclass
class Reward:
    gold: int
    items: list[ItemData] = field(default_factory=list)
