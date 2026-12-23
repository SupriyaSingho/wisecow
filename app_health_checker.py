import time
import urllib.request
import urllib.error

# Application URL
APP_URL = "https://wisecow.local"

# Check every 60 seconds
CHECK_INTERVAL = 60


def check_application():

    print("\nChecking application health...")

    try:
        response = urllib.request.urlopen(APP_URL, timeout=5)
        status_code = response.status

        if 200 <= status_code < 300:
            print(f"Application Status: UP")
            print(f"HTTP Status Code: {status_code}")
        else:
            print(f"Application Status: DOWN")
            print(f"HTTP Status Code: {status_code}")

    except urllib.error.HTTPError as error:
        print("Application Status: DOWN")
        print(f"HTTP Status Code: {error.code}")

    except Exception as error:
        print("Application Status: DOWN")
        print(f"Reason: {error}")


while True:
    try:
        check_application()
        print(f"\nNext check in {CHECK_INTERVAL} seconds.")
        time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        print("\nApplication health checker stopped.")
        break
