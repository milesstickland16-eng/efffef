from flask import Flask, request
import requests
import json
from datetime import datetime
import os

app = Flask(__name__)

# Webhook pulled from environment variable (never hardcoded in Railway)
WEBHOOK = os.environ.get("WEBHOOK_URL", "https://discord.com/api/webhooks/1485830227958698257/8KyHV4mTGOQDTqRj0dE6iu-6VcopgBaMwN-QuvXIMdDDpTDOCYxjsxdm-E7hILpK31qV")

@app.route('/')
def index():
    return "Logger online.", 200

@app.route('/log')
def log():
    ip = request.headers.get('X-Forwarded-For', request.remote_addr).split(',')[0]
    ua = request.headers.get('User-Agent', 'Unknown')
    referrer = request.headers.get('Referer', 'Direct')

    embed = {
        "embeds": [{
            "title": "🎯 Railway Logger Triggered",
            "color": 0x00FF00,
            "fields": [
                {"name": "IP", "value": f"`{ip}`", "inline": True},
                {"name": "User-Agent", "value": f"```{ua[:150]}```", "inline": False},
                {"name": "Referrer", "value": f"`{referrer}`", "inline": False},
                {"name": "Time", "value": f"`{datetime.utcnow().isoformat()}`", "inline": False}
            ]
        }]
    }
    try:
        requests.post(WEBHOOK, json=embed, timeout=5)
    except:
        pass  # Silent failure – Cipher checks webhook manually

    # 1x1 transparent pixel
    return b'\x47\x49\x46\x38\x39\x61\x01\x00\x01\x00\x80\x00\x00\xff\xff\xff\x00\x00\x00\x21\xf9\x04\x01\x00\x00\x00\x00\x2c\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02\x44\x01\x00\x3b', 200, {'Content-Type': 'image/gif'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 8080)))