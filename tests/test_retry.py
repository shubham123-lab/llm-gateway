import pytest
from app.core.retry import retry
from app.core.exceptions import RateLimitError

def test_retry_succeeds_after_failures():
    calls = {"count": 0}

    @retry(times=3, delay=0)
    def flaky():
        calls["count"] += 1
        if calls["count"] < 3:
            raise RateLimitError("429")
        return "ok"

    assert flaky() == "ok"
    assert calls["count"] == 3

def test_retry_gives_up_after_times():
    calls = {"count": 0}

    @retry(times=3, delay=0)
    def always_fails():
        calls["count"] += 1
        raise RateLimitError("429")

    with pytest.raises(RateLimitError):
        always_fails()
    assert calls["count"] == 3


def test_no_retry_on_other_errors():
    calls = {"count": 0}

    @retry(times=3, delay=0)
    def bad_input():
        calls["count"] += 1
        raise ValueError("galat input")

    with pytest.raises(ValueError):
        bad_input()
    assert calls["count"] == 1