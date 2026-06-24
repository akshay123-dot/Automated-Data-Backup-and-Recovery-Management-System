# src\teyzix_backup\cli.py
import argparse
from pathlib import Path
from typing import Any, Dict

from .backup_manager import (
    create_backup,
    preview_backups,
    restore_backup,
    summarize_backups,
    verify_backup,
)
from .config import ensure_config, load_config, save_config
from .db import initialize_database
from .logger import setup_logger
from .scheduler import create_backup_schedule, start_scheduler

logger = setup_logger()


def init_system() -> None:
    ensure_config()
    initialize_database()
    start_scheduler()
    logger.info("Backup system initialized.")


def command_backup(args: Any) -> None:
    config = load_config()
    destination_root = Path(args.destination or config["backup_destination"])
    metadata = create_backup(Path(args.source), destination_root)
    print("Backup completed:")
    for key, value in metadata.items():
        print(f"{key}: {value}")


def command_history(args: Any) -> None:
    backups = preview_backups(limit=args.limit)
    for backup in backups:
        print(
            f"ID: {backup['backup_id']}, Date: {backup['backup_date']}, Source: {backup['source']}, Status: {backup['status']}, Size: {backup['size_bytes']} bytes"
        )


def command_restore(args: Any) -> None:
    recovery = restore_backup(args.backup_id, Path(args.target))
    print("Recovery completed:")
    for key, value in recovery.items():
        print(f"{key}: {value}")


def command_preview(args: Any) -> None:
    backups = preview_backups(limit=args.limit)
    for backup in backups:
        print(
            f"Backup ID: {backup['backup_id']} | Date: {backup['backup_date']} | Source: {backup['source']} | Destination: {backup['destination']} | Status: {backup['status']}"
        )


def command_status(args: Any) -> None:
    backups = preview_backups(limit=1)
    if backups:
        latest = backups[0]
        print("Latest backup:")
        print(
            f"ID: {latest['backup_id']}, Date: {latest['backup_date']}, Status: {latest['status']}, Destination: {latest['destination']}"
        )
    else:
        print("No backups found.")


def command_schedule(args: Any) -> None:
    schedule_id = create_backup_schedule(args.source, args.destination or load_config()["backup_destination"], args.cron)
    print(f"Schedule created with id {schedule_id}")


def command_config(args: Any) -> None:
    config = load_config()
    if args.set:
        key, value = args.set
        config[key] = value
        save_config(config)
        print("Configuration updated.")
    else:
        print("Current configuration:")
        for key, value in config.items():
            print(f"{key}: {value}")


def command_verify(args: Any) -> None:
    is_valid = verify_backup(args.backup_id)
    status = "valid" if is_valid else "invalid"
    print(f"Backup {args.backup_id} is {status}.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Teyzix Backup & Recovery Manager")
    subparsers = parser.add_subparsers(dest="command")

    parser_init = subparsers.add_parser("init", help="Initialize configuration and database")
    parser_init.set_defaults(func=lambda args: init_system())

    parser_backup = subparsers.add_parser("backup", help="Create a manual backup")
    parser_backup.add_argument("--source", required=True, help="Source file or folder path")
    parser_backup.add_argument("--destination", help="Destination folder for backup")
    parser_backup.set_defaults(func=command_backup)

    parser_history = subparsers.add_parser("history", help="Show backup history")
    parser_history.add_argument("--limit", type=int, default=20, help="Number of backup records to display")
    parser_history.set_defaults(func=command_history)

    parser_restore = subparsers.add_parser("restore", help="Restore a backup by id")
    parser_restore.add_argument("--backup-id", required=True, help="Backup ID to restore")
    parser_restore.add_argument("--target", required=True, help="Target directory to restore files")
    parser_restore.set_defaults(func=command_restore)

    parser_preview = subparsers.add_parser("preview", help="Preview available backups")
    parser_preview.add_argument("--limit", type=int, default=20, help="Number of backup records to preview")
    parser_preview.set_defaults(func=command_preview)

    parser_status = subparsers.add_parser("status", help="Show last backup status")
    parser_status.set_defaults(func=command_status)

    parser_schedule = subparsers.add_parser("schedule", help="Schedule a recurring backup")
    parser_schedule.add_argument("--source", required=True, help="Source file or folder path")
    parser_schedule.add_argument("--destination", help="Backup destination folder")
    parser_schedule.add_argument("--cron", required=True, help="Cron expression for schedule")
    parser_schedule.set_defaults(func=command_schedule)

    parser_config = subparsers.add_parser("config", help="Show or update configuration")
    parser_config.add_argument("--set", nargs=2, metavar=("KEY", "VALUE"), help="Set a configuration key")
    parser_config.set_defaults(func=command_config)

    parser_verify = subparsers.add_parser("verify", help="Verify backup integrity")
    parser_verify.add_argument("--backup-id", required=True, help="Backup ID to verify")
    parser_verify.set_defaults(func=command_verify)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not getattr(args, "command", None):
        parser.print_help()
        return
    args.func(args)


if __name__ == "__main__":
    main()
