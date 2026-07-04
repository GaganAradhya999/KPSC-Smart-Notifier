from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time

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
print("      KPSC SMART NOTIFIER v4.0")
print("========================================")
print("Opening KPSC Website...")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

driver.maximize_window()

driver.get("https://kpsc.kar.nic.in/indexk.html")

time.sleep(3)

# Open Notifications page
driver.execute_script("getContent('notification.html');")

time.sleep(5)

print("Notifications page loaded.")

html = driver.page_source

driver.quit()

print("Parsing HTML...")

soup = BeautifulSoup(html, "html.parser")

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

    # ===========================
    # DOWNLOAD PDF
    # ===========================

    try:
        download_pdf(href)
    except Exception as e:
        print("❌ PDF Download Error")
        print(e)

    # ===========================
    # SEND EMAIL
    # ===========================

    try:
        send_email(title, href)
    except Exception as e:
        print("❌ Email Error")
        print(e)

    # ===========================
    # SEND WHATSAPP
    # ===========================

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