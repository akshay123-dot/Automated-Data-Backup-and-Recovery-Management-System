# src\teyzix_backup\backup_manager.py
import hashlib
import shutil
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from .config import load_config
from .db import get_backup, insert_backup, insert_recovery, list_backups
from .logger import setup_logger

logger = setup_logger()


def compute_checksum(path: Path) -> str:
    if path.is_dir():
        hasher = hashlib.sha256()
        for file_path in sorted(path.rglob("*")):
            if file_path.is_file():
                hasher.update(file_path.relative_to(path).as_posix().encode("utf-8"))
                with file_path.open("rb") as file_handle:
                    while chunk := file_handle.read(8192):
                        hasher.update(chunk)
        return hasher.hexdigest()
    with path.open("rb") as file_handle:
        return hashlib.sha256(file_handle.read()).hexdigest()


def calculate_size(path: Path) -> int:
    if path.is_file():
        return path.stat().st_size
    return sum(f.stat().st_size for f in path.rglob("*") if f.is_file())


def get_backup_destination(source: Path, destination_root: Path) -> Path:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    folder_name = f"backup_{source.name}_{timestamp}"
    return destination_root / folder_name


def create_backup(source: Path, destination_root: Path) -> Dict[str, str]:
    destination = get_backup_destination(source, destination_root)
    destination.mkdir(parents=True, exist_ok=True)
    logger.info("Starting backup from %s to %s", source, destination)
    if source.is_file():
        shutil.copy2(source, destination / source.name)
    else:
        shutil.copytree(source, destination, dirs_exist_ok=True)

    size = calculate_size(destination)
    checksum = compute_checksum(destination)
    backup_id = datetime.now().strftime("%Y%m%d%H%M%S")
    metadata = {
        "backup_id": backup_id,
        "backup_date": datetime.now().isoformat(timespec="seconds"),
        "source": str(source.resolve()),
        "destination": str(destination.resolve()),
        "size_bytes": size,
        "status": "SUCCESS",
        "checksum": checksum,
        "notes": "Manual backup created.",
    }
    insert_backup(metadata)
    logger.info("Backup completed successfully with id %s", backup_id)
    return metadata


def restore_backup(backup_id: str, target_directory: Path) -> Dict[str, str]:
    backup_record = get_backup(backup_id)
    if backup_record is None:
        logger.error("Backup id %s not found", backup_id)
        raise FileNotFoundError(f"Backup id {backup_id} not found")

    source_path = Path(backup_record["destination"])
    if not source_path.exists():
        logger.error("Backup destination %s does not exist", source_path)
        raise FileNotFoundError(f"Backup destination {source_path} does not exist")

    target_directory.mkdir(parents=True, exist_ok=True)
    logger.info("Restoring backup %s to %s", backup_id, target_directory)
    if source_path.is_dir():
        shutil.copytree(source_path, target_directory, dirs_exist_ok=True)
        restored_files = len(list(target_directory.rglob("*")))
    else:
        shutil.copy2(source_path, target_directory / source_path.name)
        restored_files = 1

    recovery_metadata = {
        "backup_id": backup_id,
        "recovery_date": datetime.now().isoformat(timespec="seconds"),
        "target_directory": str(target_directory.resolve()),
        "restored_files": restored_files,
        "status": "SUCCESS",
        "notes": "Restored from backup version.",
    }
    insert_recovery(recovery_metadata)
    logger.info("Recovery completed for backup %s", backup_id)
    return recovery_metadata


def preview_backups(limit: int = 10) -> List[Dict[str, str]]:
    backups = list_backups(limit)
    return [dict(row) for row in backups]


def verify_backup(backup_id: str) -> bool:
    backup_record = get_backup(backup_id)
    if backup_record is None:
        raise FileNotFoundError(f"Backup id {backup_id} not found")
    destination = Path(backup_record["destination"])
    if not destination.exists():
        return False
    current_checksum = compute_checksum(destination)
    return current_checksum == backup_record["checksum"]


def summarize_backups(limit: int = 10) -> List[Tuple[str, str, str, str]]:
    backups = list_backups(limit)
    return [(row["backup_id"], row["backup_date"], row["status"], row["destination"]) for row in backups]
