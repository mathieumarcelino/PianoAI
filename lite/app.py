"""Lightweight server for Piano AI.

Answers from melodies precomputed by the model (results.json: one melody for each
3-note seed from a to g), for hosting without TensorFlow. Same routes as the main API.
"""
import json
import os

from flask import Flask, abort
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results.json')) as f:
    results = json.load(f)


@app.route('/api/music/g/<seed>/<size>/<temp>')
@app.route('/music/g/<seed>/<size>/<temp>')
def generate(seed, size, temp):
    melody = results.get(' '.join(seed.replace('_', ' ').split()))
    if melody is None:
        abort(404)
    return melody


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000)
