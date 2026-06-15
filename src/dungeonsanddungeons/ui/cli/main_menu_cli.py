from ..main_menu_ui_interface import MainMenuUIInterface


class MainMenuCLI(MainMenuUIInterface):
    def render_menu(self) -> None:
        print("*** MAIN MENU ***")
        print("1. New Game")
        print("2. Load Game")
        print("0. exit")

    def get_input(self) -> str:
        user_input = input("> ")
        return user_input

    def render(self, *args) -> None:
        print(*args)

    def render_available_saves(self, save_names: list[str]) -> None:

        print("\nAvailable saves:")

        if not save_names:
            print("  (none)")
            return

        for name in save_names:
            print(f"  - {name}")
