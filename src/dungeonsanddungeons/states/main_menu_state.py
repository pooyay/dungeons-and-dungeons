from ..ui.cli.main_menu_cli import MainMenuCLI
from .results import StateResult, Stay, QuitGame, NewGame, LoadGame
from ..save_manager import SaveManager


class MainMenuState:
    def __init__(self):
        self.ui = MainMenuCLI()

    def on_enter(self):
        self.ui.render("ENTERING MAIN MENU")

    def on_exit(self):
        pass
        # self.ui.render("EXITING MAIN MENU")

    def _saved_file_name(self) -> str | None:
        saves = SaveManager.get_save_names()

        self.ui.render_available_saves(saves)

        if not saves:
            input("\nNo saves found. Press Enter...")
            return None

        filename = input("\nSave name: ").strip()

        if filename not in saves:
            print("Invalid save.")
            return None

        return filename

    def run(self) -> StateResult:
        while True:
            self.ui.render_menu()
            cmd = self.ui.get_input()
            match cmd:
                case "0":
                    return QuitGame()
                case "1":
                    return NewGame()
                case "2":
                    filename = self._saved_file_name()

                    if filename is None:
                        return Stay()

                    return LoadGame(filename)
            return Stay()
