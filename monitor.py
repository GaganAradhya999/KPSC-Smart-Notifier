import time
import subprocess
import sys
from datetime import datetime

CHECK_INTERVAL = 300  # 5 minutes


def run_scraper():
    print("\n" + "=" * 60)
    print("KPSC SMART NOTIFIER")
    print("=" * 60)
    print("Time :", datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"))
    print("Checking KPSC Website...\n")

    # Use the same Python interpreter that is running monitor.py
    subprocess.run([sys.executable, "scraper.py"])

    print("\nNext check in 5 minutes...")
    print("=" * 60)


print("=" * 60)
print("KPSC SMART NOTIFIER STARTED")
print("=" * 60)
print("Monitoring KPSC every 5 minutes...\n")

try:
    while True:
        run_scraper()
        time.sleep(CHECK_INTERVAL)

except KeyboardInterrupt:
    print("\nNotifier stopped.")