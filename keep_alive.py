import time
import requests
from datetime import datetime

URL = "https://hrms-frontend-inky-seven.vercel.app/"
INTERVAL = 60  # seconds

def ping_site():
    while True:
        try:
            response = requests.get(URL)
            print(f"{datetime.now()} → Status: {response.status_code}")
        except Exception as e:
            print(f"{datetime.now()} → Error: {e}")

        time.sleep(INTERVAL)

if __name__ == "__main__":
    ping_site()