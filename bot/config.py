import os
from pathlib import Path
from typing import Any
import yaml
from utils.settings import BotConfig


DEFAULT_CONFIG_PATH = Path("configs/config.example.yaml")


def load_config(path: Path | None = None) -> BotConfig:
    config_file = path or DEFAULT_CONFIG_PATH
    with open(config_file, "r", encoding="utf-8") as stream:
        raw = yaml.safe_load(stream)

    return BotConfig.from_dict(raw)
