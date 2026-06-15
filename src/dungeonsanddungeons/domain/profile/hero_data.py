from dataclasses import dataclass


@dataclass(frozen=True)
class HeroData:
    hero_id: int
    name: str
    hero_class: str
    level: int

    def to_dict(self) -> dict:
        return {
            "hero_id": self.hero_id,
            "name": self.name,
            "hero_class": self.hero_class,
            "level": self.level,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "HeroData":
        return cls(
            hero_id=data["hero_id"],
            name=data["name"],
            hero_class=data["hero_class"],
            level=data["level"],
        )


@dataclass(frozen=True)
class MercenaryData:
    mercenary_id: int
    name: str
    hero_class: str
    level: int
    cost: int

    def to_dict(self) -> dict:
        return {
            "mercenary_id": self.mercenary_id,
            "name": self.name,
            "hero_class": self.hero_class,
            "level": self.level,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "MercenaryData":
        return cls(
            mercenary_id=data["mercenary_id"],
            name=data["name"],
            hero_class=data["hero_class"],
            level=data["level"],
        )
