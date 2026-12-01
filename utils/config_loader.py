import yaml
from pathlib import Path


def load_config(config_path: str = "config/config.yaml") -> dict:
    """Load configuration data from a YAML file."""
    path = Path(config_path)
    if not path.is_absolute():
        path = Path(__file__).resolve().parent.parent / path

    with path.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    return config or {}
