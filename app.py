"""Entry point for KPSC Smart Notifier.

Usage:
    python app.py            # monitor continuously (checks every 5 minutes)
    python scraper.py        # run a single check
    python scraper.py --seed # mark existing notifications as seen, no alerts
"""

from monitor import main

if __name__ == "__main__":
    main()
