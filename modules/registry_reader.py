
import winreg
import os
from datetime import datetime

from config_loader import load_config


REGISTRY_PATHS = {
    "CURRENT_USER_RUN": (
        winreg.HKEY_CURRENT_USER,
        r"Software\Microsoft\Windows\CurrentVersion\Run"
    ),
    "CURRENT_USER_RUNONCE": (
        winreg.HKEY_CURRENT_USER,
        r"Software\Microsoft\Windows\CurrentVersion\RunOnce"
    ),
    "LOCAL_MACHINE_RUN": (
        winreg.HKEY_LOCAL_MACHINE,
        r"Software\Microsoft\Windows\CurrentVersion\Run"
    ),
    "LOCAL_MACHINE_RUNONCE": (
        winreg.HKEY_LOCAL_MACHINE,
        r"Software\Microsoft\Windows\CurrentVersion\RunOnce"
    ),
    "TEST_REGISTRY": (
        winreg.HKEY_CURRENT_USER,
        r"Software\RegistryMonitorTest"
    )
}


_CONFIG = None
_CONFIG_LOADED = False


def get_registry_config():

    global _CONFIG
    global _CONFIG_LOADED

    if not _CONFIG_LOADED:
        _CONFIG = load_config()
        _CONFIG_LOADED = True

    if _CONFIG is None:
        return {}

    return _CONFIG.get("registry", {})


def get_enabled_registry_paths():

    settings = get_registry_config()

    enabled_paths = {}

    if settings.get("monitor_current_user", True):

        if settings.get("monitor_run_keys", True):
            enabled_paths["CURRENT_USER_RUN"] = REGISTRY_PATHS["CURRENT_USER_RUN"]

        if settings.get("monitor_runonce_keys", True):
            enabled_paths["CURRENT_USER_RUNONCE"] = REGISTRY_PATHS["CURRENT_USER_RUNONCE"]

    if settings.get("monitor_local_machine", True):

        if settings.get("monitor_run_keys", True):
            enabled_paths["LOCAL_MACHINE_RUN"] = REGISTRY_PATHS["LOCAL_MACHINE_RUN"]

        if settings.get("monitor_runonce_keys", True):
            enabled_paths["LOCAL_MACHINE_RUNONCE"] = REGISTRY_PATHS["LOCAL_MACHINE_RUNONCE"]

    if settings.get("monitor_test_key", True):
        enabled_paths["TEST_REGISTRY"] = REGISTRY_PATHS["TEST_REGISTRY"]

    return enabled_paths


def read_registry_key(root_key, sub_key):

    registry_data = {}

    try:

        with winreg.OpenKey(root_key, sub_key) as key:

            value_count = winreg.QueryInfoKey(key)[1]

            for index in range(value_count):

                name, value, value_type = winreg.EnumValue(key, index)

                registry_data[name] = {
                    "value": str(value),
                    "type": value_type
                }

    except FileNotFoundError:
        pass

    except PermissionError:
        print(f"[WARNING] Permission denied: {sub_key}")

    except OSError as error:
        print(f"[ERROR] {sub_key}: {error}")

    return registry_data


def collect_registry_data():

    collected_data = {}

    enabled_paths = get_enabled_registry_paths()

    for name, (root_key, sub_key) in enabled_paths.items():

        collected_data[name] = read_registry_key(root_key, sub_key)

    return {
        "timestamp": datetime.now().isoformat(),
        "registry_data": collected_data
    }


if __name__ == "__main__":

    print("=" * 60)
    print("WINDOWS REGISTRY READER")
    print("=" * 60)

    results = collect_registry_data()

    for key_name, values in results["registry_data"].items():

        print(f"\nRegistry Location: {key_name}")

        if values:

            for value_name, details in values.items():

                print(f"  Name: {value_name}")
                print(f"  Value: {details['value']}")

        else:

            print("  No values found.")

    print("\nRegistry reading completed.")

