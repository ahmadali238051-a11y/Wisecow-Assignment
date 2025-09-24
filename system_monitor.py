import psutil
import datetime

# Thresholds
CPU_THRESHOLD = 80  # in %
MEMORY_THRESHOLD = 80  # in %
DISK_THRESHOLD = 90  # in %

# Log file
log_file = "system_health_log.txt"

def log_message(message):
    with open(log_file, "a") as f:
        f.write(f"{datetime.datetime.now()} - {message}\n")
    print(message)

def check_system_health():
    # CPU Usage
    cpu_usage = psutil.cpu_percent(interval=1)
    if cpu_usage > CPU_THRESHOLD:
        log_message(f"ALERT: High CPU Usage - {cpu_usage}%")
    else:
        log_message(f"CPU Usage: {cpu_usage}%")

    # Memory Usage
    memory = psutil.virtual_memory()
    if memory.percent > MEMORY_THRESHOLD:
        log_message(f"ALERT: High Memory Usage - {memory.percent}%")
    else:
        log_message(f"Memory Usage: {memory.percent}%")

    # Disk Usage (C drive for Windows, / for Linux)
    disk = psutil.disk_usage('C:\\' if psutil.WINDOWS else '/')
    if disk.percent > DISK_THRESHOLD:
        log_message(f"ALERT: High Disk Usage - {disk.percent}%")
    else:
        log_message(f"Disk Usage: {disk.percent}%")

    # Running Processes count
    processes = len(psutil.pids())
    log_message(f"Running Processes: {processes}")

if __name__ == "__main__":
    check_system_health()
