from flask import Flask, jsonify, request
import random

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
    {"id": 3, "text": "The journey of a thousand miles begins with one step."}
]

# @app.route('/quotes', methods=['GET'])
# def add_quotes():
#     return jsonify(quotes)

@app.route('/quote/random', methods=['GET'])
def random_choice():
    quote = random.choice(quotes)
    return jsonify(quote)

@app.route('/quotes', methods=['GET'])
def quotes():
    return jsonify(get_quotes_from_api())