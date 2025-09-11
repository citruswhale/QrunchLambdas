import json
from QRGenerateLambda.generateQR.app.core import App

def run_test():
    app = App()

    # Simulate a Lambda event with body payload
    event = {
        "body": json.dumps({
            "vendorId": "1",
            "rollNo": "35"
        })
    }

    context = {}  # Can be left empty for local testing
    response = app.run(event, context)

    print("=== Lambda Response ===")
    print("Status Code:", response.get("statusCode"))
    print("Headers:", response.get("headers"))
    print("Body (parsed):")
    try:
        body = response.get("body")
        if isinstance(body, str):
            body = json.loads(body)
        print(json.dumps(body, indent=2))
    except Exception as e:
        print("Raw body:", response.get("body"))
        print("Error parsing body:", e)

if __name__ == "__main__":
    run_test()
