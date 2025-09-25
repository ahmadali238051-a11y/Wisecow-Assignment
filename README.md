# 🐮 Wisecow Assignment

This repository contains the solutions for the **DevOps Engineer Trainee assignment** at **AccuKnox**.

---

## 📂 Project Structure

Wisecow-Assignment/
├── system_monitor.py # Monitors CPU, Memory, Disk usage and running processes
├── backup_wisecow.py # Automated backup script for Wisecow folder
├── log_analyzer.py # Analyzes web server logs and generates reports
├── app_health_checker.py # Checks if the application is UP/DOWN
├── sample_logs/ # Contains sample logs for testing
└── README.md # Documentation file

---

## 📝 Objectives Completed

### 1. System Health Monitoring Script
- Monitors **CPU usage, Memory usage, Disk usage, and Running processes**.
- Logs warnings if thresholds are exceeded (e.g., memory > 80%).

### 2. Automated Backup Solution
- Creates automatic backups of the `Wisecow` project folder.
- Stores backups in `C:\Backups\Wisecow\` with timestamps.
- Can be automated using **Task Scheduler / Cron**.

### 3. Log File Analyzer
- Analyzes web server logs.
- Reports:
  - Number of **404 errors**
  - **Most requested pages**
  - **Top requesting IPs**
- Output saved in `log_analysis_report.txt`.

### 4. Application Health Checker
- Checks if the application is **UP/DOWN** using **HTTP status codes**.
- Logs results with timestamps into `app_health_log.txt`.

---

## 🚀 How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/ahmadali238051-a11y/Wisecow-Assignment.git 
   cd Wisecow-Assignment
   python system_monitor.py
    python backup_wisecow.py
    python log_analyzer.py
    python app_health_checker.py

