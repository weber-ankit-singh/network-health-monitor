# network-health-monitor# Proactive Network Health Monitor

## Problem Statement
In enterprise IT support, waiting for users to report that a service is down is reactive and inefficient. This tool allows IT teams to be **proactive** by constantly monitoring the availability of critical infrastructure, identifying whether a failure is due to a server-side application crash (500 error) or a complete network/DNS connection loss.

## Technical Overview
This Python-based diagnostic tool systematically queries a list of URLs and analyzes their HTTP responses. It utilizes `try/except` exception handling to distinguish between different types of failure, preventing the script from crashing during live outages.

![Architecture Diagram](network_workflow.png)

## Core Features
* **Proactive Monitoring:** Instantly reports if a server is UP or DOWN.
* **Intelligent Error Handling:** Uses `HTTPError` and `URLError` exceptions to differentiate between application bugs and network failures.
* **System Stability:** The script is designed to handle errors gracefully, ensuring it checks all servers in the list even if one or more are unreachable.

## Technical Stack
* **Language:** Python 3.x
* **Core Modules:** `urllib.request`, `urllib.error`
* **Compatibility:** Cross-platform (Windows/Linux/macOS)

## Setup & Execution
1. Ensure you have Python 3.x installed.
2. Clone this repository: `git clone [https://github.com/weber-ankit-singh/network-health-monitor]`
3. Navigate to the project directory in your terminal/command prompt.
4. Run the script: `python health_monitor.py`

## Use Case
Ideal for IT Operations interns to set up as a scheduled task (Cron/Task Scheduler) to generate automated daily reports on service availability for internal stakeholders.
