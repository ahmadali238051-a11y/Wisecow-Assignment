import psutil
from datetime import datetime

# Thresholds
CPU_THRESHOLD = 80  # percent
MEMORY_THRESHOLD = 80  # percent
DISK_THRESHOLD = 80  # percent

# Current timestamp
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
print(f"\n--- Log Entry at {timestamp} ---")

# Open the log file once per run
with open("health_log.txt", "a") as log_file:
    log_file.write(f"\n--- Log Entry at {timestamp} ---\n")

    # CPU Usage
    cpu_usage = psutil.cpu_percent(interval=1)
    print(f"CPU Usage: {cpu_usage}%")
    log_file.write(f"CPU Usage: {cpu_usage}%\n")
    if cpu_usage > CPU_THRESHOLD:
        print("ALERT: CPU usage exceeded threshold!")

    # Memory Usage
    memory = psutil.virtual_memory()
    print(f"Memory Usage: {memory.percent}%")
    log_file.write(f"Memory Usage: {memory.percent}%\n")
    if memory.percent > MEMORY_THRESHOLD:
        print("ALERT: Memory usage exceeded threshold!")

    # Disk Usage
    disk = psutil.disk_usage("C:/")  # Windows C: drive
    print(f"Disk Usage: {disk.percent}%")
    log_file.write(f"Disk Usage: {disk.percent}%\n")
    if disk.percent > DISK_THRESHOLD:
        print("ALERT: Disk usage exceeded threshold!")

    # Top processes by CPU
    print("Top 5 running processes by CPU usage:")
    log_file.write("Top 5 processes by CPU usage:\n")
    for proc in sorted(
        psutil.process_iter(["pid", "name", "cpu_percent"]),
        key=lambda p: p.info["cpu_percent"],
        reverse=True,
    )[:5]:
        line = f"PID: {proc.info['pid']}, Name: {proc.info['name']}, CPU: {proc.info['cpu_percent']}%"
        print(line)
        log_file.write(line + "\n")
