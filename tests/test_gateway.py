import pytest
from app.llm.gateway import Gateway
from app.llm.cache import Cache
from app.llm.providers.base import LLMProvider
from app.llm.providers.fake import FakeProvider
from app.core.exceptions import RateLimitError, AllProviderFailedError


class AlwaysFailProvider(LLMProvider):
    def generate(self, prompt):
        raise RateLimitError("429")


def test_second_call_comes_from_cache():
    gw = Gateway(FakeProvider(), FakeProvider(), Cache(), retry_delay=0)
    first = gw.ask("refund kab milega")
    second = gw.ask("refund kab milega")
    assert first.from_cache is False
    assert second.from_cache is True
    assert second.cost == 0


def test_fallback_used_when_primary_fails():
    gw = Gateway(AlwaysFailProvider(), FakeProvider(), Cache(), retry_delay=0)
    result = gw.ask("refund kab milega")
    assert result.text == "Fake jawab: refund kab milega"


def test_all_fail_raises_error():
    gw = Gateway(AlwaysFailProvider(), AlwaysFailProvider(), Cache(), retry_delay=0)
    with pytest.raises(AllProviderFailedError):
        gw.ask("refund kab milega")

def test_gateway_logs_to_db(tmp_path):
    from app.db.connection import Database
    from app.db.cache_repo import DbCache
    from app.db.request_log_repo import RequestLogRepo

    db = Database(f"sqlite:///{tmp_path}/test.db")
    db.create_tables()
    gw = Gateway(FakeProvider(), FakeProvider(), DbCache(db),
                 log_repo=RequestLogRepo(db), retry_delay=0)

    gw.ask("refund kab milega", app_name="support-bot")
    gw.ask("refund kab milega", app_name="support-bot")
    gw.ask("order kahan hai", app_name="summarizer")

    stats = RequestLogRepo(db).stats()
    assert stats[1]["app_name"] == "support-bot"
    assert stats[1]["total_requests"] == 2
    assert stats[1]["cache_hits"] == 1

def test_ask_without_cache_skips_cache():
    cache = Cache()
    gw = Gateway(FakeProvider(), FakeProvider(), cache, retry_delay=0)
    first = gw.ask("refund kab milega", use_cache=False)
    second = gw.ask("refund kab milega", use_cache=False)
    assert first.from_cache is False
    assert second.from_cache is False
    assert cache.get("refund kab milega") is None 