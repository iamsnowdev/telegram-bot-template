from pathlib import Path
from pydantic import BaseModel, ConfigDict
import yaml


yaml_path = Path(__file__).parent / "messages.yml"


with open(yaml_path, "r", encoding="utf-8") as file:
    data = yaml.safe_load(file)


class FrozenModel(BaseModel):
    model_config = ConfigDict(frozen=True)


# Message texts
class LanguageMessages(FrozenModel):
    start: str


# All texts
class Messages(FrozenModel):
    en: LanguageMessages
    ru: LanguageMessages

    def get(self, lang: str) -> LanguageMessages:
        return getattr(self, lang, self.en)


messages = Messages.model_validate(data)