from .states.results import SwitchState, QuitGame, Stay, NewGame, LoadGame, SaveGame, MessageAndSwitchState
from .domain.profile.profile import Profile
from .states.tavern_state import TavernState
from .states.dungeon_state import DungeonState
from .states.main_menu_state import MainMenuState

from .save_manager import SaveManager


class Game:
    def __init__(self):
        self.profile = None

        self.states = {}
        self.current_state_name = "main_menu"

        self._build_states()

    def _build_states(self):
        self.states["main_menu"] = MainMenuState()
        self.states["tavern"] = TavernState()
        self.states["dungeon"] = DungeonState()

    def _set_profile(self, profile):
        self.profile = profile

        self.states["tavern"].set_profile(profile)
        self.states["dungeon"].set_profile(profile)

    def run(self):
        while True:
            state = self.states[self.current_state_name]

            state.on_enter()
            result = state.run()
            state.on_exit()

            if isinstance(result, NewGame):
                self._set_profile(Profile())
                self.current_state_name = "tavern"

            if isinstance(result, LoadGame):
                profile = SaveManager.load(result.save_file)
                if profile is None:
                    print("Save file not found.")
                    continue
                self._set_profile(profile)
                self.current_state_name = "tavern"

            if isinstance(result, SaveGame):
                SaveManager.save(self.profile, result.save_file)
                print(f"Game saved to '{result.save_file}'.")
                continue

            if isinstance(result, SwitchState):
                self.current_state_name = result.next_state

            if isinstance(result, QuitGame):
                print("Goodbye!")
                break

            if isinstance(result, MessageAndSwitchState):
                print(result.message)
                self.current_state_name = result.next_state
                continue
