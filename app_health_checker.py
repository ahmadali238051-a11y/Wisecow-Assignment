import requests
from datetime import datetime

# URL of the application to check
URL = "http://127.0.0.1:4499"   # change to your app URL, e.g., http://wisecow.local

def check_app_health():
    try:
        response = requests.get(URL, timeout=5)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if response.status_code == 200:
            status = f"{timestamp} - Application is UP (Status Code: {response.status_code})"
            print(status)
        else:
            status = f"{timestamp} - Application might be DOWN (Status Code: {response.status_code})"
            print(status)

    except requests.exceptions.RequestException as e:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status = f"{timestamp} - Application is DOWN. Error: {str(e)}"
        print(status)

    # Save results to log file
    with open("app_health_log.txt", "a") as log_file:
        log_file.write(status + "\n")

if __name__ == "__main__":
    check_app_health()
