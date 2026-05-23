"""
app.py
------
Flask web server for the Financial Analysis Chatbot.

Run:
    pip install flask
    python app.py

Then open http://127.0.0.1:5000 in your browser.
"""

from flask import Flask, render_template, request, jsonify
from chatbot_logic import simple_chatbot

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data       = request.get_json(force=True)
    user_input = data.get("message", "").strip()
    response   = simple_chatbot(user_input)
    return jsonify({"response": response})


if __name__ == "__main__":
    print("\n" + "="*55)
    print("  💹 Financial Analysis Chatbot — starting up")
    print("  Open your browser at:  http://127.0.0.1:5000")
    print("="*55 + "\n")
    app.run(debug=True)
