from flask import Flask, jsonify, request
import random
import requests

app = Flask(__name__)

@app.route("/")
def Quotes():
    return "Choose a quote"

@app.route('/status')
def get_status():
    return jsonify({"status": "ok"})

quotes = [
    {"id": 1, "text": "Stay afraid, but do it anyway. What is important is the action. You do not have to wait to be confident. Just do it and eventually the confidence will follow."},
    {"id": 2, "text": "An investment in knowledge pays the best interest."},
    {"id": 3, "text": "The journey of a thousand miles begins with one step."},
    {"id": 4, "text": "It is only after you have stepped outside your comfort zone that you begin to change, grow, and transform."},
    {"id": 5, "text": "Do what is right, not what is easy nor what is popular."},
    {"id": 6, "text": "You define your own life. Don not let other people write your script."},
    {"id": 7, "text": "Success is the sum of small efforts, repeated day-in and day-out."},
    {"id": 8, "text": "You are never too old to set another goal or to dream a new dream.."},
]

@app.route('/quotes', methods=['GET'])
def add_quotes():
    r = requests.get("https://zenquotes.io/api/random")
    data = r.json()
    return jsonify({
        "local_quotes": quotes,
        "external_quote": data
    })


@app.route('/quote/random', methods=['GET'])
def random_choice():
    local_quote = random.choice(quotes)

    r = requests.get("https://zenquotes.io/api/random")
    external_quote = r.json()

    return jsonify({
        "local_quote": local_quote,
        "external_quote": external_quote
    })

@app.route('/quote', methods=['POST'])
def add_quote():
    new_quote = request.get_json()
    quotes.append(new_quote)
    return jsonify({
        "message": "Quote added successfully",
        "quote": new_quote
    }), 201

#### Add host and port configuration to allow external access from Docker
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)