import requests
import time
import logging
from datetime import datetime

# Logging setup
logging.basicConfig(
    filename="uptime.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

URL = "https://example.com"
CHECK_INTERVAL = 60  # seconds
TIMEOUT = 5  # seconds


def check_website():
    try:
        start_time = time.time()

        response = requests.get(URL, timeout=TIMEOUT)

        response_time = round(time.time() - start_time, 2)

        if response.status_code == 200:
            logging.info(f"UP | Status: {response.status_code} | Response: {response_time}s")
            print(f"UP ({response_time}s)")
        else:
            logging.warning(f"DOWN | Status: {response.status_code}")
            print("DOWN")

    except requests.exceptions.Timeout:
        logging.error("⏳ TIMEOUT – Website too slow")
        print("TIMEOUT")

    except requests.exceptions.ConnectionError:
        logging.error(" CONNECTION ERROR – Network/DNS issue")
        print("CONNECTION ERROR")

    except Exception as e:
        logging.error(f"🔥 UNKNOWN ERROR: {str(e)}")
        print("ERROR")


def main():
    logging.info("Uptime monitoring started")

    while True:
        check_website()
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    main()
