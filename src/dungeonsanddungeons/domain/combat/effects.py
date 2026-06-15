from dataclasses import dataclass


@dataclass
class StatusEffect:
    duration: int


@dataclass
class StunEffect(StatusEffect):
    pass


@dataclass
class IceBlockEffect(StatusEffect):
    reduction_pct: float


@dataclass
class HolyShieldEffect(StatusEffect):
    reduction_pct: float


@dataclass
class RageEffect(StatusEffect):
    attack_bonus_pct: float


@dataclass
class RegrowthEffect(StatusEffect):
    heal_per_turn: int
