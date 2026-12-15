from app.llm.cache import Cache


def test_cache_miss_then_hit():
    cache = Cache()

    assert cache.get("Refund kab milega?")is  None     # abhi kuch rakha nahi

    cache.set("Refund kab milega?", "7 din mein")
    assert cache.get("Refund kab milega?") ==  "7 din mein"    # ab rakh diya

    assert cache.hits == 1
    assert cache.misses == 1