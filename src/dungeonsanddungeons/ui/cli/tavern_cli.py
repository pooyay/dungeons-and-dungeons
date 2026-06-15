from ..tavern_ui_interface import TavernUIInterface


class TavernCli(TavernUIInterface):
    def render_menu(self):
        print("*** TAVERN MENU ***")
        print("1. show all owned heroes")
        print("2. show quests")
        print("3. show items")
        print("4. go to dungeons")
        print("5. save")
        print("6. set party")
        print("7. show party")
        print("8. show stats")
        print("9. show mercenaries")
        print("10. recruit mercenary")
        print("0. exit")

    def get_input(self) -> str:
        user_input = input("> ")
        return user_input

    def render(self, *args):
        print(*args)

    def get_save_name(self) -> str:
        return input("Save name: ").strip()

    def render_owned_heroes(self, heroes: list):
        print("\nOwned Heroes")

        for hero in heroes:
            print(
                f"{hero.hero_id}: "
                f"{hero.name} "
                f"Lv.{hero.level} "
                f"{hero.hero_class}"
            )

    def get_party_selection(self) -> str:
        return input(
            "\nEnter up to 4 hero ids "
            "(comma separated): "
        )

    def render_inventory_items(self, items_names: list[str]):
        for name in items_names:
            print(f"{name}")
