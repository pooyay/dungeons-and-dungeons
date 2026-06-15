from dataclasses import dataclass


@dataclass
class ItemData:
    item_id: int
    name: str
    quantity: int
