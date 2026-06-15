from .results import StateResult, SwitchState, QuitGame, Stay, SaveGame
from ..ui.cli.tavern_cli import TavernCli
from ..domain.tavern.tavern_service import TavernService


class TavernState:
    def __init__(self):
        self.tavern_service: TavernService | None = None
        self.ui = TavernCli()

    def set_profile(self, profile):
        self.tavern_service = TavernService(profile)

    def _set_party(self):
        heroes = self.tavern_service.get_owned_heroes()
        if not heroes:
            print("You do not own any heroes.")
            return
        self.ui.render_owned_heroes(heroes)
        raw = self.ui.get_party_selection()

        try:
            hero_ids = [
                int(x.strip())
                for x in raw.split(",")
                if x.strip()
            ]
            self.tavern_service.set_party(hero_ids)
            print("Party updated.")
        except ValueError as e:
            print(e)

    def on_enter(self):
        self.ui.render("ENTERING TAVERN STATE")
        if len(self.tavern_service.get_owned_heroes()) == 0:
            self.tavern_service.recruit_free_hero()
        pass
        # self.ui.render(self.tavern_service.get_owned_heroes())
        # self.running = True

    def on_exit(self):
        # self.ui.render("EXITING TAVERN STATE")
        pass
        # self.running = False

    def run(self) -> StateResult:
        while True:
            self.ui.render_menu()
            cmd = self.ui.get_input()
            match cmd:
                case "0":
                    return SwitchState("main_menu")
                case "1":
                    heroes = self.tavern_service.get_owned_heroes()
                    self.ui.render_owned_heroes(heroes)
                    # self.ui.render(self.tavern_service.get_owned_heroes())
                case "2":  # QUESTS
                    raise  NotImplementedError
                    # quests = self.tavern_service.get_available_quests()
                    # self.ui.render(quests)
                case "3":  # ITEMS
                    inventory_items = self.tavern_service.show_inventory()
                    items_names = [item.name for item in inventory_items]
                    if inventory_items:
                        self.ui.render_inventory_items(items_names)
                    else:
                        self.ui.render("INVENTORY IS EMPTY")
                case "4":  # ADVENTURE
                    return SwitchState("dungeon")
                case "5":  # SAVE
                    filename = self.ui.get_save_name()
                    return SaveGame(filename)
                case "6":
                    self._set_party()
                case "7":
                    party = self.tavern_service.get_party_members()
                    if party:
                        self.ui.render_owned_heroes(party)
                    else:
                        self.ui.render("party is empty")
                case "8":
                    stats = self.tavern_service.show_stats()
                    self.ui.render(stats)
                case "9":
                    self.tavern_service.get_mercenaries()
                case "10":
                    self.ui.render("ENTER THE ID OF MERCENARY")
                    merc_id = self.ui.get_input()
                    self.tavern_service.recruit_mercenary(merc_id)

                case _:
                    return Stay()
            return Stay()
