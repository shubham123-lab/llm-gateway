from app.db.connection import Database
from app.db.request_log_repo import RequestLogRepo


def test_stats_per_app(tmp_path):
    db = Database(f"sqlite:///{tmp_path}/test.db")
    db.create_tables()
    repo = RequestLogRepo(db)

    repo.add("support-bot", "refund?", "fake-model", 3, 5, False, 0.10)
    repo.add("support-bot", "refund?", "fake-model", 3, 5, True, 0.0)
    repo.add("summarizer", "summary", "fake-model", 10, 20, False, 0.30)

    stats = repo.stats()

    assert stats == [
        {"app_name": "summarizer", "total_requests": 1, "cache_hits": 0, "total_cost": 0.3},
        {"app_name": "support-bot", "total_requests": 2, "cache_hits": 1, "total_cost": 0.1},
    ]