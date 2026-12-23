
import time
import psutil

# Thresholds
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 80

# Check every 60 seconds
CHECK_INTERVAL = 60


def check_system_health():
    print("\n========== SYSTEM HEALTH ==========")

    # Check CPU usage
    cpu_usage = psutil.cpu_percent(interval=1)

    # Check memory usage
    memory_usage = psutil.virtual_memory().percent

    # Check disk usage
    disk_usage = psutil.disk_usage("/").percent

    print(f"CPU Usage: {cpu_usage}%")
    print(f"Memory Usage: {memory_usage}%")
    print(f"Disk Usage: {disk_usage}%")

    # Generate alerts
    if cpu_usage > CPU_THRESHOLD:
        print("ALERT: CPU usage is above 80%!")

    if memory_usage > MEMORY_THRESHOLD:
        print("ALERT: Memory usage is above 80%!")

    if disk_usage > DISK_THRESHOLD:
        print("ALERT: Disk usage is above 80%!")

    # Display running processes
    print("\nRunning Processes:")

    for process in psutil.process_iter(["pid", "name"]):
        try:
            info = process.info
            print(f"PID: {info['pid']} | Name: {info['name']}")

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue


# Continuous monitoring
while True:
    try:
        check_system_health()

        print(
            f"\nNext check in {CHECK_INTERVAL} seconds. "
            "Press Ctrl+C to stop."
        )

        time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        print("\nHealth monitoring stopped.")
        break

