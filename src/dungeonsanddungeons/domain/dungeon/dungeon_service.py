import random

from .models import EnemyBlueprint, Reward
from ..combat.combatant import Combatant, Team
from ..hero.hero_classes import CLASS_ABILITY
from ..items.items_data import ITEMS


class DungeonService:
    ENEMY_TYPES = {
        "goblin": 0.8,
        "wolf": 0.9,
        "bandit": 1.0,
        # "orc": 1.2,
        # "troll": 1.6,
        "necromancer": 2.0,
    }

    DIFFICULTY_MULTIPLIER = {
        1: 0.8,  # easy
        2: 1.0,  # normal
        3: 1.25,  # hard
        4: 1.6,  # nightmare
    }

    BOSS_CHANCE = {
        1: 0.10,
        2: 0.15,
        3: 0.22,
        4: 0.35,
    }

    MAX_ATTEMPT = 200

    def __init__(self, profile):
        self.profile = profile

    """ CREATING ENCOUNTER"""
    def generate_encounter(self, difficulty: int) -> list[EnemyBlueprint]:

        if difficulty not in self.DIFFICULTY_MULTIPLIER:
            raise ValueError(
                f"Invalid difficulty: {difficulty}"
            )

        if not self.profile.party:
            raise ValueError(
                "Cannot generate encounter for empty party."
            )

        budget = self._encounter_budget(difficulty)
        avg_level = self._average_party_level()

        if random.random() < self.BOSS_CHANCE[difficulty]:
            return self._generate_boss(
                budget,
                avg_level,
                difficulty,
            )

        return self._generate_regular_encounter(
            budget,
            avg_level,
            difficulty,
        )

    def _encounter_budget(self, difficulty: int) -> int:
        strength = self.profile.party_strength()
        multiplier = self.DIFFICULTY_MULTIPLIER[difficulty]
        return max(1, int(strength * multiplier))

    def _average_party_level(self) -> float:
        heroes = [
            self.profile.heroes[hero_id]
            for hero_id in self.profile.party
        ]

        return sum(hero.level for hero in heroes) / len(heroes)

    def _generate_boss(self, budget: int, avg_party_level: float, difficulty: int) -> list[EnemyBlueprint]:
        boss_type = self._pick_enemy_type(difficulty, boss=True)

        boss_level = self._enemy_level(avg_party_level, difficulty)

        while (boss_level > 1
                and self._enemy_cost(boss_type, boss_level) > budget):
            boss_level -= 1

        return [EnemyBlueprint(enemy_type=boss_type, level=boss_level)]

    def _pick_enemy_type(self, difficulty: int, boss: bool) -> str:
        enemy_names = list(self.ENEMY_TYPES.keys())
        weights = []
        for enemy_name in enemy_names:
            strength_factor = self.ENEMY_TYPES[enemy_name]
            if boss:
                weight = strength_factor * 3
            elif difficulty <= 2:
                weight = 1 / strength_factor
            else:
                weight = strength_factor
            weights.append(weight)

        return random.choices(enemy_names, weights=weights, k=1)[0]

    def _enemy_level(self, avg_party_level: float, difficulty: int) -> int:
        shift = {
            1: -2,
            2: 0,
            3: 1,
            4: 3,
        }[difficulty]

        level = round(avg_party_level + shift + random.uniform(-1, 1))

        return max(1, level)

    def _enemy_cost(self, enemy_type: str, level: int) -> int:
        strength_factor = self.ENEMY_TYPES[enemy_type]
        return max(1, int(strength_factor * (level ** 1.35)))

    def _generate_regular_encounter(self, budget: int, avg_party_level: float, difficulty: int) -> list[EnemyBlueprint]:
        enemies: list[EnemyBlueprint] = []
        remaining_budget = budget
        cheapest_enemy_cost = min(
            self._enemy_cost(enemy_type, 1)
            for enemy_type in self.ENEMY_TYPES
        )

        failed_attempts = 0

        while remaining_budget >= cheapest_enemy_cost:
            enemy_type = self._pick_enemy_type(difficulty, boss=False)
            enemy_level = self._enemy_level(avg_party_level, difficulty)
            cost = self._enemy_cost(enemy_type, enemy_level)

            if cost > remaining_budget:
                failed_attempts += 1

                if failed_attempts >= 20:
                    break

                continue

            enemies.append(
                EnemyBlueprint(
                    enemy_type=enemy_type,
                    level=enemy_level,
                )
            )

            remaining_budget -= cost
            failed_attempts = 0

        if not enemies:
            enemies.append(
                EnemyBlueprint(
                    enemy_type="goblin",
                    level=1,
                )
            )

        return enemies

    def create_party_combatants(self) -> list[Combatant]:
        combatants = []

        for hero_id in self.profile.party:
            hero = self.profile.heroes[hero_id]

            combatants.append(
                Combatant(
                    id=hero.hero_id,
                    name=hero.name,
                    max_hp=50 + hero.level * 10,
                    hp=50 + hero.level * 10,
                    attack=5 + hero.level * 2,
                    initiative=10 + hero.level,
                    abilities=CLASS_ABILITY[hero.hero_class],
                    effects=[],
                    team=Team.HERO,
                )
            )

        return combatants

    def create_enemy_combatants(self, encounter: list[EnemyBlueprint]) -> list[Combatant]:
        combatants = []

        for index, enemy in enumerate(encounter):
            combatants.append(
                Combatant(
                    id=index,
                    name=f"{enemy.enemy_type.title()}",
                    max_hp=30 + enemy.level * 8,
                    hp=30 + enemy.level * 8,
                    attack=3 + enemy.level * 2,
                    initiative=5 + enemy.level,
                    abilities=[],
                    effects=[],
                    team=Team.ENEMY,
                )
            )

        return combatants

    """ REWARDS """
    def calculate_rewards(self, encounter: list[EnemyBlueprint]) -> Reward:
        total_gold = 0
        for enemy in encounter:
            total_gold += (10 + enemy.level * 5)
        reward = Reward(gold=total_gold)

        if random.random() < 0.25:
            reward.items.append(
                ITEMS["health_potion"]
            )

        return reward

    def apply_rewards(self, reward: Reward) -> None:
        self.profile.gold += reward.gold
        self.profile.wins += 1
        for item in reward.items:
            self.profile.inventory.add(
                item
            )
