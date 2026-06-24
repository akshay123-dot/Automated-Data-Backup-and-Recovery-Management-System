# src\teyzix_backup\config.py
import json
from pathlib import Path

CONFIG_FILE = Path("data") / "config.json"
DEFAULT_CONFIG = {
    "backup_destination": "backup_storage",
    "log_directory": "logs",
    "database_path": "data/backup_metadata.db",
    "max_backup_versions": 10,
    "verify_integrity": True
}


def ensure_config() -> dict:
    config_dir = CONFIG_FILE.parent
    config_dir.mkdir(parents=True, exist_ok=True)
    if not CONFIG_FILE.exists():
        with CONFIG_FILE.open("w", encoding="utf-8") as config_file:
            json.dump(DEFAULT_CONFIG, config_file, indent=4)
    return load_config()


def load_config() -> dict:
    if not CONFIG_FILE.exists():
        return ensure_config()
    with CONFIG_FILE.open("r", encoding="utf-8") as config_file:
        return json.load(config_file)


def save_config(config: dict) -> None:
    CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with CONFIG_FILE.open("w", encoding="utf-8") as config_file:
        json.dump(config, config_file, indent=4)
