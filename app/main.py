import os
import time
from flask import Flask, jsonify
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
REQUESTS = Counter("app_requests_total", "Total requests", ["endpoint"])


@app.get("/")
def index():
    REQUESTS.labels(endpoint="/").inc()
    return jsonify({"service": "k8s-hpa-autoscaler", "version": os.getenv("APP_VERSION", "1.0.0")})


@app.get("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.get("/metrics")
def metrics():
    REQUESTS.labels(endpoint="/metrics").inc()
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}


@app.get("/load")
def load():
    """CPU burn endpoint for load testing."""
    duration = float(os.getenv("LOAD_SECONDS", "0.5"))
    end = time.time() + duration
    x = 0
    while time.time() < end:
        x += 1
    return jsonify({"computed": x})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
