from dataclasses import dataclass


@dataclass
class QuestData:
    quest_id: int
    name: str
    reward_gold: int
    difficulty: int
