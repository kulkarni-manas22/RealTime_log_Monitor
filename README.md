# Real-Time Log Monitoring & Alerting System

A Python-based security monitoring tool that continuously monitors log files, parses incoming events, detects suspicious authentication activities, generates security alerts, and maintains historical detection records.

## 1. Project Overview

Security teams need to monitor system and application logs to identify suspicious activities and potential security incidents.

Manually reviewing large volumes of logs is inefficient and can result in important security events being overlooked.

This project implements a lightweight real-time log monitoring and alerting system using Python. It monitors incoming log entries, validates and parses events, applies predefined detection rules, classifies detected alerts, and generates structured reports.

The project demonstrates fundamental SOC monitoring workflows, including log collection, event parsing, detection, alert generation, reporting, and application logging.

## 2. Objectives

- Monitor log files continuously for newly appended entries.
- Parse and validate incoming log events.
- Detect suspicious authentication activities.
- Generate structured security alerts.
- Classify alerts based on severity.
- Generate TXT and JSON security reports.
- Maintain historical detection records.
- Implement application logging and basic error handling.

## 3. Features

### Real-Time Log Monitoring
- Continuously monitors a specified log file.
- Reads newly appended log entries without restarting the application.
- Processes incoming events automatically.

### Log Parsing and Validation
- Splits pipe-separated log entries into structured fields.
- Validates required fields.
- Supports an optional target resource field.
- Handles invalid log entries.

### Security Event Detection
Detects predefined suspicious authentication activities:

- Failed Login
- Account Locked

Detection rules evaluate event information and determine whether an alert should be generated.

### Severity Classification
Assigns severity levels to detected security events based on predefined detection logic.

### Alert Generation
Generates structured alert records containing relevant information such as:

- Alert type
- Severity
- Timestamp
- Username
- IP address
- Description

### Security Reporting
Generates and maintains:

- `report.txt` — Human-readable security alert report.
- `report.json` — Structured JSON security alert report.
- `detection-history.json` — Historical records of detected alerts.

### Detection History
Allows analysts to review previously detected alerts through the application menu.

### Application Logging
Uses Python's logging module to record application activities, warnings, and errors in `logs/application.log`.

## 4. Project Architecture

The application follows a modular architecture, separating monitoring, parsing, detection, and reporting responsibilities.

```text
Real_Time_Log_Monitor/
│
├── data/
│   └── sample_logs.log
│
├── logs/
│   └── application.log
│
├── reports/
│   ├── report.txt
│   ├── report.json
│   └── detection-history.json
│
├── modules/
│   ├── __init__.py
│   ├── monitor.py
│   ├── parser.py
│   ├── detector.py
│   └── reporter.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

**Note:** The files inside `logs/` and `reports/` are generated during execution. They may not exist in a fresh clone until the application runs. The `__init__.py` file should be present if your project uses the `modules` package.

### Module Responsibilities

| File | Responsibility |
|---|---|
| `main.py` | Application entry point, menu, and logging configuration. |
| `config.py` | Central configuration values and file paths. |
| `monitor.py` | Continuously monitors the log file and coordinates event processing. |
| `parser.py` | Parses and validates incoming log entries. |
| `detector.py` | Applies detection rules and generates structured alerts. |
| `reporter.py` | Generates reports and maintains detection history. |

## 5. Application Workflow

```text
        Log File
            |
            v
     Real-Time Monitor
            |
            v
       Log Parser
            |
            v
    Event Validation
            |
            v
     Detection Engine
            |
            v
     Security Alert?
            |
       Yes  |  No
            |
            v
   Severity Classification
            |
            v
     Alert Generation
            |
            v
      Alert Reporter
            |
      +-----+------+
      |     |      |
      v     v      v
     TXT   JSON  Detection
                 History
```

The application follows this processing sequence:

1. The monitoring module opens the configured log file.
2. It moves to the end of the existing file and waits for new entries.
3. Newly appended entries are read continuously.
4. The parser validates and converts each entry into structured data.
5. Valid events are passed to the detection module.
6. The detection module evaluates the event against predefined rules.
7. If a suspicious event is detected, a structured alert is generated.
8. The reporter stores the alert in TXT, JSON, and detection-history files.
9. Application activities and errors are recorded separately using Python logging.

## 6. Log Format

The application uses pipe-separated log entries.

**Format:**

```text
Timestamp|Username|Ip_address|Event|Status|Target_resource
```

The `Target_resource` field is optional.

**Example:**

```text
2026-12-18 10:15:30|admin|192.168.1.10|Failed Login|Failure|SSH
2026-12-18 10:16:10|user1|192.168.1.15|Successful Login|Success|Web Portal
2026-12-18 10:17:25|admin|192.168.1.10|Account Locked|Failure|SSH
```

## 7. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Application development |
| File Handling | Reading and monitoring log files |
| `time` | Periodic monitoring |
| `json` | Structured report generation and history storage |
| `logging` | Application activity and error logging |
| `pathlib` | File path handling |
| Git and GitHub | Version control and project hosting |

No third-party Python libraries are required.

## 8. Installation and Execution

### Prerequisites

- Python 3 installed.
- Git installed (optional, for cloning the repository).

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the Project Directory

```bash
cd Real_Time_Log_Monitor
```

### Step 3: Run the Application

```bash
python main.py
```

On systems where Python is invoked using `python3`:

```bash
python3 main.py
```

### Step 4: Use the Application Menu

The application provides the following options:

1. Start Live Monitoring
2. Review Detection History
3. Exit

Select the required option to proceed.

### Step 5: Generate New Events

While monitoring is running, append new log entries to the configured log file.

The application processes newly appended entries and generates alerts when detection rules match.

**Note:** Live monitoring runs continuously. Use `Ctrl + C` in the terminal to stop monitoring.

## 9. Generated Reports

### TXT Report

`reports/report.txt`

Contains human-readable security alert information, including alert type, severity, username, IP address, and description.

### JSON Report

`reports/report.json`

Stores structured security alert records in JSON format. Each record includes an alert ID and relevant detection information.

### Detection History

`reports/detection-history.json`

Maintains historical detection records and allows previously generated alerts to be reviewed through the application menu.

### Application Log

`logs/application.log`

Records application-level information, warnings, and errors. This is separate from the security alerts generated from monitored events.

## 10. Error Handling and Reliability

The project includes basic error handling for common application scenarios:

- Missing log files.
- Invalid log entries.
- Invalid JSON report files.
- Invalid JSON data structures.
- File reading and writing errors.

Application activities and errors are recorded using Python's logging module.

## 11. Current Limitations

- Monitors a configured local log file rather than collecting logs from multiple remote systems.
- Uses predefined detection rules rather than a configurable detection engine.
- Does not provide a graphical dashboard or web interface.
- Does not integrate with external threat intelligence services.
- Detection history is stored in local JSON files rather than a centralized database.
- The monitoring process requires manual termination through the terminal.

## 12. Future Enhancements

Potential improvements include:

- Support for multiple log sources.
- Configurable detection rules.
- Integration with threat intelligence APIs.
- IP reputation enrichment.
- Detection history filtering and analysis.
- Centralized database storage.
- Dashboard and API integration.
- Integration with a Mini SIEM architecture.

## 13. Learning Outcomes

Through this project, the following concepts were implemented and practiced:

- Real-time file monitoring.
- Log parsing and validation.
- Security event detection.
- Rule-based alert generation.
- Severity classification.
- TXT and JSON report generation.
- Detection history management.
- Python exception handling.
- Python application logging.
- Modular application architecture.
- Basic SOC monitoring workflows.

## 14. Project Relevance to SOC Operations

In a Security Operations Center, analysts monitor logs from systems, applications, authentication services, and network devices to identify suspicious activities.

This project demonstrates a simplified version of that workflow by continuously processing log events, identifying suspicious authentication behavior, generating alerts, and maintaining detection records.

It provides a foundation for the next project, **Mini SIEM**, where multiple log sources, event correlation, and more advanced detection capabilities will be introduced.

---

**Project Category:** Cybersecurity | Security Operations | SOC Automation  
**Language:** Python  
**Project Version:** V1  
**Status:** Completed