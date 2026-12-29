
import os
import sys
import csv
from datetime import datetime

# Allow importing other project modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from change_detector import detect_changes


PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LOG_DIR = os.path.join(PROJECT_DIR, "logs")

CSV_FILE = os.path.join(LOG_DIR, "registry_changes.csv")


def save_alerts(changes):
    """Save detected registry changes to a CSV file."""

    os.makedirs(LOG_DIR, exist_ok=True)

    if not changes:
        print("[INFO] No changes to log.")
        return

    file_exists = os.path.exists(CSV_FILE)

    fieldnames = [
        "timestamp",
        "location",
        "value_name",
        "change_type",
        "old_value",
        "new_value"
    ]

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists or os.path.getsize(CSV_FILE) == 0:
            writer.writeheader()

        for change in changes:

            log_entry = {
                "timestamp": datetime.now().isoformat(),
                "location": change["location"],
                "value_name": change["value_name"],
                "change_type": change["change_type"],
                "old_value": change["old_value"],
                "new_value": change["new_value"]
            }

            writer.writerow(log_entry)

    print(f"[SUCCESS] {len(changes)} alert(s) saved.")
    print(f"[INFO] Log file: {CSV_FILE}")


if __name__ == "__main__":

    print("=" * 60)
    print("WINDOWS REGISTRY ALERT LOGGER")
    print("=" * 60)

    detected_changes = detect_changes()

    if detected_changes:

        for change in detected_changes:
            print(
                f"[ALERT] {change['change_type']}: "
                f"{change['value_name']}"
            )

        save_alerts(detected_changes)

    else:
        print("[INFO] No registry changes detected.")