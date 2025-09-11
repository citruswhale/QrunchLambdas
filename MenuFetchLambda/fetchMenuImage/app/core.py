from common.db import fetch_menu_image
from common.utils import error_response, logger
import json

class App:
    def run(self, event, context):
        try:
            vendor_id = event["queryStringParameters"].get("vendorId")
            if not vendor_id:
                return error_response("Missing vendorId", 400)

            image_url = fetch_menu_image(vendor_id)
            if not image_url:
                return error_response("Vendor not found", 404)

            return {
                "statusCode": 200,
                "headers": {"Content-Type": "application/json"},
                "body": json.dumps({"imageUrl": image_url})
            }

        except Exception as e:
            # Logs the exception to CloudWatch
            return error_response("Internal Server Error", 500, exception=e)