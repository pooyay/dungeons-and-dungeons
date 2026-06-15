from abc import ABC, abstractmethod


class MainMenuUIInterface(ABC):
    @abstractmethod
    def render_menu(self) -> None:
        pass

    @abstractmethod
    def get_input(self) -> str:
        pass

    @abstractmethod
    def render(self, *args) -> None:
        pass

    @abstractmethod
    def render_available_saves(self, save_names: list[str]) -> None:
        pass
