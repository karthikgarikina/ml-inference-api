import json
from config.celery_app import celery_app
from app.db import get_db

@celery_app.task(bind=True)
def perform_ml_inference(self, task_id, payload):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute(
            "UPDATE inference_results SET status=%s WHERE task_id=%s",
            ("PENDING", task_id)
        )
        db.commit()

        # ---- DUMMY ML LOGIC (DETERMINISTIC) ----
        if "text" in payload:
            text = payload["text"].lower()
            if any(word in text for word in ["good", "great", "awesome", "love"]):
                result = {"sentiment": "POSITIVE", "score": 0.95}
            else:
                result = {"sentiment": "NEGATIVE", "score": 0.85}
        else:
            result = {"class": "dummy_image_class", "confidence": 1.0}
        # ---------------------------------------

        cursor.execute(
            "UPDATE inference_results SET status=%s, result=%s WHERE task_id=%s",
            ("COMPLETED", json.dumps(result), task_id)
        )
        db.commit()

        return result  

    except Exception as e:
        cursor.execute(
            "UPDATE inference_results SET status=%s WHERE task_id=%s",
            ("FAILED", task_id)
        )
        db.commit()
        raise e

    finally:
        cursor.close()
        db.close()
