from ..ui.cli.dungeon_cli import DungeonCli
from ..domain.dungeon.dungeon_service import DungeonService
from .results import StateResult, SwitchState, QuitGame, Stay, SaveGame, MessageAndSwitchState
from ..domain.combat.battle import Battle


class DungeonState:
    def __init__(self):
        self.service = None
        self.ui = DungeonCli()

    def set_profile(self, profile):
        self.service = DungeonService(profile)

    def on_enter(self) -> None:
        pass

    def on_exit(self) -> None:
        pass

    def run(self):
        self.on_enter()
        while True:
            if not self.service.profile.party:
                return MessageAndSwitchState(
                    "Your party is empty. Create a party first.",
                    "tavern",
                )

            # try:
            #     encounter = self.service.generate_encounter(
            #         difficulty
            #     )
            #
            # except ValueError as e:
            #     return MessageAndSwitchState(
            #         str(e),
            #         "tavern",
            #     )

            difficulty = self._choose_difficulty()
            if difficulty == 0:
                return SwitchState("tavern")

            encounter = self.service.generate_encounter(difficulty)

            heroes = self.service.create_party_combatants()

            enemies = self.service.create_enemy_combatants(
                encounter
            )

            battle = Battle(heroes=heroes, enemies=enemies)
            winner = battle.run()

            if winner == "heroes":
                reward = self.service.calculate_rewards(encounter)
                self.service.apply_rewards(reward)
                self.ui.render_victory(reward)
            else:
                self.service.record_loss()
                self.ui.render_defeat()

            input("\nPress Enter to return to tavern...")

            return SwitchState("tavern")

    def _choose_difficulty(self) -> int:
        self.ui.render_difficulty_menu()
        cmd = int(self.ui.get_input())
        while True:
            try:
                if cmd == 0:
                    return 0
                if cmd in (1, 2, 3, 4):
                    return cmd
            except ValueError:
                pass
            self.ui.render("Invalid difficulty")
