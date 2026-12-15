from fastapi.testclient import TestClient
from app.llm.providers.fake import FakeProvider
from app.api.main import create_app


def make_client(tmp_path):
    return TestClient(create_app(f"sqlite:///{tmp_path}/test.db",
                                 primary=FakeProvider(), fallback=FakeProvider(), retry_delay=0))


def test_health(tmp_path):
    client = make_client(tmp_path)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_chat_then_stats(tmp_path):
    client = make_client(tmp_path)
    body = {"app_name": "support-bot", "prompt": "refund kab milega"}

    first = client.post("/chat", json=body)
    second = client.post("/chat", json=body)

    assert first.status_code == 200
    assert first.json()["from_cache"] is False
    assert second.json()["from_cache"] is True

    stats = client.get("/stats").json()
    assert stats == [{"app_name": "support-bot", "total_requests": 2,
                      "cache_hits": 1, "total_cost": first.json()["cost"]}]


def test_spaces_only_prompt_rejected(tmp_path):
    client = make_client(tmp_path)
    response = client.post("/chat", json={"app_name": "support-bot", "prompt": "   "})
    assert response.status_code == 422

def test_batch_endpoint(tmp_path):
    client = make_client(tmp_path)
    body = {"app_name": "summarizer", "prompts": ["review 1", "review 2", "review 3"]}
    response = client.post("/batch", json=body)
    assert response.status_code == 200
    texts = [r["text"] for r in response.json()["results"]]
    assert texts == ["Fake jawab: review 1", "Fake jawab: review 2", "Fake jawab: review 3"]