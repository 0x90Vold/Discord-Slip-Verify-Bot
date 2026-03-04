from module.utils import safe_str, setup_locale, setup_encoding, safe_print
from module.config import TARGET_CHANNEL_ID, TOKEN, API_URL, API_TIMEOUT
from module.encoding import encode_image_to_base64
from module.api_client import verify_slip
from module.embed_builder import create_beautiful_embed
from module.event_handler import setup_events
