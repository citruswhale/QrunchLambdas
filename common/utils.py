import json
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)  # Or DEBUG for more verbose logs

def error_response(msg, code, exception=None):
    if exception:
        logger.error("Error: %s", exception)
    return {
        "statusCode": code,
        "body": {"error": msg}
    }
