import time
import requests

BASE_URL = "http://localhost:8000"

def test_full_inference_flow():
    r = requests.post(
        f"{BASE_URL}/api/v1/inference",
        json={"text": "this is awesome"}
    )
    assert r.status_code == 202
    task_id = r.json()["task_id"]

    for _ in range(10):
        time.sleep(1)
        s = requests.get(f"{BASE_URL}/api/v1/status/{task_id}")
        assert s.status_code == 200

        data = s.json()
        if data["status"] == "COMPLETED":
            assert "result" in data
            return

    assert False, "Task did not complete in time"
