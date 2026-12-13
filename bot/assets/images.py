from pathlib import Path
from pydantic import BaseModel, ConfigDict
import yaml


yaml_path = Path(__file__).parent / "images.yml"


with open(yaml_path, "r", encoding="utf-8") as file:
    data = yaml.safe_load(file)


class FrozenModel(BaseModel):
    model_config = ConfigDict(frozen=True)


# Images
class LanguageImages(FrozenModel):
    start: str


# All images
class Images(FrozenModel):
    en: LanguageImages
    ru: LanguageImages

    def get(self, lang: str) -> LanguageImages:
        return getattr(self, lang, self.en)


images = Images.model_validate(data)