
# INTE 472 - Python File Management and Data Processing Utility

This repository contains the project files for the INTE 472 assignment (Kabarak University).

## Files
- `file_manager.py` : Main script. Implements Tasks 1-6 (file creation, backup, logging, deletion, etc.).
- `students_report.py` : Data processing script. Implements Task 7 (reads `students.json`, computes averages, writes `report.csv`).
- `students.json` : Sample JSON file for testing `students_report.py`.
- `README.md` : This file.

## How to run
1. Ensure you have Python 3.7+ installed.
2. Open a terminal in the folder where you extracted the project.
3. Run the main script:
   ```bash
   python3 file_manager.py
   ```
   - The script will create a `StudentFiles` folder if it does not exist.
   - It will prompt you to enter five student names (one per line).
   - It will create `records_YYYY-MM-DD.txt`, back it up and move the backup to `StudentFiles/Archive/`.
   - It logs events to `StudentFiles/activity_log.txt`.
4. To generate the report from JSON:
   ```bash
   python3 students_report.py
   ```
   - This will read `students.json` (must be in the same folder) and create `report.csv` with columns `id,name,average` sorted by average (descending).

## Notes
- Both scripts include basic error handling and informative messages.
- Modify `students.json` to test different inputs for `students_report.py`.
