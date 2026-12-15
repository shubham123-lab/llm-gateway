from app.db.connection import Database
from app.db.cache_repo import DbCache
from app.llm.providers.base import LLMResponse


def test_db_cache_miss_then_hit(tmp_path):
    db = Database(f"sqlite:///{tmp_path}/test.db")
    db.create_tables()
    cache = DbCache(db)

    assert cache.get("Refund kab milega?") is None

    response = LLMResponse("7 din mein", 3, 5, "fake-model")
    cache.set("Refund kab milega?", response)

    assert cache.get("  refund KAB milega? ") == response
    assert cache.hits == 1
    assert cache.misses == 1


def test_db_cache_survives_new_object(tmp_path):
    db = Database(f"sqlite:///{tmp_path}/test.db")
    db.create_tables()
    DbCache(db).set("refund?", LLMResponse("7 din", 1, 2, "m"))

    new_cache = DbCache(db)                 # jaise server restart hua
    assert new_cache.get("refund?").text == "7 din"