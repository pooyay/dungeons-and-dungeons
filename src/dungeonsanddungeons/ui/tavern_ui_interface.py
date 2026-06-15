from abc import ABC, abstractmethod


class TavernUIInterface(ABC):
    @abstractmethod
    def render_menu(self):
        pass

    @abstractmethod
    def get_input(self) -> str:
        pass

    @abstractmethod
    def render(self, *args):
        pass

    @abstractmethod
    def get_save_name(self) -> str:
        pass

    @abstractmethod
    def render_owned_heroes(self, heroes: list):
        pass

    @abstractmethod
    def get_party_selection(self) -> str:
        pass

    @abstractmethod
    def render_inventory_items(self, items_names: list[str]):
        pass
