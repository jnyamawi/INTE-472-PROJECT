
# file_manager.py
"""
Python File Management and Data Processing Utility
Implements Tasks 1-6 of the INTE 472 assignment.
"""
import os
import sys
import shutil
from datetime import datetime
import time

BASE_FOLDER = "StudentFiles"
LOG_FILE = "activity_log.txt"

def init_project():
    try:
        if not os.path.isdir(BASE_FOLDER):
            os.mkdir(BASE_FOLDER)
            print(f"Created folder: {os.path.abspath(BASE_FOLDER)}")
        else:
            print(f"Folder already exists: {os.path.abspath(BASE_FOLDER)}")
    except Exception as e:
        print(f"Error creating folder {BASE_FOLDER}: {e}")
        sys.exit(1)

def create_records_file():
    today = datetime.now().date().isoformat()
    filename = f"records_{today}.txt"
    filepath = os.path.join(BASE_FOLDER, filename)
    try:
        print("Enter five student names (press Enter after each):")
        names = []
        for i in range(5):
            name = input(f"  Student {i+1}: ").strip()
            if not name:
                name = f"Student_{i+1}"
            names.append(name)
        with open(filepath, "w", encoding="utf-8") as f:
            for n in names:
                f.write(n + "\\n")
        created_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"File '{filename}' created at {created_time}")
        return filename
    except Exception as e:
        log_event(f"Error creating records file: {e}", error=True)
        print(f"Failed to create file: {e}")
        return None

def read_and_info(filename):
    filepath = os.path.join(BASE_FOLDER, filename)
    try:
        print("\\n--- File Contents ---")
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        print(content.rstrip())
        size = os.path.getsize(filepath)
        mtime = datetime.fromtimestamp(os.path.getmtime(filepath)).strftime("%Y-%m-%d %H:%M:%S")
        print(f"Size: {size} bytes")
        print(f"Last modified: {mtime}")
    except Exception as e:
        log_event(f"Error reading file {filename}: {e}", error=True)
        print(f"Error reading file: {e}")

def backup_and_archive(filename):
    src = os.path.join(BASE_FOLDER, filename)
    today = datetime.now().date().isoformat()
    backup_name = f"backup_{filename}"
    backup_path = os.path.join(BASE_FOLDER, backup_name)
    archive_folder = os.path.join(BASE_FOLDER, "Archive")
    try:
        shutil.copy(src, backup_path)
        if not os.path.isdir(archive_folder):
            os.mkdir(archive_folder)
        moved_path = shutil.move(backup_path, os.path.join(archive_folder, backup_name))
        # list files in archive
        files = os.listdir(archive_folder)
        print(f"Files in Archive: {files}")
        return True
    except Exception as e:
        log_event(f"Error during backup/archive: {e}", error=True)
        print(f"Backup/archive failed: {e}")
        return False

def log_event(message, error=False):
    try:
        os.makedirs(BASE_FOLDER, exist_ok=True)
        log_path = os.path.join(BASE_FOLDER, LOG_FILE)
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"[{stamp}] {message}\\n"
        with open(log_path, "a", encoding="utf-8") as lf:
            lf.write(entry)
    except Exception as e:
        print(f"Failed to write to log: {e}")

def ask_delete():
    try:
        do_delete = input("Would you like to delete a file from StudentFiles? (Yes/No): ").strip().lower()
        if do_delete in ("yes", "y"):
            fn = input("Enter the exact file name to delete (e.g., records_YYYY-MM-DD.txt): ").strip()
            target = os.path.join(BASE_FOLDER, fn)
            if os.path.isfile(target):
                os.remove(target)
                log_event(f"{fn} deleted by user.")
                print(f"{fn} deleted.")
            else:
                print("File not found. No action taken.")
        # display remaining files
        remaining = os.listdir(BASE_FOLDER)
        print("\\nRemaining files/folders in StudentFiles:")
        for r in remaining:
            print(" -", r)
    except Exception as e:
        log_event(f"Error during deletion operation: {e}", error=True)
        print(f"Deletion error: {e}")

def main():
    init_project()
    filename = create_records_file()
    if not filename:
        print("Aborting due to earlier error.")
        return
    read_and_info(filename)
    ok = backup_and_archive(filename)
    if ok:
        log_event(f"{filename} created and archived successfully.")
    else:
        log_event(f"{filename} creation/archiving encountered issues.", error=True)
    ask_delete()
    print("\\nOperation complete. Check the 'StudentFiles' folder and activity_log.txt for details.")

if __name__ == "__main__":
    main()
