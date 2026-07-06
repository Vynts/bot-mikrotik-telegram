import os
import requests
from flask import Flask, request
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

app = Flask(__name__)

def send_telegram_message(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text,
        "parse_mode": "Markdown"
    }
    try:
        response = requests.post(url, json=payload)
        return response.json()
    except Exception as e:
        print(f"Gagal mengirim ke Telegram: {e}")
        return None

# Endpoint untuk PPPoE Active / Non-Active
@app.route('/pppoe', methods=['GET'])
def pppoe_notification():
    user = request.args.get('user', 'Unknown User')
    ip = request.args.get('ip', '0.0.0.0')
    status = request.args.get('status', 'unknown').lower()
    
    if status == "up":
        pesan = f"👤 *[PPPOE CONNECTED]*\n\n*User:* `{user}`\n*IP:* `{ip}`\n*Status:* 🟢 Active"
    elif status == "down":
        pesan = f"👤 *[PPPOE DISCONNECTED]*\n\n*User:* `{user}`\n*Status:* 🔴 Non-Active"
    else:
        return {"status": "error"}, 400

    send_telegram_message(pesan)
    return {"status": "success"}, 200

# Endpoint Baru untuk internal Router (Restart, Online, Offline)
@app.route('/router', methods=['GET'])
def router_notification():
    router_name = request.args.get('name', 'MikroTik')
    event = request.args.get('event', 'unknown').lower()
    
    if event == "up":
        pesan = f"🌐 *[ROUTER ONLINE]*\n\n*Router:* `{router_name}`\n*Status:* 🟢 Koneksi Internet Terhubung Kembali."
    elif event == "down":
        pesan = f"🚨 *[ROUTER OFFLINE]*\n\n*Router:* `{router_name}`\n*Status:* 🔴 Koneksi Internet Terputus / RTO!"
    elif event == "restart":
        pesan = f"⚡ *[ROUTER RESTART]*\n\n*Router:* `{router_name}`\n*Status:* ⚠️ Router baru saja menyala setelah Reboot/Mati Lampu."
    else:
        return {"status": "error"}, 400

    send_telegram_message(pesan)
    return {"status": "success"}, 200

if __name__ == '__main__':
    port = int(os.getenv("PORT", 5000))
    app.run(host='0.0.0.0', port=port)