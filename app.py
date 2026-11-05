import os
from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
PrometheusMetrics(app)
VERSION = os.getenv("APP_VERSION", "v1")

@app.route("/")
def home():
    return jsonify(service="ecommerce-catalog", version=VERSION)

@app.route("/health")
def health():
    return jsonify(status="ok"), 200
