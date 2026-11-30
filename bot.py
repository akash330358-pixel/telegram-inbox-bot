import os
import requests
from flask import Flask, request

app = Flask(\_\_name\_\_)

TOKEN = os.environ["BOT_TOKEN"]
ADMIN_ID = int(os.environ["ADMIN_ID"])
BASE = f"[https://api.telegram.org/bot{TOKEN](https://api.telegram.org/bot{TOKEN)}"
SECRET = os.environ["WEBHOOK_SECRET"]


def send_message(chat_id, text):
&#x20;   requests.post(
&#x20;       f"{BASE}/sendMessage",
&#x20;       json={"chat_id": chat_id, "text": text},
&#x20;       timeout=20
&#x20;   )


@app.route("/", methods=["GET"])
def home():
&#x20;   return "Bot is running!"


@app.route("/webhook", methods=["POST"])
def webhook():
&#x20;   if request.headers.get(
&#x20;       "X-Telegram-Bot-Api-Secret-Token"
&#x20;   ) != SECRET:
&#x20;       return "Unauthorized", 403

&#x20;   data = request.json or {}
&#x20;   msg = data.get("message", {})
&#x20;   user = msg.get("from", {})
&#x20;   user_id = user.get("id")

&#x20;   if not user_id:
&#x20;       return "OK"

&#x20;   if user_id == ADMIN_ID:
&#x20;       reply = msg.get("reply_to_message", {})
&#x20;       if reply:
&#x20;           import re
&#x20;           match = re.search(
&#x20;               r"User ID: (\d+)",
&#x20;               reply.get("text", "")
&#x20;           )
&#x20;           if match and msg.get("text"):
&#x20;               send_message(
&#x20;                   int(match.group(1)),
&#x20;                   msg["text"]
&#x20;               )
&#x20;       return "OK"

&#x20;   text = msg.get("text")

&#x20;   if text:
&#x20;       username = user.get("username") or "নেই"
&#x20;       name = user.get("first_name") or "Unknown"

&#x20;       notification = (
&#x20;           "📩 নতুন মেসেজ!\n\n"
&#x20;           f"👤 Name: {name}\n"
&#x20;           f"🔗 Username: @{username}\n"
&#x20;           f"🆔 User ID: {user_id}\n\n"
&#x20;           f"💬 Message:\n{text}\n\n"
&#x20;           "↩️ রিপ্লাই দিতে এই মেসেজে Reply করুন।"
&#x20;       )

&#x20;       send_message(ADMIN_ID, notification)

&#x20;   return "OK"


\# Register Telegram webhook when Render starts
render_url = os.environ.get("RENDER_EXTERNAL_URL")

if render_url:
&#x20;   response = requests.post(
&#x20;       f"{BASE}/setWebhook",
&#x20;       json={
&#x20;           "url": render_url + "/webhook",
&#x20;           "secret_token":&#x20;
&#x20;SECRET কোথায় দিবো
&#x20;       },
&#x20;       timeout=20
&#x20;   )
&#x20;   response.raise_for_status()
&#x20;
