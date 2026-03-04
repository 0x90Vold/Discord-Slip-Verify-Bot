import requests
from module.encoding import encode_image_to_base64
from module.config import API_URL, API_TIMEOUT
from module.utils import safe_print


async def verify_slip(img):
    try:
        b64 = encode_image_to_base64(img)
        body = {
            "eula": True,
            "img": b64,
            "privacy": True,
            "tos": True
        }
        r = requests.post(API_URL, json=body, timeout=API_TIMEOUT)
        if r.status_code == 200:
            return r.json()
        else:
            return None
    except Exception as e:
        safe_print(f"Error verifying slip: {e}")
        return None
