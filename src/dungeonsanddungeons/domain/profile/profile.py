from dataclasses import dataclass, field

from .hero_data import HeroData
from .quests import QuestData
# from .inventory import ItemData
from ..items.items_data import ItemData
from ..items.inventory import Inventory


@dataclass
class Profile:
    gold: int = 100
    wins: int = 0
    losses: int = 0

    heroes: dict[int, HeroData] = field(default_factory=dict)
    party: set[int] = field(default_factory=set)
    # active_quests: dict[int, QuestData] = field(default_factory=dict)
    quest_board: list[QuestData] = field(default_factory=list)
    # inventory: dict[int, ItemData] = field(default_factory=dict)
    inventory: Inventory = field(default_factory=Inventory)

    # inventory: list[int] = field(default_factory=list)   # item ids
    # equipment: dict[int, int] = field(default_factory=dict)
    # example: {hero_id: item_id}

    """ HEROES AND PARTY"""
    def acquire_hero(self, hero: HeroData) -> None:
        self.heroes[hero.hero_id] = hero

    def add_hero_to_party(self, hero_id: int) -> None:
        if hero_id not in self.heroes:
            raise ValueError("Hero not owned")
        self.party.add(hero_id)

    def remove_hero_from_party(self, hero_id: int) -> None:
        self.party.discard(hero_id)

    def get_party_members(self) -> list[HeroData]:
        return [
            self.heroes[hero_id]
            for hero_id in self.party
            if hero_id in self.heroes
        ]

    def get_hero_members(self) -> list[HeroData]:
        return [
            self.heroes[hero_id]
            for hero_id in self.party
            if hero_id in self.heroes
        ]

    def party_strength(self) -> int:
        return sum(h.level ** 2 for h in self.get_party_members())

    """ STATS """

    def record_win(self):
        self.wins += 1

    def record_loss(self):
        self.losses += 1

    @property
    def total_games(self) -> int:
        return self.wins + self.losses

    @property
    def win_rate(self) -> float:
        if self.total_games == 0:
            return 0.0
        return self.wins / self.total_games

    def stats(self) -> dict:
        stats = {
            "gold": self.gold,
            "wins": self.wins,
            "losses": self.losses,
            "heroes": {
                str(hero_id): hero.to_dict()
                for hero_id, hero in self.heroes.items()
            },
            "party": list(self.party),
        }
        return stats

    """ EXPORT/IMPORT """
    def to_dict(self) -> dict:
        return {
            "gold": self.gold,
            "wins": self.wins,
            "losses": self.losses,
            "heroes": {
                str(hero_id): hero.to_dict()
                for hero_id, hero in self.heroes.items()
            },
            "party": list(self.party),
            "inventory": self.inventory.to_dict()
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Profile":
        profile = cls()

        profile.gold = data["gold"]
        profile.wins = data["wins"]
        profile.losses = data["losses"]

        profile.heroes = {
            int(hero_id): HeroData.from_dict(hero_data)
            for hero_id, hero_data in data["heroes"].items()
        }

        profile.party = set(data["party"])
        profile.inventory = Inventory.from_dict(
            data["inventory"]
        )

        return profile
