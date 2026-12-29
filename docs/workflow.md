# Workflow Diagram – Windows Registry Change Monitoring System

## 1. System Workflow

The following diagram illustrates how the application operates from startup to report generation.

```mermaid
flowchart TD
    A([Start Application]) --> B[main.py]
    B --> C[Load Configuration]
    C --> D[Read Windows Registry]
    D --> E{Create Baseline?}
    E -->|Yes| F[Save Registry Baseline]
    E -->|No| G[Load Previous Snapshot]
    F --> G
    G --> H[Collect Current Registry Data]
    H --> I[Compare Registry Snapshots]
    I --> J{Changes Detected?}
    J -->|No| K[Wait for Monitoring Interval]
    K --> H
    J -->|Yes| L[Log Changes in CSV]
    L --> M[Perform Security Analysis]
    M --> N[Generate JSON and TXT Reports]
    N --> O[Update Monitoring Snapshot]
    O --> K
```

## 2. Workflow Explanation

1. The application starts through `main.py`.
2. Configuration settings are loaded.
3. Selected registry locations are read.
4. A baseline is created or an existing monitoring snapshot is loaded.
5. Current registry values are collected.
6. The system compares the previous and current snapshots.
7. If changes are detected, alerts are logged.
8. The security analyzer checks the changes.
9. Reports are generated according to configuration settings.
10. The monitoring snapshot is updated and the process repeats.

## 3. Conclusion

The workflow demonstrates the complete monitoring process, from collecting registry information to identifying changes and generating security reports.