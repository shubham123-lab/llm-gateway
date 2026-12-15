import pytest
from app.llm.cost import calculate_cost

def test_small_request():
    assert calculate_cost(1000, 500) == 0.03

def test_zero_tokens():
    assert calculate_cost(0, 0) == 0

def test_large_request():
    assert calculate_cost(1000000, 1000000)== 50

def test_negative_tokens_raise_error():
    with pytest.raises(ValueError):
        calculate_cost(-5, -3)