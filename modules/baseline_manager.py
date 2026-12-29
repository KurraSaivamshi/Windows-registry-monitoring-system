
import json
import os
from datetime import datetime

from registry_reader import collect_registry_data


BASELINE_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "baseline"
)

BASELINE_FILE = os.path.join(
    BASELINE_DIR,
    "registry_baseline.json"
)


def create_baseline():
    """Collect and save the current registry state."""

    os.makedirs(BASELINE_DIR, exist_ok=True)

    registry_snapshot = collect_registry_data()

    baseline_data = {
        "created_at": datetime.now().isoformat(),
        "registry_data": registry_snapshot["registry_data"]
    }

    with open(BASELINE_FILE, "w", encoding="utf-8") as file:
        json.dump(baseline_data, file, indent=4)

    print("[SUCCESS] Registry baseline created.")
    print(f"[INFO] Saved location: {BASELINE_FILE}")


def load_baseline():
    """Load an existing registry baseline."""

    if not os.path.exists(BASELINE_FILE):
        print("[WARNING] No baseline file found.")
        return None

    with open(BASELINE_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


if __name__ == "__main__":
    create_baseline()
