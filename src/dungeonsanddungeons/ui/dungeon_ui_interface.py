from abc import ABC, abstractmethod


class DungeonUIInterface(ABC):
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
    def render_difficulty_menu(self):
        pass

    @abstractmethod
    def render_victory(self, reward):
        pass

    @abstractmethod
    def render_defeat(self):
        pass
