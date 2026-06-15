import json
from pathlib import Path

from .domain.profile.profile import Profile


ROOT = Path(__file__).resolve().parents[2]
SAVE_DIR = ROOT / "saves"


class SaveManager:

    @staticmethod
    def save(profile: Profile, filename: str) -> None:
        SAVE_DIR.mkdir(exist_ok=True)

        path = SAVE_DIR / f"{filename}.json"

        with open(path, "w", encoding="utf-8") as file:
            json.dump(profile.to_dict(), file, indent=4)

    @staticmethod
    def load(filename: str) -> Profile | None:
        path = SAVE_DIR / f"{filename}.json"

        try:
            with open(path, "r", encoding="utf-8") as file:
                data = json.load(file)

            return Profile.from_dict(data)

        except FileNotFoundError:
            return None

        except json.JSONDecodeError:
            print("Save file is corrupted.")
            return None

    @staticmethod
    def get_save_names() -> list[str]:

        SAVE_DIR.mkdir(exist_ok=True)

        return [
            path.stem
            for path in SAVE_DIR.glob("*.json")
        ]

    @staticmethod
    def exists(filename: str) -> bool:
        path = SAVE_DIR / f"{filename}.json"
        return path.exists()
