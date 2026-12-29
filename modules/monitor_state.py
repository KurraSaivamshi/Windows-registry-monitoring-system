
import os
import json
from datetime import datetime

from registry_reader import collect_registry_data


PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STATE_DIR = os.path.join(PROJECT_DIR, "baseline")

STATE_FILE = os.path.join(STATE_DIR, "monitor_state.json")


def load_monitor_state():
    """Load the previous monitoring snapshot."""

    if not os.path.exists(STATE_FILE):
        return None

    with open(STATE_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_monitor_state(registry_data):
    """Save the latest registry snapshot."""

    os.makedirs(STATE_DIR, exist_ok=True)

    state = {
        "updated_at": datetime.now().isoformat(),
        "registry_data": registry_data
    }

    with open(STATE_FILE, "w", encoding="utf-8") as file:
        json.dump(state, file, indent=4)

    print("[INFO] Monitoring snapshot updated.")


if __name__ == "__main__":

    current_data = collect_registry_data()["registry_data"]

    save_monitor_state(current_data)

    print("[SUCCESS] Monitoring state initialized.")
