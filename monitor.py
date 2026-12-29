"""Run the scraper on a fixed interval (default: every 5 minutes)."""

import subprocess
import sys
import time
from datetime import datetime

from config import CHECK_INTERVAL_SECONDS


def run_scraper():
    print("\n" + "=" * 60)
    print("KPSC SMART NOTIFIER")
    print("=" * 60)
    print("Time :", datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"))
    print("Checking KPSC Website...\n")

    # Use the same Python interpreter that is running monitor.py
    subprocess.run([sys.executable, "scraper.py"], check=False)

    print(f"\nNext check in {CHECK_INTERVAL_SECONDS // 60} minutes...")
    print("=" * 60)


def main():
    print("=" * 60)
    print("KPSC SMART NOTIFIER STARTED")
    print("=" * 60)
    print(f"Monitoring KPSC every {CHECK_INTERVAL_SECONDS // 60} minutes...\n")

    try:
        while True:
            run_scraper()
            time.sleep(CHECK_INTERVAL_SECONDS)
    except KeyboardInterrupt:
        print("\nNotifier stopped.")


if __name__ == "__main__":
    main()
