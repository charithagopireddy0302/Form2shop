import os
from flask import Flask, jsonify, send_from_directory

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")

app = Flask(__name__, static_folder=STATIC_DIR, static_url_path="/static")
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0


@app.after_request
def add_no_cache_headers(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response


@app.route("/")
def index():
    return send_from_directory(STATIC_DIR, "index.html")


@app.route("/cart")
def cart():
    return send_from_directory(STATIC_DIR, "cart.html")


@app.route("/api/products")
def api_products():
    return jsonify({"status": "ok", "source": "static/js/catalog.js"})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
