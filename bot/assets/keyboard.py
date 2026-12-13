from pathlib import Path
from pydantic import BaseModel, ConfigDict
import yaml


yaml_path = Path(__file__).parent / "keyboard.yml"


with open(yaml_path, "r", encoding="utf-8") as file:
    data = yaml.safe_load(file)


class FrozenModel(BaseModel):
    model_config = ConfigDict(frozen=True)


# Start
class KeyboardStart(FrozenModel):
    btn1: str
    btn2: str


# Keyboard texts
class LanguageKeyboard(FrozenModel):
    start: KeyboardStart


# All texts
class Keyboard(FrozenModel):
    en: LanguageKeyboard
    ru: LanguageKeyboard

    def get(self, lang: str) -> LanguageKeyboard:
        return getattr(self, lang, self.en)


keyboard_texts = Keyboard.model_validate(data)