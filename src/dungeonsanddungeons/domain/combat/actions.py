from dataclasses import dataclass

from .combatant import Combatant


class Action:
    pass


@dataclass
class AttackAction(Action):
    attacker: Combatant
    target: Combatant


@dataclass
class AbilityAction(Action):
    caster: Combatant
    target: Combatant | None
    ability_id: str
