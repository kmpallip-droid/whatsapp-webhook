from flask import Flask, request
from werkzeug.middleware.proxy_fix import ProxyFix
import json

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app)

@app.route('/webhook', methods=['GET'])
def verify_webhook():
    mode = request.args.get('hub.mode')
    token = request.args.get('hub.verify_token')
    challenge = request.args.get('hub.challenge')
    
    print(f"Mode: {mode}")
    print(f"Token received: {token}")
    print(f"Challenge: {challenge}")
    
    if mode == 'subscribe' and token == 'mytoken123':
        print("Webhook verified!")
        return challenge, 200
    return 'Invalid token', 403

@app.route('/webhook', methods=['POST'])
def receive_message():
    data = request.json
    print("Incoming message:")
    print(json.dumps(data, indent=2))
    
    try:
        message = data['entry'][0]['changes'][0]['value']['messages'][0]
        sender = message['from']
        text = message['text']['body']
        print(f"From: {sender}")
        print(f"Message: {text}")
    except:
        pass
    
    return 'OK', 200

if __name__ == '__main__':
    app.run(port=5000, debug=True)