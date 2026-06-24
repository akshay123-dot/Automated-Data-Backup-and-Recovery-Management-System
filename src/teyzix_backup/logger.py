# src\teyzix_backup\logger.py
import logging
from pathlib import Path
from .config import load_config


def setup_logger() -> logging.Logger:
    config = load_config()
    log_directory = Path(config.get("log_directory", "logs"))
    log_directory.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("teyzix_backup")
    logger.setLevel(logging.DEBUG)

    formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    if not logger.handlers:
        stream_handler = logging.StreamHandler()
        stream_handler.setLevel(logging.INFO)
        stream_handler.setFormatter(formatter)
        logger.addHandler(stream_handler)

        file_handler = logging.FileHandler(log_directory / "backup_system.log", encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
