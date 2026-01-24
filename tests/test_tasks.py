from app.tasks import perform_ml_inference

def test_task_logic_text():
    payload = {"text": "i love this"}
    result = perform_ml_inference.run("test-task", payload)

    assert result["sentiment"] == "POSITIVE"
    assert "score" in result
