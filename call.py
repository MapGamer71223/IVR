from twilio.rest import Client
import os

# ====== CONFIG ======
account_sid = os.getenv("TWILIO_ACCOUNT_SID") 
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
FROM_NUMBER = os.getenv("TWILIO_FROM_NUMBER")
TO_NUMBER = os.getenv("TWILIO_TO_NUMBER")

# Your webhook (must be PUBLIC URL)
WEBHOOK_URL = "https://snakier-nonimplicatively-joanie.ngrok-free.dev/voice"

# ====================

def make_call():
    client = Client(account_sid, auth_token)

    call = client.calls.create(
        to=TO_NUMBER,
        from_=FROM_NUMBER,
        url=WEBHOOK_URL
    )

    print(f"Call initiated! SID: {call.sid}")


if __name__ == "__main__":
    make_call()