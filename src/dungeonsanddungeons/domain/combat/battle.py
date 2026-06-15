from .combatant import Combatant, Team
from .ai import EnemyAI
from .player_controller import PlayerController
from .actions import AttackAction, AbilityAction, Action
from .effects import *
from .battle_log import BattleLog
from ...ui.cli.combat_cli import CombatCli
from .abilities import ABILITY_REGISTRY

class Battle:
    def __init__(self, heroes: list[Combatant], enemies: list[Combatant]):
        self.heroes = heroes
        self.enemies = enemies

        self.log = BattleLog()
        self.enemy_ai = EnemyAI()
        self.player_controller = PlayerController()
        self.ui = CombatCli()

        self.round_number = 1

    def create_turn_order(self) -> list[Combatant]:
        combatants = [c for c in self.heroes + self.enemies if c.alive]
        combatants.sort(
            key=lambda c: c.initiative,
            reverse=True,
        )
        return combatants

    def run_round(self):
        turn_order = self.create_turn_order()

        self.log.add("turn order target:")
        print("turn order target:")
        for i, actor in enumerate(turn_order):
            self.log.add(
                f"{i + 1}. "
                f"{actor.name} "
                f"{actor.hp}"
            )
            print(
                f"{i + 1}. "
                f"{actor.name} "
                f"{actor.hp}"
            )

        for actor in turn_order:
            if not actor.alive:
                continue

            if self.is_finished():
                return
            self.take_turn(actor)

    def is_finished(self) -> bool:
        heroes_alive = any(hero.alive for hero in self.heroes)
        enemies_alive = any(enemy.alive for enemy in self.enemies)
        return not heroes_alive or not enemies_alive

    def winner(self) -> str:
        if any(hero.alive for hero in self.heroes):
            return "heroes"
        return "enemies"

    def take_turn(self, actor: Combatant):
        if self._is_stunned(actor):
            self.log.add(
                f"{actor.name} is stunned "
                f"and loses the turn."
            )
            print(
                f"{actor.name} is stunned "
                f"and loses the turn."
            )
            self._consume_stun(actor)
            return

        if actor.team == Team.ENEMY:
            action = self.enemy_ai.choose_action(actor, self.heroes, self.enemies)
        else:
            action = self.choose_action(actor)
            # action = self.player_controller.choose_action(actor, self.heroes, self.enemies)

        self.execute_action(action)
        self._tick_effects(actor)

    def choose_action(self, actor: Combatant):
        self.ui.render_actor_name(actor.name)
        # print(actor.abilities, type(actor.abilities))
        ability_names = [ABILITY_REGISTRY[ability_id].name for ability_id in actor.abilities]

        self.ui.render_actor_menu(ability_names)
        # self.ui.render_actor_menu(actor.abilities)
        while True:
            try:
                choice = int(self.ui.get_input())
                max_choice = 1 + len(actor.abilities)
                if 1 <= choice <= max_choice:
                    break
            except ValueError:
                pass

        #  Normal Attack
        if choice == 1:
            alive_enemies = [enemy for enemy in self.enemies if enemy.alive]
            for i, enemy in enumerate(alive_enemies):
                self.ui.render_combatant_summary(i+1, enemy.name, enemy.hp)

            target_idx = int(self.ui.get_input()) - 1
            return AttackAction(
                attacker=actor,
                target=alive_enemies[target_idx],
            )

        #  Using Ability
        ability_id = actor.abilities[choice - 2]
        target = None

        offensive_abilities = {
            "shield_slam",
            "double_shot",
            "backstab",
            "life_drain",
        }

        ally_target_abilities = {
            "heal",
        }

        #  Offensive Ability
        if ability_id in offensive_abilities:
            alive_enemies = [e for e in self.enemies if e.alive]

            for i, enemy in enumerate(alive_enemies):
                # enemies_names: list[str] = [e.name for e in alive_enemies if e.alive]
                self.ui.render_combatant_summary(i+1, enemy.name, enemy.hp)
                # self.ui.render_combatants(enemies_names)

            target_idx = int(self.ui.get_input()) - 1
            target = alive_enemies[target_idx]

        #  Defensive Ability
        elif ability_id in ally_target_abilities:
            allies = [h for h in self.heroes if h.alive]
            for i, ally in enumerate(allies):
                self.ui.render_combatant_summary(i + 1, ally.name, ally.hp)
            target_idx = int(self.ui.get_input()) - 1
            target = allies[target_idx]

        return AbilityAction(
            caster=actor,
            target=target,
            ability_id=ability_id,
        )

    def execute_action(self, action):
        match action:
            case AttackAction():
                self._execute_attack(action)
            case AbilityAction():
                self._execute_ability(action)
                pass

    def _execute_attack(self, action: AttackAction):
        self._deal_damage(action.attacker, action.target, action.attacker.attack)

    def _execute_ability(self, action: AbilityAction):
        match action.ability_id:
            case "shield_slam":
                self._deal_damage(
                    action.caster,
                    action.target,
                    action.caster.attack,
                )
                action.target.effects.append(
                    StunEffect(duration=1)
                )

            case "ice_block":
                action.caster.effects.append(
                    IceBlockEffect(
                        duration=2,
                        reduction_pct=0.5,
                    )
                )

            case "double_shot":
                self._deal_damage(
                    action.caster,
                    action.target,
                    action.caster.attack,
                )
                if action.target.alive:
                    self._deal_damage(
                        action.caster,
                        action.target,
                        action.caster.attack,
                    )

            case "backstab":
                self._deal_damage(
                    action.caster,
                    action.target,
                    action.caster.attack * 2,
                )

            case "holy_shield":
                action.caster.effects.append(
                    HolyShieldEffect(
                        duration=3,
                        reduction_pct=0.3,
                    )
                )

            case "heal":
                heal_amount = (
                        action.caster.attack * 2
                )

                action.target.hp = min(
                    action.target.max_hp,
                    action.target.hp + heal_amount,
                )

            case "rage":
                action.caster.effects.append(
                    RageEffect(
                        duration=3,
                        attack_bonus_pct=0.5,
                    )
                )

            case "life_drain":
                damage = action.caster.attack
                self._deal_damage(
                    action.caster,
                    action.target,
                    damage,
                )
                action.caster.hp = min(
                    action.caster.max_hp,
                    action.caster.hp + damage,
                )

            case "regrowth":
                action.caster.effects.append(
                    RegrowthEffect(
                        duration=3,
                        heal_per_turn=10,
                    )
                )

            case "meditation":
                action.caster.hp = min(
                    action.caster.max_hp,
                    action.caster.hp + 15,
                )
                action.caster.initiative += 5

    def _deal_damage(self, source, target, amount: int | float):
        for effect in target.effects:
            if isinstance(effect, IceBlockEffect):
                amount *= (1 - effect.reduction_pct)

            if isinstance(effect, HolyShieldEffect):
                amount *= (1 - effect.reduction_pct)
        amount = int(amount)
        target.hp -= amount
        self.log.add(
            f"{source.name} deals "
            f"{amount} damage to "
            f"{target.name}"
        )
        print(
            f"{source.name} deals "
            f"{amount} damage to "
            f"{target.name}"
        )
        if target.hp <= 0:
            target.hp = 0
            target.alive = False

            self.log.add(
                f"{target.name} "
                f"is defeated."
            )
            print(
                f"{target.name} "
                f"is defeated."
            )

    def _is_stunned(self, actor: Combatant) -> bool:
        return any(isinstance(effect, StunEffect) for effect in actor.effects)

    def _consume_stun(self, actor):
        actor.effects = [effect for effect in actor.effects if not isinstance(effect, StunEffect)]

    def _tick_effects(self, actor: Combatant):
        for effect in actor.effects:
            if isinstance(effect, RegrowthEffect):
                actor.hp = min(actor.max_hp, actor.hp + effect.heal_per_turn)
                self.log.add(
                    f"{actor.name} heals "
                    f"{effect.heal_per_turn}"
                )
                print(
                    f"{actor.name} heals "
                    f"{effect.heal_per_turn}"
                )

            effect.duration -= 1
        actor.effects = [
            effect for effect in actor.effects if effect.duration > 0]

    def run(self) -> str:
        round_number = 1
        while not self.is_finished():
            self.log.add(
                f"=== ROUND {round_number} ==="
            )
            print(
                f"\n=== ROUND {round_number} ==="
            )
            self.run_round()
            round_number += 1
        return self.winner()
