
import json
import os

PROJECT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

CONFIG_FILE = os.path.join(
    PROJECT_DIR,
    "config",
    "config.json"
)


def load_config():

    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as file:
            config = json.load(file)

        print("[SUCCESS] Configuration loaded.")
        return config

    except FileNotFoundError:
        print("[ERROR] Configuration file not found.")
        return None

    except json.JSONDecodeError as error:
        print("[ERROR] Invalid JSON configuration:", error)
        return None


if __name__ == "__main__":

    configuration = load_config()

    if configuration:
        print("\nMonitoring Configuration:")
        print(json.dumps(configuration, indent=4))