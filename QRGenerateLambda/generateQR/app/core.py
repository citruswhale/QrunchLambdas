import os
import json
import base64
import datetime
import io

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import qrcode
from qrcode.image.pil import PilImage

from QRGenerateLambda.common.utils import error_response, logger

AES_KEY_B64 = os.environ["AES_KEY_BASE64"]
AES_KEY = base64.urlsafe_b64decode(AES_KEY_B64)

def encrypt_payload(plaintext: bytes) -> bytes:
    aesgcm = AESGCM(AES_KEY)
    nonce = os.urandom(12)
    ciphertext = aesgcm.encrypt(nonce, plaintext, associated_data=None)
    return nonce + ciphertext

def token_from_encrypted(encrypted_blob: bytes) -> str:
    # compact URL-safe base64 token without padding ('=' is a padding added during base64 encoding) (optional)
    # rstrip(b'=') removes the extra =s to the right
    token = base64.urlsafe_b64encode(encrypted_blob).rstrip(b'=').decode('utf-8')
    return token

def create_qr_image_base64(data_str: str) -> str:
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=8,
        border=4,
    )
    qr.add_data(data_str)
    qr.make(fit=True)
    img: PilImage = qr.make_image(fill_color="#3e2700", back_color="#f2b158")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    b64 = base64.b64encode(buf.read()).decode('utf-8')
    return "data:image/png;base64," + b64

class App:
    def run(self, event, context):
        """
        Expects JSON body: {"vendorId": "VENDOR123", "rollNo": "ROLL456"}
        Returns JSON: {"qrImage": "data:image/png;base64,...", "token": "<base64 token>"}
        (frontend usually only needs qrImage)
        """
        try:
            body = event.get("body")
            if isinstance(body, str):
                body = json.loads(body)

            vendor_id = str(body.get("vendorId", "")).strip()
            roll_no = str(body.get("rollNo", "")).strip()

            if not vendor_id or not roll_no:
                return error_response("Missing vendorId or rollNo", 400)

            payload = f"{vendor_id}|{datetime.datetime.now().month:02d}|{datetime.datetime.now().year}|{roll_no}".encode("utf-8")

            encrypted_blob = encrypt_payload(payload)
            token = token_from_encrypted(encrypted_blob)

            # Generate QR image that encodes the token string
            qr_image_data_uri = create_qr_image_base64(token)

            response = {
                "qrImage": qr_image_data_uri,
            }

            return {
                "statusCode": 200,
                "headers": {"Content-Type": "application/json"},
                "body": json.dumps(response)
            }

        except Exception as e:
            # Logging the error is fine; don't leak secrets
            logger.error("QR generation failed", exc_info=True)
            return error_response("Internal Server Error", 500, exception=e)