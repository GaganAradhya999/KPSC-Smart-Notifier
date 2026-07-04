import os
import requests
from dotenv import load_dotenv

# =====================================
# LOAD ENVIRONMENT VARIABLES
# =====================================

load_dotenv()

ACCESS_TOKEN = os.getenv("WHATSAPP_ACCESS_TOKEN")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID")
RECIPIENT = os.getenv("RECIPIENT")


def send_whatsapp(title, link):

    url = f"https://graph.facebook.com/v25.0/{PHONE_NUMBER_ID}/messages"

    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    message = f"""📢 KPSC SMART NOTIFIER

📄 {title}

🔗 {link}
"""

    payload = {
        "messaging_product": "whatsapp",
        "recipient_type": "individual",
        "to": RECIPIENT,
        "type": "text",
        "text": {
            "preview_url": False,
            "body": message
        }
    }

    try:

        response = requests.post(
            url,
            headers=headers,
            json=payload
        )

        print("\n======================================")
        print("STATUS CODE")
        print("======================================")
        print(response.status_code)

        print("\n======================================")
        print("META RESPONSE")
        print("======================================")
        print(response.text)

        print("\n======================================")

        if response.status_code == 200:
            print("✅ WhatsApp Sent Successfully")
        else:
            print("❌ WhatsApp Error")

    except Exception as e:
        print("Exception:")
        print(e)


if __name__ == "__main__":

    send_whatsapp(
        "TEST NOTIFICATION",
        "https://kpsc.kar.nic.in"
    )