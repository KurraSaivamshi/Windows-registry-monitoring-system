# Windows Registry Change Monitoring System

## 1. Project Overview

The Windows Registry Change Monitoring System is a Python-based cybersecurity tool designed to monitor important Windows Registry locations and detect suspicious or unauthorized modifications.

The system monitors Windows startup registry keys, maintains a baseline of registry values, detects changes, logs alerts, and generates security reports.

## 2. Project Objectives

- Monitor important Windows Registry locations.
- Detect added, modified, and deleted registry values.
- Create and maintain a registry baseline.
- Identify potentially suspicious registry modifications.
- Record detected changes with timestamps.
- Generate CSV, JSON, and TXT reports.
- Support continuous registry monitoring.
- Allow monitoring settings to be managed through a configuration file.

## 3. Technologies Used

- Python 3
- Visual Studio Code
- Windows Registry (`winreg`)
- JSON
- CSV
- PowerShell

## 4. Project Structure

```text
windows_registry_monitoring_system/
│
├── main.py
├── README.md
│
├── baseline/
│   ├── registry_baseline.json
│   └── monitor_state.json
│
├── config/
│   └── config.json
│
├── logs/
│   └── registry_changes.csv
│
├── reports/
│   ├── registry_security_report.json
│   └── registry_security_report.txt
│
└── modules/
    ├── registry_reader.py
    ├── baseline_manager.py
    ├── change_detector.py
    ├── alert_logger.py
    ├── security_analyzer.py
    ├── report_generator.py
    ├── monitor_state.py
    ├── monitor.py
    └── config_loader.py
```

## 5. Main Features

### Registry Monitoring
Monitors selected Windows Registry locations, including Run and RunOnce keys for the current user and local machine.

### Baseline Management
Creates a reference snapshot of registry values to identify future changes.

### Change Detection
Identifies three types of registry changes:
- ADDED
- MODIFIED
- DELETED

### Security Analysis
Checks detected changes against configured suspicious registry patterns and assigns risk levels.

### Alert Logging
Stores registry change information in a CSV file, including timestamps and old and new values.

### Report Generation
Generates JSON and TXT security reports based on detected registry changes.

### Continuous Monitoring
Periodically checks selected registry locations using the configured monitoring interval.

## 6. Installation and Execution

### Requirements

- Windows operating system
- Python 3 installed
- Visual Studio Code

### Run the Application

Open PowerShell in the project directory and execute:

```powershell
python main.py
```

### Application Menu

1. Create Registry Baseline
2. Start Continuous Monitoring
3. Generate Security Report
4. Exit

## 7. Configuration

The `config/config.json` file controls monitoring settings, registry locations, alert logging, security analysis, and report generation.

The monitoring interval can be adjusted using:

```json
"interval_seconds": 10
```

## 8. Security and Safety

The application is designed to read and monitor registry information. It does not intentionally modify Windows security settings.

Testing should be performed using a dedicated test registry key rather than changing actual Windows Defender, Firewall, or UAC settings.

## 9. Expected Output

The application can display:
- Registry locations and their values.
- Baseline creation status.
- Detected registry changes.
- Security risk alerts.
- Report generation status.
- Continuous monitoring status.

## 10. Conclusion

The Windows Registry Change Monitoring System provides a practical approach to identifying registry modifications that may affect Windows startup behavior or security configuration.

It demonstrates the use of Python for registry monitoring, change detection, security analysis, logging, and report generation.