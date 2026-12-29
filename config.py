"""Central configuration, loaded from environment variables / .env.

Copy .env.example to .env and fill in your own values.
Never hard-code secrets in source files.
"""

import os

from dotenv import load_dotenv

load_dotenv()

# Email alerts (Gmail SMTP)
EMAIL = os.getenv("EMAIL")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

# WhatsApp alerts (WhatsApp Cloud API)
WHATSAPP_ACCESS_TOKEN = os.getenv("WHATSAPP_ACCESS_TOKEN")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID")
RECIPIENT = os.getenv("RECIPIENT")

# Monitoring
CHECK_INTERVAL_SECONDS = int(os.getenv("CHECK_INTERVAL_SECONDS", "300"))
