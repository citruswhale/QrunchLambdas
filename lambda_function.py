from fetchMenuImage.app.core import App

app = App()

def lambda_handler(event, context):
    return app.run(event, context)
