
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from change_detector import detect_changes


REGISTRY_PATHS = {
    "CURRENT_USER_RUN":
        r"HKCU\Software\Microsoft\Windows\CurrentVersion\Run",
    "CURRENT_USER_RUNONCE":
        r"HKCU\Software\Microsoft\Windows\CurrentVersion\RunOnce",
    "LOCAL_MACHINE_RUN":
        r"HKLM\Software\Microsoft\Windows\CurrentVersion\Run",
    "LOCAL_MACHINE_RUNONCE":
        r"HKLM\Software\Microsoft\Windows\CurrentVersion\RunOnce",
    "TEST_REGISTRY":
        r"HKCU\Software\RegistryMonitorTest"
}

SUSPICIOUS_VALUE_NAMES = [
    "DisableAntiSpyware",
    "DisableRealtimeMonitoring",
    "DisableFirewall",
    "EnableLUA",
    "Shell",
    "Userinit",
    "DisableTaskMgr",
    "DisableRegistryTools"
]

SENSITIVE_KEY_PATTERNS = [
    r"policies\system",
    r"policies\explorer",
    r"windows defender",
    r"firewallpolicy",
    r"windows nt\currentversion\winlogon"
]

STARTUP_LOCATIONS = [
    "CURRENT_USER_RUN",
    "CURRENT_USER_RUNONCE",
    "LOCAL_MACHINE_RUN",
    "LOCAL_MACHINE_RUNONCE"
]


def analyze_changes(changes):

    alerts = []

    for change in changes:

        location = change["location"]
        value_name = change["value_name"]

        actual_path = REGISTRY_PATHS.get(location, location)

        reasons = []
        risk_level = "LOW"

        # Check sensitive registry locations
        for pattern in SENSITIVE_KEY_PATTERNS:

            if pattern.lower() in actual_path.lower():

                reasons.append("Sensitive registry location modified")
                risk_level = "HIGH"
                break

        # Check sensitive registry value names
        if value_name.lower() in [
            name.lower() for name in SUSPICIOUS_VALUE_NAMES
        ]:

            reasons.append("Sensitive security setting modified")
            risk_level = "HIGH"

        # Check Windows startup modifications
        if location in STARTUP_LOCATIONS:

            reasons.append("Windows startup entry changed")

            if risk_level != "HIGH":
                risk_level = "MEDIUM"

        if not reasons:
            reasons.append("Ordinary registry modification")

        alert = change.copy()
        alert["risk_level"] = risk_level
        alert["reason"] = "; ".join(reasons)

        alerts.append(alert)

    return alerts


if __name__ == "__main__":

    print("=" * 60)
    print("WINDOWS REGISTRY SECURITY ANALYZER")
    print("=" * 60)

    changes = detect_changes()

    if not changes:

        print("\n[INFO] No registry changes detected.")

    else:

        alerts = analyze_changes(changes)

        print(f"\n[INFO] Analyzed {len(alerts)} registry change(s).")

        for alert in alerts:

            print("\nRisk Level:", alert["risk_level"])
            print("Location:", alert["location"])
            print("Value Name:", alert["value_name"])
            print("Reason:", alert["reason"])
            print("Old Value:", alert["old_value"])
            print("New Value:", alert["new_value"])

