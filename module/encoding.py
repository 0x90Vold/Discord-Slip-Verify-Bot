import base64


def encode_image_to_base64(b):
    s = base64.b64encode(b).decode('utf-8')
    return f"data:image/jpeg;base64,{s}"
