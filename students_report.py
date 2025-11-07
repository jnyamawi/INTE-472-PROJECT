
# students_report.py
"""
Reads students.json, computes averages, writes report.csv sorted by average desc.
"""
import json
import csv
from statistics import mean

INPUT_JSON = "students.json"
OUTPUT_CSV = "report.csv"

def load_students():
    try:
        with open(INPUT_JSON, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        print(f"Input file '{INPUT_JSON}' not found. Please provide the file and try again.")
        return None
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON: {e}")
        return None

def compute_and_write(data):
    if data is None:
        return
    results = []
    for entry in data:
        sid = entry.get("id", "")
        name = entry.get("name", "")
        scores = entry.get("scores", [])
        try:
            if scores:
                avg = round(mean(scores), 2)
            else:
                avg = 0.0
        except Exception:
            avg = 0.0
        results.append({"id": sid, "name": name, "average": avg})
    # sort descending
    results.sort(key=lambda x: x["average"], reverse=True)
    # write csv
    with open(OUTPUT_CSV, "w", newline='', encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=["id", "name", "average"])
        writer.writeheader()
        for r in results:
            writer.writerow(r)
    print(f"Wrote report to {OUTPUT_CSV}")

if __name__ == "__main__":
    students = load_students()
    compute_and_write(students)
