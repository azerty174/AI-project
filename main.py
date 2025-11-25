import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

if not TELEGRAM_TOKEN or not DEEPSEEK_API_KEY:
    raise Exception("Missing environment variables.")

TELEGRAM_API = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}"

def deepseek_reply(user_msg):
    url = "https://api.deepseek.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json",
    }
    json_data = {
        "model": "deepseek-chat",
        "messages": [{"role": "user", "content": user_msg}]
    }

    try:
        r = requests.post(url, headers=headers, json=json_data, timeout=30)
        r.raise_for_status()
        j = r.json()
        return j["choices"][0]["message"]["content"]
    except Exception as e:
        print("DeepSeek error:", e)
        return "صار خطأ في خدمة الذكاء الاصطناعي."

def send_message(chat_id, text):
    url = f"{TELEGRAM_API}/sendMessage"
    payload = {"chat_id": chat_id, "text": text}

    try:
        requests.post(url, json=payload, timeout=10)
    except:
        pass

@app.route("/", methods=["POST"])
def webhook():
    data = request.get_json()

    if not data or "message" not in data:
        return jsonify({"ok": True})

    msg = data["message"]
    chat_id = msg["chat"]["id"]
    text = msg.get("text", "")

    if text:
        reply = deepseek_reply(text)
        send_message(chat_id, reply)

    return jsonify({"ok": True})

@app.route("/healthz")
def health():
    return "ok", 200