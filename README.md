# Teyzix Core Internship (June Batch)

## Automated Data Backup & Recovery Management System

### Task Information
- Task Title: Automated Data Backup & Recovery Management System
- Task ID: PY-2
- Domain: Python Development
- Assigned Date: 20th June 2026
- Submission Deadline: 29th June 2026

## Overview
This project implements a Python-based backup management system that automates file and directory backups, stores backup metadata, monitors backup health, and supports recovery of previous backup versions.

## Features
- Manual backups for files and folders
- Scheduled backups using APScheduler
- Backup metadata stored in SQLite
- Backup history and status reporting
- Restore from previous backup versions
- Backup integrity verification using SHA-256 checksums
- CLI interface for managing backups and recovery
- Logging for backup and recovery events

## Technology Stack
- Python 3.11+
- SQLite for metadata storage
- APScheduler for scheduling
- Python Standard Library for filesystem operations and checksums

## Project Structure
- `src/teyzix_backup/` - core application package
- `src/teyzix_backup/cli.py` - command-line interface
- `src/teyzix_backup/backup_manager.py` - backup and recovery logic
- `src/teyzix_backup/scheduler.py` - scheduling support
- `src/teyzix_backup/db.py` - SQLite metadata management
- `src/teyzix_backup/logger.py` - logging configuration
- `src/teyzix_backup/config.py` - configuration handling
- `backup_storage/` - default backup destination (created on first run)
- `logs/` - application logs

## Quick Start

1. Create and activate a Python environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Initialize the system

```powershell
python -m teyzix_backup init
```

3. Create a manual backup

```powershell
python -m teyzix_backup backup --source "C:\path\to\data" --destination "backup_storage"
```

4. View backup history

```powershell
python -m teyzix_backup history
```

5. Restore a backup version

```powershell
python -m teyzix_backup restore --backup-id 1 --target "C:\restore\path"
```

6. Schedule a backup

```powershell
python -m teyzix_backup schedule --source "C:\path\to\data" --destination "backup_storage" --cron "0 2 * * *"
```

## Commands
- `init` - initialize the backup system and create metadata storage
- `backup` - run a manual backup
- `history` - display past backups
- `restore` - restore a backup version
- `schedule` - create a recurring backup schedule
- `preview` - preview available backups
- `status` - show last backup and health summary
- `config` - update or show current configuration

## Notes
- Backups are stored under the configured destination directory in timestamped folders.
- Backup metadata and logs are stored in the `data/` folder.
- The system verifies backup integrity through file checksums.

## License
This project is created for the Teyzix Core Internship challenge and may be adapted for learning and evaluation.
