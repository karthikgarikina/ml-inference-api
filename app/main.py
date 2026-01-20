import uuid
from flask import Flask, request, jsonify
from app.db import get_db
from app.rate_limiter import rate_limit
from app.tasks import perform_ml_inference

app = Flask(__name__)

from app.routes.status import status_bp
app.register_blueprint(status_bp)


@app.route("/health")
def health():
    return "OK", 200

@app.route("/api/v1/inference", methods=["POST"])
def inference():
    ip = request.remote_addr

    if not rate_limit(ip):
        return jsonify({"error": "Rate limit exceeded"}), 429

    data = request.json
    if not data or ("text" not in data and "image_url" not in data):
        return jsonify({"error": "Invalid input"}), 400

    task_id = str(uuid.uuid4())
    input_type = "text" if "text" in data else "image"

    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO inference_results (task_id, input_type, input_data, status) VALUES (%s,%s,%s,%s)",
        (task_id, input_type, str(data), "PENDING")
    )
    db.commit()
    cursor.close()
    db.close()

    perform_ml_inference.delay(task_id, data)

    return jsonify({"task_id": task_id}), 202

@app.route("/api/v1/status/<task_id>", methods=["GET"])
def status(task_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        "SELECT task_id, status, result FROM inference_results WHERE task_id=%s",
        (task_id,)
    )
    row = cursor.fetchone()

    cursor.close()
    db.close()

    if not row:
        return jsonify({"error": "Not found"}), 404

    return jsonify(row), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
