from ..combat_ui_interface import CombatUIInterface


class CombatCli(CombatUIInterface):
    def choose_action(self, actor, heroes, enemies):
        pass

    def get_input(self) -> str:
        user_input = input("> ")
        return user_input

    def render_actor_name(self, actor_name: str):
        print(f"\n{actor_name}'s turn")

    def render_actor_menu(self, abilities: list[str]):
        print("1. Attack")
        # print(abilities, type(abilities))
        for idx, ability in enumerate(abilities, start=2):
            print(f"{idx}. {ability}")
        pass

    def render_combatant_summary(self, idx: int, enemy_name: str, hp: int | float):
        print(f"{idx}. {enemy_name} HP:{hp}")

    def render_combatants(self, combatants_names: list[str]):
        for i, name in enumerate(combatants_names):
            print(f"{i + 1}. {name}")


