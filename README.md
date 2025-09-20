# BackupWatcher

BackupWatcher is a lightweight, cross-platform Python utility that monitors a given directory (and its subdirectories) for new files.  
Whenever a new file is detected, BackupWatcher updates a tracking log (`file_names.csv`) and automatically launches your backup drive, sync client, or external application. This saves you time from having to manually ensure whether a new file is added or not.

This makes it especially useful for keeping portable applications (AppImages, `.exe` files, etc.) and project folders in sync without running heavy monitoring daemons.

---

## Features

- ✅ Cross-platform (Windows, Linux, macOS)
- ✅ Tracks previously seen files using a CSV log
- ✅ Detects new files in subdirectories
- ✅ Automatically launches your backup drive or app when new files are found
- ✅ Lightweight

---

## Drawbacks

- Only detects new files by filename so if you edit an existing file, it will not re-trigger.
- If two directories contain files with the same name, only the first one will be logged.
- Best suited for triggering backups of new downloads, executables, or projects.

---

## Usage

- Change the lines of: 
```
directoryPath: str = input("Enter path for backup folders: ")
drivePath: str = input("Enter drive path: ")
```
- with the path to your folder and drive so the process can be more automated.

---

## How It Works

1. The program scans the target directory and subdirectories.  
2. It compares file names against those recorded in `file_names.csv`.  
3. If new files are found, they are appended to the CSV.  
4. Your backup application (e.g., Nextcloud, external drive software, AppImage, `.exe`) is launched.  

---

## Requirements

- Python 3.10+
- `startfile` package (cross-platform replacement for `os.startfile`)

Install `startfile` with:

```bash
pip install startfile
