# System Architecture – Windows Registry Change Monitoring System

## 1. Introduction

The system follows a modular architecture in which each Python module performs a specific task. The modules work together to read Windows Registry information, detect changes, analyze security risks, and generate reports.

## 2. Architecture Components

| Component | Responsibility |
|---|---|
| main.py | Starts the application and displays the menu |
| config_loader.py | Loads configuration settings |
| registry_reader.py | Reads selected Windows Registry locations |
| baseline_manager.py | Creates and loads the registry baseline |
| monitor_state.py | Saves and loads monitoring snapshots |
| change_detector.py | Detects added, modified, and deleted values |
| alert_logger.py | Records detected changes in CSV |
| security_analyzer.py | Evaluates changes and assigns risk levels |
| monitor.py | Performs continuous monitoring |
| report_generator.py | Generates JSON and TXT reports |

## 3. System Workflow

1. The user starts the application through `main.py`.
2. The application loads settings from `config.json`.
3. The registry reader collects values from enabled registry locations.
4. The baseline manager stores an initial reference snapshot.
5. The monitoring module periodically collects new snapshots.
6. The change detection logic compares snapshots.
7. Detected changes are recorded in the CSV log.
8. The security analyzer evaluates changes against configured patterns.
9. The report generator creates JSON and TXT reports when configured.

## 4. Data Storage

The system uses the following storage locations:

- `baseline/`: Stores the original baseline and latest monitoring state.
- `config/`: Stores monitoring configuration.
- `logs/`: Stores CSV change logs.
- `reports/`: Stores generated security reports.

## 5. Conclusion

The modular architecture makes the system easier to maintain, understand, and extend. Each module has a defined responsibility, allowing monitoring, detection, logging, analysis, and reporting to work together.