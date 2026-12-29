
import os
import sys

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
MODULE_DIR = os.path.join(PROJECT_DIR, "modules")

sys.path.append(MODULE_DIR)

from baseline_manager import create_baseline
from monitor import start_monitoring
from report_generator import generate_report


def display_menu():

    print("\n" + "=" * 60)
    print(" WINDOWS REGISTRY CHANGE MONITORING SYSTEM")
    print("=" * 60)

    print("1. Create Registry Baseline")
    print("2. Start Continuous Monitoring")
    print("3. Generate Security Report")
    print("4. Exit")

    print("=" * 60)


def main():

    while True:

        display_menu()

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":

            print("\n[INFO] Creating registry baseline...")
            create_baseline()

        elif choice == "2":

            print("\n[INFO] Starting continuous monitoring...")
            start_monitoring()

        elif choice == "3":

            print("\n[INFO] Generating security report...")
            generate_report()

        elif choice == "4":

            print("\n[INFO] Exiting application.")
            break

        else:

            print("\n[ERROR] Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()
