from dataclasses import dataclass, field


@dataclass
class BattleLog:
    entries: list[str] = field(default_factory=list)

    def add(self, message: str):
        self.entries.append(message)
