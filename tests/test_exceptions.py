import pytest
from app.core.exceptions import (GatewayError, ProviderError, RateLimitError, AllProviderFailedError)


def test_rate_limit_is_caught_as_provider_error():
    with pytest.raises(ProviderError):
        raise RateLimitError("429")


def test_all_provider_failed_error():
    with pytest.raises(GatewayError):
        raise AllProviderFailedError("sab fail")
