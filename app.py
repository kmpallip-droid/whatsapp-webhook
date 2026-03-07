from flask import Flask, request
import json
import os

app = Flask(__name__)

@app.route('/')
def home():
    return 'WhatsApp Webhook is running!', 200

@app.route('/webhook', methods=['GET'])
def verify_webhook():
    mode = request.args.get('hub.mode')
    token = request.args.get('hub.verify_token')
    challenge = request.args.get('hub.challenge')
    if mode == 'subscribe' and token == 'mytoken123':
        return challenge, 200
    return 'Invalid token', 403

@app.route('/webhook', methods=['POST'])
def receive_message():
    data = request.json
    print(json.dumps(data, indent=2))
    return 'OK', 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
