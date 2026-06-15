from .actions import AttackAction, AbilityAction


class PlayerController:
    def choose_action(self, actor, heroes, enemies):
        alive_enemies = [enemy for enemy in enemies if enemy.alive]
        print(f"\n{actor.name}'s turn")

        print("1. Attack")

        for idx, ability in enumerate(actor.abilities, start=2):
            print(f"{idx}. {ability}")

        while True:
            try:
                choice = int(input("> "))
                max_choice = 1 + len(actor.abilities)
                if 1 <= choice <= max_choice:
                    break
            except ValueError:
                pass

        #  Normal Attack
        if choice == 1:
            alive_enemies = [enemy for enemy in enemies if enemy.alive]
            for i, enemy in enumerate(alive_enemies):
                print(
                    f"{i + 1}. "
                    f"{enemy.name} "
                    f"HP:{enemy.hp}"
                )
            target_idx = int(input("> ")) - 1
            return AttackAction(
                attacker=actor,
                target=alive_enemies[target_idx],
            )

        #  Using Ability

        ability_id = actor.abilities[choice - 2]
        target = None

        #  Offensive Ability
        if ability_id in {"shield_slam", "double_shot", "backstab", "life_drain"}:
            alive_enemies = [e for e in enemies if e.alive]
            for i, enemy in enumerate(alive_enemies):
                print(
                    f"{i + 1}. "
                    f"{enemy.name}"
                )
            target_idx = int(input("> ")) - 1
            target = alive_enemies[target_idx]

        #  Defensive Ability
        elif ability_id in {"heal"}:
            allies = [h for h in heroes if h.alive]
            for i, ally in enumerate(allies):
                print(
                    f"{i + 1}. "
                    f"{ally.name}"
                )
            target_idx = int(input("> ")) - 1
            target = allies[target_idx]

        return AbilityAction(
            caster=actor,
            target=target,
            ability_id=ability_id,
        )

        # print("Choose target:")
        # for i, enemy in enumerate(alive_enemies):
        #     print(
        #         f"{i + 1}. "
        #         f"{enemy.name} "
        #         f"(HP {enemy.hp})"
        #     )
        #
        # while True:
        #     try:
        #         choice = int(input("> "))
        #         if 1 <= choice <= len(alive_enemies):
        #             break
        #     except ValueError:
        #         pass
        #     print("Invalid target.")

        # target = alive_enemies[choice - 1]
        # return AttackAction(attacker=actor, target=target)
