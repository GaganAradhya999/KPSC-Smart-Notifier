import os
import smtplib
from datetime import datetime
from dotenv import load_dotenv
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# =====================================
# LOAD ENVIRONMENT VARIABLES
# =====================================

load_dotenv()

EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("EMAIL_PASSWORD")

# =====================================
# SEND EMAIL
# =====================================

def send_email(title, link):

    try:

        clean_title = " ".join(title.split())

        subject = f"🚨 KPSC Notification - {clean_title}"

        html = f"""
        <html>
        <body style="font-family:Arial">

        <h2 style="color:#d32f2f;">🚨 New KPSC Notification</h2>

        <hr>

        <p><b>Title</b></p>
        <p>{clean_title}</p>

        <p><b>PDF Link</b></p>
        <p><a href="{link}">{link}</a></p>

        <p><b>Time</b></p>
        <p>{datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")}</p>

        <hr>

        <p><b>KPSC Smart Notifier</b></p>

        </body>
        </html>
        """

        message = MIMEMultipart("alternative")

        message["From"] = EMAIL
        message["To"] = EMAIL
        message["Subject"] = subject

        message.attach(MIMEText(html, "html", "utf-8"))

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL, PASSWORD)
        server.send_message(message)
        server.quit()

        print("✅ Email Sent Successfully")

    except Exception as e:
        print("❌ Email Error")
        print(e)


# =====================================
# TEST
# =====================================

if __name__ == "__main__":

    send_email(
        "Test Notification",
        "https://kpsc.kar.nic.in"
    )