import json
from app.main import app

def test_inference_valid_text():
    client = app.test_client()
    res = client.post(
        "/api/v1/inference",
        json={"text": "this is good"}
    )
    assert res.status_code == 202
    body = res.get_json()
    assert "task_id" in body


def test_inference_invalid_payload():
    client = app.test_client()
    res = client.post(
        "/api/v1/inference",
        json={"wrong": "field"}
    )
    assert res.status_code == 400


def test_rate_limit_exceeded(monkeypatch):
    client = app.test_client()

    # force rate limit hit
    for _ in range(6):
        res = client.post(
            "/api/v1/inference",
            json={"text": "hello"}
        )

    assert res.status_code == 429
