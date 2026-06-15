import random

from .actions import AttackAction


class EnemyAI:
    def choose_action(self, actor, heroes, enemies):
        alive_heroes = [hero for hero in heroes if hero.alive]

        target = random.choice(alive_heroes)

        return AttackAction(attacker=actor, target=target)
