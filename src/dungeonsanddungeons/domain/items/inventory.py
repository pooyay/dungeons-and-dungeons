from dataclasses import dataclass, field

from .items_data import ItemData


@dataclass
class Inventory:
    items: list[ItemData] = field(default_factory=list)

    def add(self, item: ItemData):
        self.items.append(item)

    def remove(self, item: ItemData):
        self.items.remove(item)

    def all_items(self):
        return self.items

    def to_dict(self):
        return {
            "items": [
                item.__dict__
                for item in self.items
            ]
        }

    @classmethod
    def from_dict(cls, data):
        inventory = cls()
        inventory.items = [ItemData(**item) for item in data["items"]]
        return inventory
