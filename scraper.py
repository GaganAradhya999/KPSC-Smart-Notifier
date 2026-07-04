import requests
from bs4 import BeautifulSoup

from database import (
    create_database,
    notification_exists,
    save_notification
)

from mailer import send_email
from whatsapp import send_whatsapp
from pdf_downloader import download_pdf

# =========================================
# CREATE DATABASE
# =========================================

create_database()

print("========================================")
print("      KPSC SMART NOTIFIER v5.0")
print("========================================")
print("Opening KPSC Notifications...")

URL = "https://kpsc.kar.nic.in/notification.html"

response = requests.get(URL, timeout=30)

response.raise_for_status()

print("Notifications page loaded.")

soup = BeautifulSoup(response.text, "html.parser")

rows = soup.find_all("tr")

new_notifications = 0
existing_notifications = 0

print("\n========================================")
print("CHECKING FOR NEW NOTIFICATIONS")
print("========================================\n")

for row in rows:

    link = row.find("a")

    if not link:
        continue

    title = link.get_text(" ", strip=True)

    href = link.get("href")

    if not href:
        continue

    if not href.lower().endswith(".pdf"):
        continue

    if not href.startswith("http"):
        href = "https://kpsc.kar.nic.in/" + href.lstrip("./")

    if notification_exists(href):

        existing_notifications += 1
        continue

    save_notification(title, href)

    new_notifications += 1

    print("🆕 NEW NOTIFICATION")
    print(title)
    print(href)
    print("-" * 100)

    try:
        download_pdf(href)
    except Exception as e:
        print("❌ PDF Download Error")
        print(e)

    try:
        send_email(title, href)
    except Exception as e:
        print("❌ Email Error")
        print(e)

    try:
        send_whatsapp(title, href)
    except Exception as e:
        print("❌ WhatsApp Error")
        print(e)

print("\n========================================")
print("SUMMARY")
print("========================================")
print(f"New Notifications      : {new_notifications}")
print(f"Already In Database    : {existing_notifications}")
print("========================================")