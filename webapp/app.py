
from flask import Flask, render_template, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

def load_json(filename):
    with open(f"data/{filename}", "r") as f:
        return json.load(f)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/countries")
def get_countries():
    return jsonify(load_json("country_summary.json"))

@app.route("/api/regions")
def get_regions():
    return jsonify(load_json("regions.json"))

@app.route("/api/timeseries")
def get_timeseries():
    return jsonify(load_json("timeseries.json"))

if __name__ == "__main__":
    app.run(debug=True, port=5000)
