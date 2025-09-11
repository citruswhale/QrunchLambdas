import json
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)  # Or DEBUG for more verbose logs


def error_response(msg, code, exception=None):
    if exception:
        logger.error("Error: %s", exception, exc_info=True)

    return {
        "statusCode": code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"error": msg})
    }