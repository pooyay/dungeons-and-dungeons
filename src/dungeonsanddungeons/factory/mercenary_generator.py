import random

from ..domain.profile.hero_data import MercenaryData
from ..domain.hero.hero_classes import HERO_CLASSES

# @dataclass(frozen=True)
# class MercenaryData:
#     mercenary_id: int
#     name: str
#     hero_class: str
#     level: int


NAMES = [
    "Aldric",
    "Lyra",
    "Thorne",
    "Selene",
    "Brom",
    "Kael",
    "Mira",
    "Darius",
    "Elara",
    "Rowan",
    "Vex",
    "Cedric",
]

# HERO_CLASSES = [
#     "Warrior",
#     "Mage",
#     "Ranger",
#     "Assassin",
#     "Paladin",
#     "Cleric",
#     "Berserker",
#     "Necromancer",
#     "Druid",
#     "Monk",
# ]


def generate_random_mercenary(level=1) -> dict:
    return {
        "name": random.choice(NAMES),
        "hero_class": random.choice(HERO_CLASSES),
        "level": level,
        "cost": level * 20,
    }
    # return MercenaryData(
    #     mercenary_id=mercenary_id,
    #     name=random.choice(NAMES),
    #     hero_class=random.choice(HERO_CLASSES),
    #     level=random.randint(1, 60),
    # )


def generate_random_mercenaries(count: int) -> list[dict]:
    return [
        generate_random_mercenary()
        for _ in range(count)
    ]

