from abc import ABC, abstractmethod


class CombatUIInterface(ABC):
    @abstractmethod
    def choose_action(self, actor, heroes, enemies):
        pass

    @abstractmethod
    def get_input(self) -> str:
        pass

    @abstractmethod
    def render_actor_name(self, actor_name: str):
        pass

    @abstractmethod
    def render_actor_menu(self, abilities: list):
        pass

    @abstractmethod
    def render_combatant_summary(self, idx: int, combatant_name: str, hp: int | float):
        pass

    @abstractmethod
    def render_combatants(self, combatants_names: list[str]):
        pass
