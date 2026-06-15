from dataclasses import dataclass


@dataclass(frozen=True)
class ItemData:
    item_id: str
    name: str
    description: str
    value: int


ITEMS = {
    "health_potion": ItemData(
        item_id="health_potion",
        name="Health Potion",
        description="Restores HP",
        value=20,
    ),

    "mana_potion": ItemData(
        item_id="mana_potion",
        name="Mana Potion",
        description="Restores MP",
        value=15,
    ),
}