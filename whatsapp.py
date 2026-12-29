import requests

from config import PHONE_NUMBER_ID, RECIPIENT
from config import WHATSAPP_ACCESS_TOKEN as ACCESS_TOKEN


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
            json=payload,
            timeout=30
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
            return True

        print("❌ WhatsApp Error")
        return False

    except Exception as e:
        print("Exception:")
        print(e)
        return False


if __name__ == "__main__":

    send_whatsapp(
        "TEST NOTIFICATION",
        "https://kpsc.kar.nic.in"
    )