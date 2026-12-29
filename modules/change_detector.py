
import sys
import os

# Allow importing modules from the project folder
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from registry_reader import collect_registry_data
from baseline_manager import load_baseline


def detect_changes():
    """Compare current registry data with the saved baseline."""

    baseline = load_baseline()

    if baseline is None:
        print("[ERROR] Create a baseline before detecting changes.")
        return []

    current_data = collect_registry_data()["registry_data"]
    baseline_data = baseline["registry_data"]

    changes = []

    for location in baseline_data:

        old_values = baseline_data.get(location, {})
        new_values = current_data.get(location, {})

        # Detect new and modified values
        for value_name, new_details in new_values.items():

            if value_name not in old_values:

                changes.append({
                    "location": location,
                    "value_name": value_name,
                    "change_type": "ADDED",
                    "old_value": None,
                    "new_value": new_details["value"]
                })

            elif old_values[value_name]["value"] != new_details["value"]:

                changes.append({
                    "location": location,
                    "value_name": value_name,
                    "change_type": "MODIFIED",
                    "old_value": old_values[value_name]["value"],
                    "new_value": new_details["value"]
                })

        # Detect deleted values
        for value_name, old_details in old_values.items():

            if value_name not in new_values:

                changes.append({
                    "location": location,
                    "value_name": value_name,
                    "change_type": "DELETED",
                    "old_value": old_details["value"],
                    "new_value": None
                })

    return changes


if __name__ == "__main__":

    print("=" * 60)
    print("WINDOWS REGISTRY CHANGE DETECTOR")
    print("=" * 60)

    detected_changes = detect_changes()

    if detected_changes:

        print(f"\n[ALERT] {len(detected_changes)} registry change(s) detected!")

        for change in detected_changes:

            print("\nChange Type:", change["change_type"])
            print("Location:", change["location"])
            print("Value Name:", change["value_name"])
            print("Old Value:", change["old_value"])
            print("New Value:", change["new_value"])

    else:
        print("\n[INFO] No registry changes detected.")
