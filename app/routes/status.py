import json
from flask import Blueprint, jsonify
from app.db import get_db

status_bp = Blueprint("status", __name__)

@status_bp.route("/api/v1/status/<task_id>", methods=["GET"])
def get_task_status(task_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        "SELECT status, result FROM inference_results WHERE task_id=%s",
        (task_id,)
    )
    row = cursor.fetchone()

    cursor.close()
    db.close()

    if not row:
        return jsonify({"error": "Task not found"}), 404

    result = row["result"]
    if result is not None:
        result = json.loads(result)

    return jsonify({
        "task_id": task_id,
        "status": row["status"],
        "result": result
    })
