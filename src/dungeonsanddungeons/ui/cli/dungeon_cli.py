from ..dungeon_ui_interface import DungeonUIInterface


class DungeonCli(DungeonUIInterface):
    def render_menu(self):
        print("*** Dungeon MENU ***")
        # print("1. show party")
        # print("2. show quests")
        # print("3. show items")
        # print("4. go adventure")
        # print("0. exit")

    def get_input(self) -> str:
        user_input = input("> ")
        return user_input

    def render(self, *args):
        print(*args)

    def render_difficulty_menu(self):
        print("\n=== CHOOSE DIFFICULTY ===")
        print("1. Easy")
        print("2. Normal")
        print("3. Hard")
        print("4. Nightmare")
        print("0. Exit")

    def render_victory(self, reward):
        print("\n=== VICTORY ===")
        print(f"Gold gained: {reward.gold}")

    def render_defeat(self):
        print("\n=== DEFEAT ===")
        print("Your party was defeated.")
