
import sys
import os
import time

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from registry_reader import collect_registry_data
from monitor_state import load_monitor_state, save_monitor_state
from alert_logger import save_alerts
from security_analyzer import analyze_changes
from report_generator import generate_report
from config_loader import load_config


def compare_snapshots(old_data, new_data):
    """Compare two registry snapshots."""

    changes = []

    for location in set(old_data) | set(new_data):

        old_values = old_data.get(location, {})
        new_values = new_data.get(location, {})

        for name, details in new_values.items():

            if name not in old_values:

                changes.append({
                    "location": location,
                    "value_name": name,
                    "change_type": "ADDED",
                    "old_value": None,
                    "new_value": details["value"]
                })

            elif old_values[name]["value"] != details["value"]:

                changes.append({
                    "location": location,
                    "value_name": name,
                    "change_type": "MODIFIED",
                    "old_value": old_values[name]["value"],
                    "new_value": details["value"]
                })

        for name, details in old_values.items():

            if name not in new_values:

                changes.append({
                    "location": location,
                    "value_name": name,
                    "change_type": "DELETED",
                    "old_value": details["value"],
                    "new_value": None
                })

    return changes


def start_monitoring():

    config = load_config()

    if config is None:
        print("[ERROR] Unable to load configuration.")
        return

    interval = config.get("monitoring", {}).get("interval_seconds", 30)

    enable_csv_logging = config.get("alerts", {}).get("enable_csv_logging", True)

    enable_security_analysis = config.get("alerts", {}).get("enable_security_analysis", True)

    if not isinstance(interval, int) or isinstance(interval, bool) or interval < 1:
        print("[ERROR] Invalid monitoring interval.")
        return

    print("=" * 60)
    print("WINDOWS REGISTRY CONTINUOUS MONITOR")
    print("=" * 60)

    previous_state = load_monitor_state()

    if previous_state is None:

        initial_data = collect_registry_data()["registry_data"]
        save_monitor_state(initial_data)

        previous_data = initial_data

        print("[INFO] Initial monitoring snapshot created.")

    else:

        previous_data = previous_state["registry_data"]

        print("[INFO] Previous monitoring snapshot loaded.")

    print(f"[INFO] Monitoring interval: {interval} seconds")
    print("[INFO] Press Ctrl + C to stop.")

    try:

        while True:

            time.sleep(interval)

            print("\n[INFO] Checking registry changes...")

            current_data = collect_registry_data()["registry_data"]

            changes = compare_snapshots(previous_data, current_data)

            if changes:

                print(f"[ALERT] {len(changes)} change(s) detected.")

                if enable_csv_logging:
                    save_alerts(changes)
                else:
                    print("[INFO] CSV alert logging is disabled.")

                if enable_security_analysis:
                    suspicious = analyze_changes(changes)
                else:
                    suspicious = []
                    print("[INFO] Security analysis is disabled.")

                if suspicious:

                    for alert in suspicious:

                        print(
                            f"[WARNING] {alert['risk_level']}: "
                            f"{alert['value_name']} - {alert['reason']}"
                        )

                elif enable_security_analysis:

                    print("[INFO] No configured suspicious patterns matched.")

            else:

                print("[INFO] No registry changes detected.")

            # Update snapshot after processing changes
            save_monitor_state(current_data)

            previous_data = current_data

            if changes:
                generate_report()

    except KeyboardInterrupt:

        print("\n[INFO] Monitoring stopped.")
        print("[INFO] Session ended.")


if __name__ == "__main__":
    start_monitoring()
