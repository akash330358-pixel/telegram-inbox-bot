
import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.environ["BOT_TOKEN"]
ADMIN_ID = int(os.environ["ADMIN_ID"])
BASE = f"https://api.telegram.org/bot{TOKEN}"
SECRET = os.environ["WEBHOOK_SECRET"]


def send_message(chat_id, text):
    requests.post(
        f"{BASE}/sendMessage",
        json={"chat_id": chat_id, "text": text},
        timeout=20
    )


@app.route("/", methods=["GET"])
def home():
    return "Bot is running!"


@app.route("/webhook", methods=["POST"])
def webhook():
    if request.headers.get(
        "X-Telegram-Bot-Api-Secret-Token"
    ) != SECRET:
        return "Unauthorized", 403

    data = request.json or {}
    msg = data.get("message", {})
    user = msg.get("from", {})
    user_id = user.get("id")

    if not user_id:
            text = msg.get("text", "")

    if text == "/start":
        send_message(
            user_id,
            "👋 আসসালামু আলাইকুম! ❤️\n\n"
            "AKASH VAI PERSONAL BOT-এ আপনাকে স্বাগতম।\n\n"
            "📩 আপনার যেকোনো প্রশ্ন বা সমস্যা আমাদের পাঠাতে পারেন।\n"
            "👨‍💻 আপনার মেসেজ সরাসরি Admin-এর কাছে পৌঁছে যাবে।\n"
            "⏳ Admin যত দ্রুত সম্ভব উত্তর দেবেন।\n\n"
            "Admin: @AKASH_VAI_077\n\n"
            "❤️ আমাদের সঙ্গে থাকার জন্য ধন্যবাদ।"
        )
        return "OK"
            text = msg.get("text", "")

    if user_id == ADMIN_ID:
        reply = msg.get("reply_to_message", {})
        if reply:
            import re
            match = re.search(
                r"User ID: (\d+)",
                reply.get("text", "")
            )
            if match and msg.get("text"):
                send_message(
                    int(match.group(1)),
                    msg["text"]
                )
        return "OK"

    text = msg.get("text")

    if text:
        username = user.get("username") or "নেই"
        name = user.get("first_name") or "Unknown"

        notification = (
            "📩 নতুন মেসেজ!\n\n"
            f"👤 Name: {name}\n"
            f"🔗 Username: @{username}\n"
            f"🆔 User ID: {user_id}\n\n"
            f"💬 Message:\n{text}\n\n"
            "↩️ রিপ্লাই দিতে এই মেসেজে Reply করুন।"
        )

        send_message(ADMIN_ID, notification)

    return "OK"


# Register Telegram webhook when Render starts
render_url = os.environ.get("RENDER_EXTERNAL_URL")

if render_url:
    response = requests.post(
        f"{BASE}/setWebhook",
        json={
            "url": render_url + "/webhook",
            "secret_token": SECRET
        },
        timeout=20
    )
    response.raise_for_status()
        
