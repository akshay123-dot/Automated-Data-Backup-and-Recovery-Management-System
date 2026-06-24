# src\teyzix_backup\scheduler.py
from datetime import datetime
from pathlib import Path
from typing import Optional

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

from .backup_manager import create_backup
from .config import load_config
from .db import insert_schedule, list_schedules, update_schedule_last_run
from .logger import setup_logger

logger = setup_logger()

scheduler: Optional[BackgroundScheduler] = None


def start_scheduler() -> BackgroundScheduler:
    global scheduler
    if scheduler is not None:
        return scheduler

    scheduler = BackgroundScheduler()
    scheduler.start()
    config = load_config()
    destination_root = Path(config.get("backup_destination", "backup_storage"))
    for schedule in list_schedules():
        cron_expression = schedule["cron_expression"]
        source = schedule["source"]
        destination = schedule["destination"]
        job = scheduler.add_job(
            schedule_backup,
            trigger=CronTrigger.from_crontab(cron_expression),
            args=[source, destination, schedule["id"]],
            id=f"schedule-{schedule['id']}",
            replace_existing=True,
        )
        logger.info("Scheduled job %s for source %s", job.id, source)
    return scheduler


def schedule_backup(source: str, destination: str, schedule_id: int) -> None:
    config = load_config()
    destination_root = Path(destination or config.get("backup_destination", "backup_storage"))
    try:
        metadata = create_backup(Path(source), destination_root)
        update_schedule_last_run(schedule_id, datetime.now().isoformat(timespec="seconds"))
        logger.info("Scheduled backup finished: %s", metadata["backup_id"])
    except Exception as error:
        logger.exception("Scheduled backup failed for source %s: %s", source, error)


def create_backup_schedule(source: str, destination: str, cron_expression: str) -> int:
    if not source or not cron_expression:
        raise ValueError("Source and cron expression are required for scheduled backups.")
    destination_root = Path(destination)
    destination_root.mkdir(parents=True, exist_ok=True)
    return insert_schedule(source, str(destination_root), cron_expression)
