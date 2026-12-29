"""Check the KPSC notifications page for new recruitment PDFs and alert.

Usage:
    python scraper.py          # one check; alert on anything new
    python scraper.py --seed   # mark everything currently listed as seen,
                               # without sending alerts (first run)
"""

import argparse

import requests
from bs4 import BeautifulSoup

from database import create_database, notification_exists, save_notification
from mailer import send_email
from pdf_downloader import download_pdf
from whatsapp import send_whatsapp

URL = "https://kpsc.kar.nic.in/notification.html"
BASE_URL = "https://kpsc.kar.nic.in/"


def fetch_notifications():
    """Return a list of (title, pdf_url) from the notifications page."""
    response = requests.get(URL, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    notifications = []

    for row in soup.find_all("tr"):
        link = row.find("a")
        if not link:
            continue

        title = link.get_text(" ", strip=True)
        href = link.get("href")

        if not href or not href.lower().endswith(".pdf"):
            continue

        if not href.startswith("http"):
            href = BASE_URL + href.lstrip("./")

        notifications.append((title, href))

    return notifications


def process(seed=False):
    create_database()

    print("=" * 60)
    print("      KPSC SMART NOTIFIER")
    print("=" * 60)
    print("Opening KPSC Notifications...")

    notifications = fetch_notifications()
    print("Notifications page loaded.")
    print(f"Found {len(notifications)} PDF notifications.\n")

    new_count = 0
    existing_count = 0

    for title, href in notifications:
        if notification_exists(href):
            existing_count += 1
            continue

        if seed:
            save_notification(title, href)
            new_count += 1
            continue

        print("🆕 NEW NOTIFICATION")
        print(title)
        print(href)
        print("-" * 100)

        download_pdf(href)

        email_ok = send_email(title, href)
        whatsapp_ok = send_whatsapp(title, href)

        # Only mark as seen once at least one alert got through,
        # so a failed send is retried on the next check.
        if email_ok or whatsapp_ok:
            save_notification(title, href)
            new_count += 1
        else:
            print("⚠️  Both alerts failed — will retry on next check.")

    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    if seed:
        print(f"Seeded (marked as seen) : {new_count}")
    else:
        print(f"New Notifications       : {new_count}")
    print(f"Already In Database     : {existing_count}")
    print("=" * 60)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--seed",
        action="store_true",
        help="mark existing notifications as seen without sending alerts",
    )
    args = parser.parse_args()
    process(seed=args.seed)


if __name__ == "__main__":
    main()
