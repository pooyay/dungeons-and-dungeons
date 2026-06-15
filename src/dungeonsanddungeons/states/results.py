from dataclasses import dataclass


class StateResult:
    pass


@dataclass
class SwitchState(StateResult):
    next_state: str


class QuitGame(StateResult):
    pass


class Stay(StateResult):
    pass


@dataclass
class LoadGame(StateResult):
    save_file: str


@dataclass
class SaveGame(StateResult):
    save_file: str
    overwrite: bool = False


class NewGame(StateResult):
    pass


@dataclass
class MessageAndSwitchState(StateResult):
    message: str
    next_state: str
