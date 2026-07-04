import smtplib
from email.message import EmailMessage

EMAIL_ADDRESS = "gaganaradhya99@gmail.com"
APP_PASSWORD = "pcfq tvao jefx mmuu"

print("Email:", repr(EMAIL_ADDRESS))
print("Password:", repr(APP_PASSWORD))

msg = EmailMessage()
msg["Subject"] = "Test"
msg["From"] = EMAIL_ADDRESS
msg["To"] = EMAIL_ADDRESS
msg.set_content("Test email")

try:
    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.starttls()
        smtp.login(EMAIL_ADDRESS, APP_PASSWORD)
        smtp.send_message(msg)

    print("SUCCESS")

except Exception as e:
    print(type(e).__name__)
    print(e)