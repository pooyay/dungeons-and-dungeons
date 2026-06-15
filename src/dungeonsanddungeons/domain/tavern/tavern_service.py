from ..profile.profile import Profile
from ..profile.hero_data import HeroData, MercenaryData
from ..profile.quests import QuestData
from ..items.items_data import ItemData
from ...factory.mercenary_generator import generate_random_mercenary


class TavernService:
    MAX_PARTY_SIZE = 4

    def __init__(self, profile: Profile):
        self.profile = profile
        self._next_hero_id = 1
        self._next_mercenary_id = 1
        self._mercenaries: dict[int, MercenaryData] = {}

    """ HEROES AND PARTY SERVICES """
    def list_available_mercenaries(self) -> list[MercenaryData]:
        return list(self._mercenaries.values())

    def get_owned_heroes(self) -> list[HeroData]:
        return list(self.profile.heroes.values())

    def get_party_members(self) -> list[HeroData]:
        return self.profile.get_party_members()

    def dismiss_hero(self, hero_id: int) -> None:
        self.profile.party.discard(hero_id)
        self.profile.heroes.pop(hero_id, None)

    def set_party(self, hero_ids: list[int]) -> None:
        if len(hero_ids) > self.MAX_PARTY_SIZE:
            raise ValueError(
                f"Party size cannot exceed {self.MAX_PARTY_SIZE}"
            )

        for hero_id in hero_ids:
            if hero_id not in self.profile.heroes:
                raise ValueError(
                    f"Hero {hero_id} not owned."
                )

        self.profile.party = set(hero_ids)

    """ QUEST SERVICES """
    def get_available_quests(self) -> list[QuestData]:
        return self.profile.quest_board

    """ INVENTORY SERVICES """
    def show_inventory(self) -> list[ItemData]:
        items = self.profile.inventory.all_items()
        return items

    def get_gold(self) -> int:
        return self.profile.gold

    def add_gold(self, amount: int) -> None:
        if amount < 0:
            raise ValueError("amount must be >= 0")
        self.profile.gold += amount

    def spend_gold(self, amount: int) -> None:
        if amount < 0:
            raise ValueError("amount must be >= 0")
        if self.profile.gold < amount:
            raise ValueError("not enough gold")
        self.profile.gold -= amount

    def recruit_free_hero(self):
        for _ in range(5):
            random_mercenary = generate_random_mercenary()
            hero = HeroData(
                hero_id=self._next_hero_id,
                name=random_mercenary["name"],
                hero_class=random_mercenary["hero_class"],
                level=random_mercenary["level"],
            )

            self._next_hero_id += 1

            self.profile.acquire_hero(hero)

    """ PROFILE SERVICES """
    def show_stats(self) -> dict:
        return self.profile.stats()

    """ MERCENARY SERVICES """
    def refresh_mercenaries(self):
        self._mercenaries.clear()
        for _ in range(3):
            random_mercenary = generate_random_mercenary()
            mercenary = MercenaryData(
                mercenary_id=self._next_mercenary_id,
                name=random_mercenary["name"],
                hero_class=random_mercenary["hero_class"],
                level=random_mercenary["level"],
                cost=random_mercenary["cost"],
            )
            self._mercenaries[mercenary.mercenary_id] = mercenary

    def get_mercenaries(self) -> list:
        return list(
            self._mercenaries.values()
        )

    def recruit_mercenary(self, mercenary_id):
        try:
            mercenary = self._mercenaries[mercenary_id]
        except KeyError:
            return
        # mercenary = self._mercenaries[mercenary_id]
        if self.profile.gold < mercenary.cost:
            raise ValueError("Not enough gold.")
        self.profile.gold -= mercenary.cost
        hero = HeroData(
            hero_id=self._next_hero_id,
            name=mercenary.name,
            hero_class=mercenary.hero_class,
            level=mercenary.level,
        )
        self._next_hero_id += 1

        self.profile.acquire_hero(hero)

        # Remove mercenary from mercenary list
        del self._mercenaries[mercenary_id]

    def recruitment_rules(self, cost: int) -> bool:
        return self.profile.gold >= cost

    # def create_mercenary(self, name: str, hero_class: str, level: int, cost: int) -> MercenaryData:
    #     mercenary = MercenaryData(
    #         mercenary_id=self._next_mercenary_id,
    #         name=name,
    #         hero_class=hero_class,
    #         level=level,
    #         cost=cost,
    #     )
    #
    #     self._mercenaries[mercenary.mercenary_id] = mercenary
    #     self._next_mercenary_id += 1
    #
    #     return mercenary
    #
    # def recruit_mercenary(self, mercenary_id: int) -> HeroData:
    #     mercenary = self._mercenaries.pop(mercenary_id)
    #
    #     hero = HeroData(
    #         hero_id=self._next_hero_id,
    #         name=mercenary.name,
    #         hero_class=mercenary.hero_class,
    #         level=mercenary.level,
    #     )
    #
    #     self._next_hero_id += 1
    #
    #     self.profile.acquire_hero(hero)
    #
    #     return hero
