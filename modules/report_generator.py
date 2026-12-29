
import sys
import os
import json
from datetime import datetime

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from change_detector import detect_changes
from security_analyzer import analyze_changes
from config_loader import load_config


PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT_DIR = os.path.join(PROJECT_DIR, "reports")


def generate_report():
    """Generate JSON and TXT registry monitoring reports."""

    config = load_config()

    if config is None:
        print("[ERROR] Unable to load configuration.")
        return

    alerts_config = config.get("alerts", {})

    generate_json = alerts_config.get("generate_json_report", True)
    generate_text = alerts_config.get("generate_text_report", True)

    if not generate_json and not generate_text:
        print("[INFO] JSON and TXT report generation are disabled.")
        return

    os.makedirs(REPORT_DIR, exist_ok=True)

    changes = detect_changes()
    suspicious_alerts = analyze_changes(changes)

    report = {
        "report_generated": datetime.now().isoformat(),
        "total_changes": len(changes),
        "added": sum(1 for c in changes if c["change_type"] == "ADDED"),
        "modified": sum(1 for c in changes if c["change_type"] == "MODIFIED"),
        "deleted": sum(1 for c in changes if c["change_type"] == "DELETED"),
        "suspicious_changes": len(suspicious_alerts),
        "changes": changes,
        "security_alerts": suspicious_alerts
    }

    json_path = os.path.join(REPORT_DIR, "registry_security_report.json")
    txt_path = os.path.join(REPORT_DIR, "registry_security_report.txt")

    # Generate JSON report if enabled
    if generate_json:

        with open(json_path, "w", encoding="utf-8") as file:
            json.dump(report, file, indent=4)

        print("[SUCCESS] JSON report generated.")
        print(f"[INFO] JSON report: {json_path}")

    else:
        print("[INFO] JSON report generation is disabled.")

    # Generate TXT report if enabled
    if generate_text:

        with open(txt_path, "w", encoding="utf-8") as file:

            file.write("=" * 65 + "\n")
            file.write("WINDOWS REGISTRY SECURITY MONITORING REPORT\n")
            file.write("=" * 65 + "\n\n")

            file.write(f"Generated: {report['report_generated']}\n")
            file.write(f"Total Changes: {report['total_changes']}\n")
            file.write(f"Added: {report['added']}\n")
            file.write(f"Modified: {report['modified']}\n")
            file.write(f"Deleted: {report['deleted']}\n")
            file.write(f"Suspicious Changes: {report['suspicious_changes']}\n")

            file.write("\n" + "-" * 65 + "\n")
            file.write("REGISTRY CHANGE DETAILS\n")
            file.write("-" * 65 + "\n")

            if changes:

                for change in changes:
                    file.write(f"\nChange Type: {change['change_type']}\n")
                    file.write(f"Location: {change['location']}\n")
                    file.write(f"Value Name: {change['value_name']}\n")
                    file.write(f"Old Value: {change['old_value']}\n")
                    file.write(f"New Value: {change['new_value']}\n")

            else:
                file.write("\nNo registry changes detected.\n")

            file.write("\n" + "-" * 65 + "\n")
            file.write("SECURITY ANALYSIS\n")
            file.write("-" * 65 + "\n")

            if suspicious_alerts:

                for alert in suspicious_alerts:
                    file.write(f"\nRisk Level: {alert['risk_level']}\n")
                    file.write(f"Location: {alert['location']}\n")
                    file.write(f"Value Name: {alert['value_name']}\n")
                    file.write(f"Reason: {alert['reason']}\n")

            else:
                file.write("\nNo changes matched the configured suspicious patterns.\n")

        print("[SUCCESS] TXT report generated.")
        print(f"[INFO] TXT report: {txt_path}")

    else:
        print("[INFO] TXT report generation is disabled.")


if __name__ == "__main__":

    print("=" * 65)
    print("WINDOWS REGISTRY REPORT GENERATOR")
    print("=" * 65)

    generate_report()
