import json
import sys
from config.celery_app import celery_app
from app.db import get_db
from transformers import pipeline

print(">>> TASK MODULE LOADED", flush=True)

# Load model ONCE per worker
print(">>> LOADING MODEL...", flush=True)
sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)
print(">>> MODEL LOADED", flush=True)


@celery_app.task(bind=True)
def perform_ml_inference(self, task_id, payload):
    print(f">>> TASK STARTED {task_id}", flush=True)

    task_id = self.request.id
    db = get_db()
    cursor = db.cursor(dictionary=True)

    try:
        print(">>> UPDATING STATUS TO PENDING", flush=True)
        cursor.execute(
            "UPDATE inference_results SET status=%s WHERE task_id=%s",
            ("PENDING", task_id)
        )
        db.commit()

        print(">>> RUNNING INFERENCE", flush=True)

        if "text" in payload:
            output = sentiment_pipeline(payload["text"])[0]
            result = {
                "sentiment": output["label"],
                "score": float(output["score"])
            }
        else:
            result = {
                "class": "dummy_image_class",
                "confidence": 1.0
            }

        print(">>> INFERENCE DONE", flush=True)
        print(">>> SAVING RESULT", flush=True)

        cursor.execute(
            "UPDATE inference_results SET status=%s, result=%s WHERE task_id=%s",
            ("COMPLETED", json.dumps(result), task_id)
        )
        db.commit()

        print(">>> TASK COMPLETED", flush=True)
        return result

    except Exception as e:
        print(">>> TASK FAILED:", e, file=sys.stderr, flush=True)
        cursor.execute(
            "UPDATE inference_results SET status=%s WHERE task_id=%s",
            ("FAILED", task_id)
        )
        db.commit()
        raise

    finally:
        cursor.close()
        db.close()
