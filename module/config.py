import json
import os

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config.json")
with open(p, "r", encoding="utf-8") as f:
    d = json.load(f)

TARGET_CHANNEL_ID = d["TARGET_CHANNEL_ID"]
TOKEN = d["TOKEN"]
API_URL = "https://slip-c.oiioioiiioooioio.download/api/slip"
API_TIMEOUT = 30
