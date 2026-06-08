from flask import Flask, request, jsonify, render_template
from agent import assistant
from config import *

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    message = data.get('message', '')
    response = assistant.chat(message)
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(host=WEB_HOST, port=WEB_PORT, debug=True)
