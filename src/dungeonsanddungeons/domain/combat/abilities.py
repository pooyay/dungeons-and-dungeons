from dataclasses import dataclass


@dataclass(frozen=True)
class Ability:
    id: str
    name: str
    description: str


SHIELD_SLAM = Ability(
    id="shield_slam",
    name="Shield Slam",
    description="Deal damage and stun target.",
)

ICE_BLOCK = Ability(
    id="ice_block",
    name="Ice Block",
    description="Reduce incoming damage.",
)

DOUBLE_SHOT = Ability(
    id="double_shot",
    name="Double Shot",
    description="Attack twice.",
)

BACKSTAB = Ability(
    id="backstab",
    name="Backstab",
    description="Heavy damage.",
)

HOLY_SHIELD = Ability(
    id="holy_shield",
    name="Holy Shield",
    description="Reduce damage taken.",
)

HEAL = Ability(
    id="heal",
    name="Heal",
    description="Restore HP.",
)

RAGE = Ability(
    id="rage",
    name="Rage",
    description="Increase attack.",
)

LIFE_DRAIN = Ability(
    id="life_drain",
    name="Life Drain",
    description="Damage enemy and heal self.",
)

REGROWTH = Ability(
    id="regrowth",
    name="Regrowth",
    description="Heal over time.",
)

MEDITATION = Ability(
    id="meditation",
    name="Meditation",
    description="Recover resources.",
)

ABILITY_REGISTRY = {
    SHIELD_SLAM.id: SHIELD_SLAM,
    ICE_BLOCK.id: ICE_BLOCK,
    DOUBLE_SHOT.id: DOUBLE_SHOT,
    BACKSTAB.id: BACKSTAB,
    HOLY_SHIELD.id: HOLY_SHIELD,
    HEAL.id: HEAL,
    RAGE.id: RAGE,
    LIFE_DRAIN.id: LIFE_DRAIN,
    REGROWTH.id: REGROWTH,
    MEDITATION.id: MEDITATION,
}

# ABILITY_REGISTRY = {
#     "shield_slam": "Shield Slam",
#     "ice_block": "Ice Block",
#     "double_shot": "Double Shot",
#     "backstab": "Backstab",
#     "holy_shield": "Holy Shield",
#     "heal": "Heal",
#     "rage": "Rage",
#     "life_drain": "Life Drain",
#     "regrowth": "Regrowth",
#     "meditation": "Meditation",
# }

# CLASS_ABILITY = {
#     "Warrior": "Shield Slam",
#     "Mage": "Ice Block",
#
# }


#
# @dataclass
# class StatusEffect:
#     duration: int
#
#
# @dataclass
# class StunEffect(StatusEffect):
#     # Lose next turn or action
#     pass
#
#
# @dataclass
# class IceBlockEffect(StatusEffect):
#     damage_reduction_pct: float

