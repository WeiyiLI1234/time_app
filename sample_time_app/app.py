from flask import Flask, jsonify
from datetime import datetime, timezone

app = Flask(__name__)

@app.route("/")
def index():
    return "sample-time-app running"

@app.route("/time")
def time_now():
    return jsonify(now=datetime.now(timezone.utc).isoformat())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
