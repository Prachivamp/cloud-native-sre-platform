import os
import logging
from flask import Flask, jsonify

app = Flask(__name__)

SERVICE_NAME = os.getenv("SERVICE_NAME", "cloud-native-api")
VERSION = os.getenv("APP_VERSION", "1.0.0")
APP_ENV = os.getenv("APP_ENV", "development")
PORT = int(os.getenv("PORT", "8080"))
HOST = os.getenv("HOST", "127.0.0.1")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
IS_READY = os.getenv("IS_READY", "true").lower() == "true"

logging.basicConfig(
    level=LOG_LEVEL,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

logger = logging.getLogger(__name__)


@app.route("/", methods=["GET"])
def home():
    logger.info("Home endpoint accessed")
    return jsonify({
        "service": SERVICE_NAME,
        "version": VERSION,
        "environment": APP_ENV,
        "message": "Welcome to the Cloud Native SRE Platform"
    }), 200


@app.route("/health", methods=["GET"])
def health():
    logger.info("Liveness check passed")
    return jsonify({
        "service": SERVICE_NAME,
        "status": "healthy"
    }), 200


@app.route("/ready", methods=["GET"])
def readiness():
    if IS_READY:
        logger.info("Readiness check passed")
        return jsonify({"status": "ready"}), 200
    else:
        logger.warning("Readiness check failed")
        return jsonify({"status": "not ready"}), 503


if __name__ == "__main__":
    logger.info("Starting %s in %s on port %s",
                SERVICE_NAME, APP_ENV, PORT)
    app.run(host=HOST, port=PORT)
