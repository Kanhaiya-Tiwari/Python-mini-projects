import psutil
import logging
import time
from datetime import datetime

# Logging setup
logging.basicConfig(
    filename="monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Thresholds (customizable)
CPU_THRESHOLD = 80
MEM_THRESHOLD = 75
DISK_THRESHOLD = 85


def check_metrics():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    logging.info(f"CPU: {cpu}% | Memory: {memory}% | Disk: {disk}%")

    if cpu > CPU_THRESHOLD:
        logging.warning(f"High CPU Usage: {cpu}%")

    if memory > MEM_THRESHOLD:
        logging.warning(f"High Memory Usage: {memory}%")

    if disk > DISK_THRESHOLD:
        logging.warning(f"High Disk Usage: {disk}%")


def main():
    logging.info("Monitoring started")

    while True:
        check_metrics()
        time.sleep(10)  # Check every 10 seconds


if __name__ == "__main__":
    main()
