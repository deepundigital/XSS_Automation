from pathlib import Path
import yaml

BASE_DIR = Path(__file__).resolve().parent


def load_yaml(filename: str):
    file_path = BASE_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)