# src\teyzix_backup\db.py
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional

from .config import load_config
from .logger import setup_logger

logger = setup_logger()


def get_connection() -> sqlite3.Connection:
    config = load_config()
    db_path = Path(config.get("database_path", "data/backup_metadata.db"))
    db_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database() -> None:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS backups (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            backup_id TEXT NOT NULL,
            backup_date TEXT NOT NULL,
            source TEXT NOT NULL,
            destination TEXT NOT NULL,
            size_bytes INTEGER NOT NULL,
            status TEXT NOT NULL,
            checksum TEXT,
            notes TEXT
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS recoveries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            backup_id TEXT NOT NULL,
            recovery_date TEXT NOT NULL,
            target_directory TEXT NOT NULL,
            restored_files INTEGER NOT NULL,
            status TEXT NOT NULL,
            notes TEXT
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS schedules (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT NOT NULL,
            destination TEXT NOT NULL,
            cron_expression TEXT NOT NULL,
            last_run TEXT,
            active INTEGER NOT NULL
        )
        """
    )
    connection.commit()
    connection.close()
    logger.info("Database initialized and schema is ready.")


def insert_backup(metadata: Dict[str, Any]) -> int:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """
        INSERT INTO backups (backup_id, backup_date, source, destination, size_bytes, status, checksum, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            metadata["backup_id"],
            metadata["backup_date"],
            metadata["source"],
            metadata["destination"],
            metadata["size_bytes"],
            metadata["status"],
            metadata.get("checksum"),
            metadata.get("notes"),
        ),
    )
    connection.commit()
    row_id = cursor.lastrowid
    connection.close()
    logger.debug("Inserted backup metadata with row id %s", row_id)
    return row_id


def insert_recovery(metadata: Dict[str, Any]) -> int:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """
        INSERT INTO recoveries (backup_id, recovery_date, target_directory, restored_files, status, notes)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            metadata["backup_id"],
            metadata["recovery_date"],
            metadata["target_directory"],
            metadata["restored_files"],
            metadata["status"],
            metadata.get("notes"),
        ),
    )
    connection.commit()
    row_id = cursor.lastrowid
    connection.close()
    logger.debug("Inserted recovery metadata with row id %s", row_id)
    return row_id


def list_backups(limit: Optional[int] = 50) -> List[sqlite3.Row]:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "SELECT * FROM backups ORDER BY backup_date DESC LIMIT ?",
        (limit,),
    )
    rows = cursor.fetchall()
    connection.close()
    return rows


def get_backup(backup_id: str) -> Optional[sqlite3.Row]:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM backups WHERE backup_id = ?", (backup_id,))
    row = cursor.fetchone()
    connection.close()
    return row


def insert_schedule(source: str, destination: str, cron_expression: str) -> int:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO schedules (source, destination, cron_expression, last_run, active) VALUES (?, ?, ?, NULL, 1)",
        (source, destination, cron_expression),
    )
    connection.commit()
    row_id = cursor.lastrowid
    connection.close()
    logger.info("Saved schedule %s", cron_expression)
    return row_id


def list_schedules() -> List[sqlite3.Row]:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM schedules WHERE active = 1")
    rows = cursor.fetchall()
    connection.close()
    return rows


def update_schedule_last_run(schedule_id: int, last_run: str) -> None:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("UPDATE schedules SET last_run = ? WHERE id = ?", (last_run, schedule_id))
    connection.commit()
    connection.close()
